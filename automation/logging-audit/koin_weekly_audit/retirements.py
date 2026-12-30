"""User-confirmed removals remain accounted for in the historical source index."""
import json


def apply_retirements(root, index):
    path = root/'docs/current/retired-spec-pages.json'
    if not path.is_file():
        return []
    seen = set()
    retired = []
    for item in json.loads(path.read_text(encoding='utf8'))['pages']:
        rel = item['path']
        previous = index.get(rel)
        allowed = rel.startswith('event-log/22-복덕방-레거시/') or (
            rel.startswith('event-log/11-콜밴팟/') and '동아리' in (previous or {}).get('title', ''))
        if (not allowed or not previous or rel in seen or
                previous['notion_id'] != item['notion_id'] or
                previous['output_sha256'] != item['original_output_sha256'] or
                item.get('user_confirmed') is not True or item.get('notion_status') != 'in_trash' or
                (root/rel).exists()):
            raise ValueError('Invalid user-confirmed specification removal')
        seen.add(rel)
        retired.append(index.pop(rel))
    return retired
