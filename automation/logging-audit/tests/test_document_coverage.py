import tempfile
import unittest
from datetime import date

from koin_weekly_audit.contracts import build_catalog
from koin_weekly_audit.coverage import summarize_coverage
from run import audit
from test_runner import Collector
from test_weekly_audit import page, SPEC, OBS


class DocumentCoverageTest(unittest.TestCase):
    def test_source_lifecycle_excludes_preserved_draft(self):
        legacy = page('원문 상태: 레거시\n' + SPEC)
        catalog = build_catalog([legacy])
        self.assertEqual(catalog['by_label'], {})
        self.assertIn(OBS['event_label'], catalog['legacy_by_label'])
        self.assertEqual(catalog['coverage'][0]['status'], 'legacy_document')

    def test_historical_labels_preserve_ampersand(self):
        catalog = build_catalog([page('- event_name: CAMPUS\n- event_label: “club_Q&A_add”')])
        self.assertIn('club_Q&A_add', catalog['legacy_by_label'])
        self.assertEqual(catalog['coverage'][0]['status'], 'historical_only')

    def test_standalone_current_definition_is_not_skipped(self):
        catalog = build_catalog([page(SPEC.replace('- 새 로깅\n', ''))])
        self.assertIn(OBS['event_label'], catalog['by_label'])

    def test_explicit_reference_requires_covered_canonical_target(self):
        target = dict(page(SPEC), notion_id='a' * 32)
        reference = dict(page('## 새 로깅\n- event_name: DA1\n- 기준 명세: [기준](https://app.notion.com/p/' + 'a' * 32 + ')'), url='reference')
        catalog = build_catalog([reference, target])
        self.assertEqual(catalog['coverage'][0]['status'], 'canonical_reference')
        self.assertEqual(catalog['coverage'][0]['referenced_labels'], [OBS['event_label']])
        self.assertFalse(summarize_coverage(build_catalog([reference])['coverage'])['complete'])

    def test_current_fields_without_label_block_query_and_delivery(self):
        class Incomplete(Collector):
            def collect(self):
                source = super().collect()
                source['pages'].append(page('## 새 로깅\n- event_name: DA1\n- screen_view: room_detail'))
                return source

        def forbidden(*args, **kwargs):
            self.fail('Incomplete current contract must block external access')

        with tempfile.TemporaryDirectory() as folder:
            reports = audit(date(2026, 12, 14), folder, folder + '/state', collector=Incomplete(), query=forbidden, sender=forbidden)
        for report in reports.values():
            self.assertFalse(report['complete'])
            self.assertEqual(report['source_diagnostics']['code'], 'github_current_contract_unparsed')
            self.assertEqual(report['delivery_status'], 'not_requested')

    def test_reference_notes_are_accounted_without_inventing_contracts(self):
        catalog = build_catalog([page('사진 참고. 키워드를 DB에 저장한다.')])
        self.assertEqual(catalog['by_label'], {})
        self.assertEqual(catalog['coverage'][0]['status'], 'reference_note')
        self.assertTrue(summarize_coverage(catalog['coverage'])['complete'])

    def test_unrecognized_current_heading_cannot_hide_da_fields(self):
        text = '## 과거 로깅\n- event_label: old_label\n## 신규 계약\n- event_name: DA1\n- event_label: new__room__click'
        catalog = build_catalog([page(text)])
        self.assertFalse(summarize_coverage(catalog['coverage'])['complete'])
