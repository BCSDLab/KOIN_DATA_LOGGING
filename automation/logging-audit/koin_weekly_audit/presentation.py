"""Check display-only legacy headings without changing the Notion contract."""
import hashlib
import re


def legacy_display_title(title):
    if title.startswith('[레거시] '):
        return title.rstrip()
    for marker, note in [('[레거시·중복 원문] ', '중복 원문'),
                         ('[레거시·중복 명세] ', '중복 명세'),
                         ('[레거시·이관 원문] ', '이관 원문'),
                         ('[레거시 원문] ', '원문')]:
        if title.startswith(marker):
            return '[레거시] ' + title[len(marker):].rstrip() + ' · ' + note
    return '[레거시] ' + title.rstrip()


def apply_legacy_presentation(root, index):
    import json
    path = root / 'docs/current/legacy-presentation.json'
    if not path.is_file():
        return
    seen = set()
    for item in json.loads(path.read_text(encoding='utf8'))['pages']:
        rel = item['path']
        previous = index.get(rel)
        if (not previous or rel in seen or previous['notion_id'] != item['notion_id'] or
                previous['title'] != item['original_title'] or
                previous['output_sha256'] != item['original_output_sha256'] or
                rel.split('/')[1].startswith(('02-', '22-')) or
                not (re.search('레거시|래거시', rel.split('/')[1] + previous['title']) or
                     re.search(r'(?m)^원문 상태:\s*레거시\s*$',
                               (root/rel).read_text(encoding='utf8').split('<!-- notion-body:start -->')[0])) or
                item['display_title'] != legacy_display_title(previous['title'])):
            raise ValueError('Invalid legacy display title identity')
        raw = (root / rel).read_bytes()
        heading = ('# ' + item['display_title'] + '\n').encode()
        original = ('# ' + item['original_title'] + '\n').encode()
        if (not raw.startswith(heading) or
                hashlib.sha256(original + raw[len(heading):]).hexdigest() != item['original_output_sha256'] or
                hashlib.sha256(raw).hexdigest() != item['output_sha256']):
            raise ValueError('Legacy display changed content beyond its heading')
        index[rel] = dict(previous, output_sha256=item['output_sha256'])
        seen.add(rel)
