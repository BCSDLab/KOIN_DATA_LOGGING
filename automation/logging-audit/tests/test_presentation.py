import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from koin_weekly_audit.presentation import apply_legacy_presentation, legacy_display_title


class LegacyPresentationTest(unittest.TestCase):
    def test_legacy_markers_are_shown_once_and_keep_their_note(self):
        for prefix, note in [('[레거시 원문]', '원문'), ('[레거시·중복 명세]', '중복 명세'),
                             ('[레거시·중복 원문]', '중복 원문'), ('[레거시·이관 원문]', '이관 원문')]:
            with self.subTest(prefix=prefix):
                result = legacy_display_title(prefix+' 시간표')
                self.assertEqual(result, '[레거시] 시간표 · '+note)
                self.assertEqual(legacy_display_title(result), result)

    def make(self, folder):
        root = Path(folder)
        rel = 'event-log/04-서비스-레거시/sample.md'
        title = '기존 동작'
        raw = ('# '+title+'\n\n- event_label: old\n- value: 기존 값\n').encode()
        updated = raw.replace(('# '+title).encode(), ('# [레거시] '+title).encode(), 1)
        file = root/rel
        file.parent.mkdir(parents=True)
        file.write_bytes(updated)
        index = {rel: dict(path=rel, notion_id='a'*32, title=title,
                          output_sha256=hashlib.sha256(raw).hexdigest())}
        entry = dict(path=rel, notion_id='a'*32, original_title=title,
                     display_title='[레거시] '+title,
                     original_output_sha256=hashlib.sha256(raw).hexdigest(),
                     output_sha256=hashlib.sha256(updated).hexdigest())
        registry = root/'docs/current/legacy-presentation.json'
        registry.parent.mkdir(parents=True)
        registry.write_text(json.dumps({'pages': [entry]}), encoding='utf8')
        return root, file, index, registry, entry

    def test_heading_only_keeps_original_notion_identity(self):
        with tempfile.TemporaryDirectory() as folder:
            root, file, index, _, _ = self.make(folder)
            apply_legacy_presentation(root, index)
            record = next(iter(index.values()))
            self.assertEqual(record['title'], '기존 동작')
            self.assertEqual(record['output_sha256'], hashlib.sha256(file.read_bytes()).hexdigest())

    def test_field_change_cannot_be_hidden_by_updating_display_hash(self):
        with tempfile.TemporaryDirectory() as folder:
            root, file, index, registry, entry = self.make(folder)
            file.write_bytes(file.read_bytes().replace('기존 값'.encode(), '다른 값'.encode()))
            entry['output_sha256'] = hashlib.sha256(file.read_bytes()).hexdigest()
            registry.write_text(json.dumps({'pages': [entry]}), encoding='utf8')
            with self.assertRaisesRegex(ValueError, 'beyond its heading'):
                apply_legacy_presentation(root, index)

    def test_wrong_source_or_display_title_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root, _, index, registry, entry = self.make(folder)
            entry['display_title'] = '[레거시] 다른 동작'
            registry.write_text(json.dumps({'pages': [entry]}), encoding='utf8')
            with self.assertRaisesRegex(ValueError, 'identity'):
                apply_legacy_presentation(root, index)
