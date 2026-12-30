import copy
import json
import tempfile
import unittest
from pathlib import Path

from koin_weekly_audit.retirements import apply_retirements


class RetirementTest(unittest.TestCase):
    def fixture(self, root, rel='event-log/11-콜밴팟/club.md'):
        record = dict(path=rel, title='동아리 클릭', notion_id='a'*32, output_sha256='b'*64)
        item = dict(path=rel, notion_id=record['notion_id'],
                    original_output_sha256=record['output_sha256'],
                    user_confirmed=True, notion_status='in_trash')
        registry = root/'docs/current/retired-spec-pages.json'
        registry.parent.mkdir(parents=True)
        registry.write_text(json.dumps({'pages': [item]}), encoding='utf8')
        return {rel: record}, item, registry

    def test_confirmed_misplaced_club_is_accounted_for(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            index, _, _ = self.fixture(root)
            removed = apply_retirements(root, index)
            self.assertEqual(len(removed), 1)
            self.assertFalse(index)

    def test_current_service_cannot_be_retired(self):
        for rel in ['event-log/02-복덕방/current.md', 'event-log/23-동아리/current.md']:
            with self.subTest(rel=rel), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                index, _, _ = self.fixture(root, rel)
                with self.assertRaises(ValueError):
                    apply_retirements(root, index)

    def test_unconfirmed_or_changed_identity_is_rejected(self):
        for field, value in [('user_confirmed', False), ('notion_status', 'active'),
                             ('notion_id', 'c'*32), ('original_output_sha256', 'd'*64)]:
            with self.subTest(field=field), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                index, item, registry = self.fixture(root)
                bad = copy.deepcopy(item)
                bad[field] = value
                registry.write_text(json.dumps({'pages': [bad]}), encoding='utf8')
                with self.assertRaises(ValueError):
                    apply_retirements(root, index)

    def test_retired_file_must_actually_be_removed(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            index, item, _ = self.fixture(root)
            file = root/item['path']
            file.parent.mkdir(parents=True)
            file.write_text('still present', encoding='utf8')
            with self.assertRaises(ValueError):
                apply_retirements(root, index)
