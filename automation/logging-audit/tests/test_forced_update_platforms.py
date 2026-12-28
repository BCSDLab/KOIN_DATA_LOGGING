import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from koin_weekly_audit.github_source import GitHubSource
from koin_weekly_audit.notion_source import NotionSource
from koin_weekly_audit.contracts import build_catalog, compare

LABEL = 'main__forced_update__app_update__exit'
SPEC = '''## 새 로깅
- screen_view: forced_update
- event_name: DA1
- event_label: main__forced_update__app_update__exit
- value: 앱 이탈
- event_category: exit
'''


class ForcedUpdatePlatformTest(unittest.TestCase):
    def assert_scope(self, page, platforms):
        contract = build_catalog([page])['by_label'][LABEL][0]
        self.assertEqual(contract['platforms'], sorted(platforms))
        self.assertEqual(contract['status'], 'current' if platforms else 'unresolved')
        if platforms:
            catalog = build_catalog([page])
            for platform in ('IOS', 'ANDROID', 'WEB'):
                with self.subTest(platform=platform):
                    result = compare(catalog, [dict(event_name='DA1', event_label=LABEL,
                        screen_view='forced_update', event_category='exit', value='앱 이탈',
                        value_parameter_present=True, platform=platform, event_count=1)])
                    self.assertEqual([x['reason'] for x in result['findings']],
                                     ['platform_mismatch'] if platform == 'WEB' else [])

    def test_github_confirmed_platforms_and_missing_scope(self):
        with tempfile.TemporaryDirectory() as folder:
            paths = [f'event-log/{i % 21:02d}-service/{i}.md' for i in range(700)]
            for rel in paths:
                file = Path(folder, rel)
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text('# Sample\n', encoding='utf8')
            for platforms in ([], ['IOS', 'ANDROID']):
                with self.subTest(platforms=platforms):
                    Path(folder, paths[0]).write_text(
                        '# 강제 업데이트 이탈\n플랫폼: ' + ', '.join(platforms) + '\n' + SPEC,
                        encoding='utf8')
                    page = next(p for p in GitHubSource(folder, 'a' * 40, paths).collect()['pages']
                                if p['id'] == paths[0])
                    self.assert_scope(page, platforms)

    def test_notion_confirmed_platforms_and_missing_scope(self):
        for platforms in ([], ['IOS', 'ANDROID']):
            with self.subTest(platforms=platforms):
                source = NotionSource('unused', 'a' * 32,
                    request=lambda *_: self.fail('Unexpected network request'))
                obj = {'properties': {'platform': {'multi_select': [{'name': p} for p in platforms]}}}
                with patch.object(source, 'blocks', return_value=[]), \
                     patch.object(source, 'render', return_value=SPEC.splitlines()):
                    source.page('b' * 32, '강제 업데이트', obj=obj, is_row=True)
                self.assert_scope(source.pages[0], platforms)

