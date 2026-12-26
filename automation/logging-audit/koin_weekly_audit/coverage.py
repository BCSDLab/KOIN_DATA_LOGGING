"""Account for each source document and fail closed on unhandled current fields."""
import hashlib
import html
import re
from collections import Counter

from .contracts import clean, current_lines


def classify_documents(pages, rows):
    by_notion_id = {p.get('notion_id'): r for p, r in zip(pages, rows) if p.get('notion_id')}
    for page, row in zip(pages, rows):
        row['document_id'] = page.get('id', page['url'])
        row['content_sha256'] = hashlib.sha256(page['text'].encode('utf8')).hexdigest()
        row['parser_status'] = row['status']
        row['requires_review'] = False
        lines = current_lines(page)
        current = '\n'.join(lines)
        fields = re.findall(r'^\s*(?:[-*]\s*)?event_label\s*[:：]\s*(.+)', current, re.M)
        declared = set()
        for field in fields:
            labels = re.findall(r'(?<![A-Za-z0-9_])[a-z][a-z0-9_]*(?:__[a-z0-9_]+)+(?![A-Za-z0-9_])', field)
            literal = field.strip(' ”“\'"')
            if not labels and re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', literal):
                labels = [literal]
            declared.update(labels)
        row['declared_current_labels'] = sorted(declared)
        row['unhandled_current_labels'] = sorted(declared - set(row['labels']))
        if row['status'] == 'legacy_document':
            row['reason'] = '문서 제목·서비스·원문 상태에서 레거시로 명시'
        elif row['status'] == 'parsed':
            row['reason'] = '현행 계약의 명시된 필드 추출 완료'
            if row['unhandled_current_labels']:
                row.update(status='current_contract_incomplete', requires_review=True,
                           reason='현행 event_label 중 추출되지 않은 항목 존재')
        elif re.search(r'기준 명세\s*:', current):
            ids = re.findall(r'기준 명세\s*:.*?https://app\.notion\.com/p/([a-f0-9]{32})', current)
            targets = [by_notion_id.get(i) for i in ids]
            if targets and all(t and t['labels'] for t in targets):
                row.update(status='canonical_reference', reason='명시된 기준 명세가 현행 계약에 포함됨',
                           reference_urls=[t['url'] for t in targets],
                           referenced_labels=sorted({label for t in targets for label in t['labels']}))
            else:
                row.update(status='current_contract_incomplete', requires_review=True,
                           reason='기준 명세가 누락되었거나 현행 계약 추출 실패')
        elif re.search(r'레거시\s*:', current) and not fields:
            row.update(status='legacy_document', reason='새 로깅 구간에 통합·중단 레거시로 명시')
        elif fields or re.search(r'event_name\s*[:：]\s*[”"\']?DA[12]\b', clean(page['text'])):
            row.update(status='current_contract_incomplete', requires_review=True,
                       reason='현행 필드가 있으나 계약 추출 실패')
        elif row['historical_labels']:
            row.update(status='historical_only', reason='과거 label만 명시되어 과거 수집 감지에 포함')
        else:
            row.update(status='reference_note', reason='현행 계약 필드가 없는 검토 메모·사진·저장 지시')
    return rows


def summarize_coverage(rows):
    pending = [row['url'] for row in rows if row.get('requires_review')]
    return dict(total_documents=len(rows), statuses=dict(Counter(row['status'] for row in rows)),
                accounted_documents=len(rows) - len(pending), review_required=len(pending),
                review_urls=pending, complete=not pending)


def coverage_markdown(rows):
    summary = summarize_coverage(rows)
    lines = ['# 전체 명세 문서 검수 범위', '',
             f"문서 {summary['total_documents']}개 · 분류 완료 {summary['accounted_documents']}개 · 현행 추출 확인 필요 {summary['review_required']}개", '',
             '과거 label은 지속 수집 감지에 사용합니다. 필드가 없는 사진·메모는 독립 이벤트 계약으로 추정하지 않습니다.', '',
             '| 문서 | 분류 | 근거 | label 또는 기준 명세 |', '| --- | --- | --- | --- |']
    for row in rows:
        labels = row['labels'] or row.get('referenced_labels') or row['historical_labels']
        detail = ', '.join(labels) or '명시된 event_label 없음'
        title = html.escape(row['title']).replace('|', '&#124;').replace('[', '&#91;').replace(']', '&#93;')
        cells = [f"[{title}]({row['url']})",
                 row['status'], row['reason'], html.escape(detail).replace('|', '&#124;')]
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines) + '\n'
