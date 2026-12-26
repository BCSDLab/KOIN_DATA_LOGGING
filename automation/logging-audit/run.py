"""Standalone weekly audit. No Airflow, Docker or Tailscale dependency."""
import argparse
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from koin_weekly_audit.bigquery_source import fetch
from koin_weekly_audit.contracts import build_catalog, compare
from koin_weekly_audit.notion_source import NotionSource, IncompleteSource
from koin_weekly_audit.notify import send_once, slack_text, slack_payload, detail_markdown
from koin_weekly_audit.investigation import investigate
from koin_weekly_audit.github_source import GitHubSource
from koin_weekly_audit.actions import summary_url
from koin_weekly_audit.handoff import developer_handoff
from koin_weekly_audit.source_value import audit_markdown
from koin_weekly_audit.version_scope import targets_for, select_scope, audit_newer_versions
from koin_weekly_audit.environment_evidence import observations, compare_environments, value_collections
from koin_weekly_audit.normalization import normalize_observation, normalization_summary
from koin_weekly_audit.coverage import summarize_coverage, coverage_markdown

ROOT = 'f820221954bc82cfbe7e813b975c5be1'
SOURCES = {'stage': ('koin-stage-438512', 'analytics_427218788'),
           'production': ('kap-chat', 'analytics_432041405')}
KST = timezone(timedelta(hours=9))


class NotionTokenMissing(RuntimeError):
    pass


def week_start(value=None, today=None):
    today = today or datetime.now(KST).date()
    if value:
        start = date.fromisoformat(value)
        if start.weekday() != 0 or start + timedelta(days=6) >= today:
            raise ValueError('Use a completed calendar week starting on Monday')
        return start
    return today - timedelta(days=today.weekday() + 7)


def custom_range(start_value, end_value, today=None):
    today = today or datetime.now(KST).date()
    if not start_value or not end_value:
        raise ValueError('Both start-date and end-date are required')
    start, end = date.fromisoformat(start_value), date.fromisoformat(end_value)
    if start > end or end > today:
        raise ValueError('Invalid date range or future end date')
    return start, end


def audit(start, output, state, send=False, collector=None, query=fetch, sender=send_once, investigator=investigate, end=None, include_intraday=False, discover_versions=False):
    custom = end is not None
    end = end or start + timedelta(days=6)
    period_key = start.isoformat() + ('_to_' + end.isoformat() if custom else '')
    output, state = Path(output) / period_key, Path(state) / period_key
    output.mkdir(parents=True, exist_ok=True)
    state.mkdir(parents=True, exist_ok=True)
    catalog, source_error, source, source_diagnostics = None, None, None, None
    try:
        if collector is None:
            collector = GitHubSource()
        source = collector.collect()
        if not source.get('complete') or len(source['databases']) < 21 or source['row_count'] < 700:
            raise IncompleteSource('Source completeness check failed')
        catalog = build_catalog(source['pages'])
        document_coverage = summarize_coverage(catalog['coverage'])
        (output / 'document-coverage.json').write_text(json.dumps(catalog['coverage'], ensure_ascii=False, indent=2), encoding='utf8')
        (output / 'document-coverage.md').write_text(coverage_markdown(catalog['coverage']), encoding='utf8')
        if not document_coverage['complete']:
            raise IncompleteSource('Current specification fields were not parsed', code='github_current_contract_unparsed')
        if not catalog['by_label']:
            raise IncompleteSource('No current DA1/DA2 contracts found')
        (output / 'spec-value-audit.md').write_text(audit_markdown(catalog['coverage']), encoding='utf8')
        # Keep a reproducible specification snapshot, without tokens or raw events.
        (output / 'contract-snapshot.json').write_text(json.dumps(catalog, ensure_ascii=False), encoding='utf8')
    except Exception as exc:
        source_error = type(exc).__name__
        if isinstance(exc, IncompleteSource):
            source_diagnostics = exc.diagnostics
        if isinstance(collector, NotionSource):
            source_diagnostics = dict(source_diagnostics or {}, root=collector.root,
                discovered_data_sources=len(collector.databases), discovered_rows=len(collector.rows),
                visited_pages=len(collector.visited))
    reports = {}
    detail_url = summary_url()
    for environment, (project, dataset) in SOURCES.items():
        primary = []
        report = dict(complete=False, failure_type=source_error or 'UnknownFailure')
        if source_diagnostics:
            report['source_diagnostics'] = source_diagnostics
        if source_error is None:
            try:
                targets = targets_for(environment)
                query_options = {'include_intraday': True} if include_intraday else {}
                if discover_versions:
                    query_options['include_first_seen'] = True
                fetched = query(project, dataset, (start - timedelta(days=3)).isoformat(), end.isoformat(),
                                max_bytes=int(os.getenv('AUDIT_MAX_BYTES', str(5 * 1024**3))), **query_options)
                fetched = dict(fetched, rows=[normalize_observation(row) for row in fetched['rows']])
                primary = [r for r in fetched['rows'] if start.strftime('%Y%m%d') <= r['event_date'] <= end.strftime('%Y%m%d')]
                late = [r for r in fetched['rows'] if r['event_date'] < start.strftime('%Y%m%d')]
                candidates = audit_newer_versions(catalog, primary, fetched['rows'], targets) if discover_versions else []
                primary, version_scope = select_scope(primary, targets)
                late, previous_scope = select_scope(late, targets)
                report = compare(catalog, primary)
                if discover_versions:
                    report['version_candidates'] = candidates
                report['version_scope'] = version_scope
                report['normalization'] = normalization_summary(primary)
                report['observed_evidence'] = observations(catalog, primary)
                report['value_collection'] = value_collections(catalog, primary)
                report['previous_period_recheck'] = compare(catalog, late)
                report['previous_period_recheck']['version_scope'] = previous_scope
                missing = fetched['missing_daily_tables']
                primary_missing = [t for t in missing if start.strftime('%Y%m%d') <= t.removeprefix('events_') <= end.strftime('%Y%m%d')]
                previous_missing = [t for t in missing if t.removeprefix('events_') < start.strftime('%Y%m%d')]
                report['previous_period_recheck'].update(complete=not previous_missing, missing_daily_tables=previous_missing)
                report.update(complete=not primary_missing and (fetched['complete'] or bool(missing)), missing_daily_tables=primary_missing,
                              query_job_id=fetched.get('job_id'), bytes_processed=fetched.get('bytes_processed'),
                              coverage=dict(rows=source['row_count'], databases=len(source['databases']),
                                            parsed_pages=sum(r['status'] == 'parsed' for r in catalog['coverage']),
                                            unparsed_pages=document_coverage['review_required'],
                                            document_classification=document_coverage,
                                            historical_labels=len(catalog['legacy_by_label'])))
                for candidate in candidates:
                    candidate.update(complete=report['complete'], start=start.isoformat(), end=end.isoformat(),
                                     source_revision=source.get('source_revision'), query_job_id=fetched.get('job_id'))
            except Exception as exc:
                report = dict(complete=False, failure_type=type(exc).__name__, snapshot_sha256=catalog['snapshot_sha256'])
        report.update(environment=environment, start=start.isoformat(), end=end.isoformat(),
                      custom_range=custom, provisional=custom and end == datetime.now(KST).date(),
                      as_of_kst=datetime.now(KST).isoformat(timespec='seconds'))
        if source:
            report.update(source_kind=source.get('source_kind') or ('notion' if isinstance(collector, NotionSource) else 'unknown'),
                          source_revision=source.get('source_revision'))
        try:
            report['investigation'] = investigator(catalog, report, primary)
        except Exception as exc:
            report['investigation'] = dict(mode='rules', status='failed', failure_type=type(exc).__name__, external_ai_called=False)
        (output / f'{environment}-investigation.json').write_text(
            json.dumps(report['investigation'], ensure_ascii=False, indent=2), encoding='utf8')
        if detail_url:
            report['detail_url'] = detail_url
        message = slack_text(environment, start.isoformat(), end.isoformat(), report)
        (output / f'{environment}-slack.txt').write_text(message, encoding='utf8')
        payload = slack_payload(environment, start.isoformat(), end.isoformat(), report)
        (output / f'{environment}-slack.json').write_text(json.dumps(payload, ensure_ascii=False), encoding='utf8')
        if send:
            webhook = os.getenv('SLACK_LOGGING_AUDIT_STAGE_WEBHOOK')
            if webhook:
                try:
                    phase = 'complete' if report.get('complete') else 'incomplete'
                    import hashlib
                    destination = hashlib.sha256(webhook.encode()).hexdigest()[:12]
                    scope_key = hashlib.sha256(json.dumps(report.get('version_scope', {}).get('targets', {}), sort_keys=True).encode()).hexdigest()[:10]
                    receipt = sender(webhook, payload, state / f'{environment}-{phase}-{destination}-{scope_key}-platform-audit-v10-delivery.json')
                    report['delivery_status'] = receipt['status']
                    report['delivery_reused'] = receipt.get('reused', False)
                    report['delivery_payload_matches'] = receipt.get('payload_matches')
                    report['delivery_current_confirmed'] = (receipt['status'] == 'sent' and
                        (not receipt.get('reused') or receipt.get('payload_matches') is True))
                    report['delivery_sent_at'] = receipt.get('sent_at')
                except Exception as exc:
                    report['delivery_status'] = 'failed'
                    report['delivery_error_type'] = type(exc).__name__
            else:
                report['delivery_status'] = 'secret_missing'
        else:
            report['delivery_status'] = 'not_requested'
        # Only sanitized summaries are uploaded as GitHub artifacts.
        (output / f'{environment}-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')
        reports[environment] = report
    (output / 'developer-handoff.md').write_text(developer_handoff(reports), encoding='utf8')
    (output / 'environment-comparison.json').write_text(json.dumps(compare_environments(reports), ensure_ascii=False, indent=2), encoding='utf8')
    return reports


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--week-start')
    parser.add_argument('--start-date')
    parser.add_argument('--end-date')
    parser.add_argument('--print-week-start', action='store_true')
    parser.add_argument('--output', default='reports')
    parser.add_argument('--state', default='.audit-state')
    parser.add_argument('--send', action='store_true')
    args = parser.parse_args(argv)
    range_options = {}
    if args.start_date or args.end_date:
        if args.week_start:
            raise ValueError('Use week-start or custom dates, not both')
        start, end = custom_range(args.start_date, args.end_date)
        range_options = dict(end=end, include_intraday=end == datetime.now(KST).date())
    else:
        start = week_start(args.week_start)
    if args.print_week_start:
        print(start.isoformat())
        return 0
    reports = audit(start, args.output, args.state, send=args.send, discover_versions=True, **range_options)
    summary = {k: {**{field: r.get(field) for field in ('complete', 'events', 'observed_labels', 'failure_type', 'delivery_status', 'delivery_reused', 'delivery_payload_matches', 'delivery_current_confirmed', 'delivery_sent_at', 'source_diagnostics', 'version_scope')},
                   'investigation_mode': r.get('investigation', {}).get('mode'),
                   'investigation_status': r.get('investigation', {}).get('status'),
                   'investigation_failure_type': r.get('investigation', {}).get('failure_type'),
                   'missing_daily_tables': r.get('missing_daily_tables'),
                   'coverage': r.get('coverage')} for k, r in reports.items()}
    print(json.dumps(summary, ensure_ascii=False))
    if os.getenv('GITHUB_STEP_SUMMARY'):
        Path(os.environ['GITHUB_STEP_SUMMARY']).write_text(
            detail_markdown(reports), encoding='utf8')
    for environment, report in reports.items():
        if report.get('delivery_reused'):
            print(f'::warning title=Slack 전송 기록 재사용::{environment}: 새 전송이 아닙니다. 현재 알림 내용과 기존 영수증의 일치 여부를 확인하세요.')
        if report.get('investigation', {}).get('status') != 'completed':
            print(f'::warning title=규칙 기반 상세 분석 미완료::{environment}: 기본 검수와 별도로 상세 분석 상태를 확인하세요.')
    # Findings are audit results, not execution failures.
    return 0 if reports and all(r.get('complete') and
                   (not args.send or (r.get('delivery_status') == 'sent' and
                    r.get('delivery_current_confirmed') is not False)) for r in reports.values()) else 1


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as exc:
        print('Audit setup failed: ' + type(exc).__name__, file=sys.stderr)
        sys.exit(2)

