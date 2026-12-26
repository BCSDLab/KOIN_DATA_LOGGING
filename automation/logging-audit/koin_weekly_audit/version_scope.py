"""Use confirmed release targets, never infer a release from the largest log version."""
import json
import re
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path


class VersionScopeError(RuntimeError):
    pass


def version(value):
    if not isinstance(value, str) or not re.fullmatch(r'\d{1,4}\.\d{1,4}\.\d{1,4}', value):
        return None
    return tuple(map(int, value.split('.')))


def targets_for(environment, path=None):
    policy = json.loads(Path(path or Path(__file__).resolve().parents[1] / 'app-versions.json').read_text(encoding='utf8'))
    targets = policy.get(environment, {})
    if set(targets) != {'IOS', 'ANDROID'} or not all(version(v) for v in targets.values()):
        raise VersionScopeError('Confirmed mobile versions are required')
    return dict(targets)


def select_scope(rows, targets):
    if set(targets) != {'IOS', 'ANDROID'} or not all(version(v) for v in targets.values()):
        raise VersionScopeError('Invalid mobile targets')
    selected, groups = [], defaultdict(lambda: dict(events=0, labels=set()))
    for row in rows:
        platform = row.get('platform')
        if platform not in targets or row.get('app_version') == targets[platform]:
            selected.append(row)
            continue
        actual = row.get('app_version')
        parsed = version(actual)
        kind = 'older' if parsed and parsed < version(targets[platform]) else 'newer_or_other' if parsed else 'unknown'
        # Only version identifiers and aggregate counts are retained, never raw event values.
        key = (platform, actual if parsed else '(버전 미확인)', kind)
        groups[key]['events'] += int(row['event_count'])
        groups[key]['labels'].add(row.get('event_label'))
    reference = [dict(platform=p, app_version=v, classification=kind, events=g['events'], labels=len(g['labels']))
                 for (p, v, kind), g in sorted(groups.items())]
    return selected, dict(targets=dict(targets), reference=reference,
                          excluded_events=sum(g['events'] for g in reference))


def audit_newer_versions(catalog, primary, all_rows, targets):
    """Audit each newer version separately using the environment's existing query results."""
    from .contracts import compare
    from .environment_evidence import value_collections

    groups = defaultdict(list)
    for row in primary:
        platform, release = row.get('platform'), row.get('app_version')
        parsed = version(release)
        if platform in targets and parsed and parsed > version(targets[platform]):
            groups[platform, release].append(row)
    earliest = {}
    for row in all_rows:
        key = row.get('platform'), row.get('app_version')
        ts = row.get('first_event_ts')
        if key in groups and ts is not None:
            earliest[key] = min(ts, earliest.get(key, ts))

    candidates = []
    for (platform, release), rows in sorted(groups.items(), key=lambda item: (item[0][0], version(item[0][1])), reverse=True):
        expected = {label for label, contracts in catalog['by_label'].items()
                    if any(platform in contract['platforms'] for contract in contracts)}
        seen = {item['label'] for item in value_collections(catalog, rows)}
        result = compare(catalog, rows)
        findings = result['findings']
        mismatch = {item['label'] for item in findings} & seen & expected
        observed = earliest.get((platform, release))
        kst = timezone(timedelta(hours=9))
        candidates.append(dict(platform=platform, app_version=release, baseline=targets[platform],
            first_seen_kst=datetime.fromtimestamp(observed / 1_000_000, kst).isoformat(timespec='seconds') if observed is not None else None,
            events=sum(int(row['event_count']) for row in rows), observed_labels=result['observed_labels'],
            platform_summary=result['platform_summary'],
            unobserved_platform_contracts=result['unobserved_platform_contracts'],
            normal=len((seen & expected) - mismatch), mismatch=len(mismatch),
            unobserved=len(expected - seen), outside=len(seen - expected), findings=findings))
    return candidates
