"""Daily, read-only collection; update one managed Notion summary, never Slack."""
import argparse
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path

from run import audit, KST
from koin_weekly_audit.notify import detail_markdown

PAGE = '4230221954bc815fa3e0e2323d99ff8c'
MARKER = '오늘의 로깅 검수'
TABLE_HEADER = ['환경', '플랫폼', '정상', '불일치', '미관측', '명세 밖', '검수 상태']
REASONS = {'value_missing':'value 누락', 'fixed_value_mismatch':'고정 value 불일치',
           'enum_value_mismatch':'허용 value 불일치', 'event_name_mismatch':'event_name 불일치',
           'event_category_mismatch':'category 불일치', 'screen_view_mismatch':'화면 불일치',
           'previous_naming_label':'이전 네이밍', 'historical_label_still_collected':'과거 로그 지속',
           'legacy_event_name':'과거 event_name', 'unregistered_label':'명세 밖 라벨',
           'specification_conflict':'명세 확인 필요', 'platform_mismatch':'미지원 플랫폼'}


def summary_text(reports, catalog, table_rows=None):
    """Count unique labels; never add overlapping field-failure counts."""
    periods = {(r['start'],r['end']) for r in reports.values()}
    if len(periods)!=1 or set(reports)!={'stage','production'}:
        raise ValueError('Both environments and one period are required')
    start,end=next(iter(periods))
    lines=[MARKER, (f'{end} 하루 기준' if start==end else f'{start} ~ {end}')+' · 오늘 수집은 잠정',
           '갱신: '+max(r['as_of_kst'] for r in reports.values())]
    if table_rows is None:
        lines.append('플랫폼별 수집 상태')
    priorities=[]
    for env,name in [('stage','Stage'),('production','Production')]:
        r=reports[env]
        status='입력 대기·잠정' if not r.get('complete') else '관측 범위 검수'
        for platform,short in [('IOS','iOS'),('ANDROID','Android'),('WEB','Web')]:
            supported={label for label,cs in catalog['by_label'].items() if any(platform in c['platforms'] for c in cs)}
            seen={row['label'] for row in r.get('value_collection',[]) if row['platform']==platform}
            findings=[f for f in r.get('findings',[]) if platform in f.get('platforms',[])]
            bad={f['label'] for f in findings}&supported&seen
            counts=[len((seen&supported)-bad),len(bad),len(supported-seen),len(seen-supported)]
            version=r.get('version_scope',{}).get('targets',{}).get(platform,'')
            display_platform=' '.join(filter(None,(short,version)))
            if r.get('failure_type'):
                if table_rows is None:
                    lines.append(f'{name} {short} {version}: 조회 실패 · 기존 상세를 정상으로 간주하지 않음')
                else:
                    table_rows.append([name,display_platform,'—','—','—','—','조회 실패'])
                continue
            if table_rows is None:
                lines.append(f'{name} {short} {version}: 불일치 {counts[1]} · 미관측 {counts[2]} · 명세 밖 {counts[3]} · 정상 {counts[0]} · '+status)
            else:
                table_rows.append([name,display_platform,*map(str,counts),status])
                continue
            for f in findings:
                label=f.get('label') or '(라벨 없음)'
                if not re.fullmatch(r'[A-Za-z0-9_ ()-]{1,180}',label):label='라벨 형식 확인 필요'
                contracts=catalog['by_label'].get(label,[])
                title=contracts[0].get('title',label) if contracts else label
                title=re.sub(r'^[\d\s.,·-]+','',title).replace('_',' ')
                expected=f.get('platform_expected_values',{}).get(platform,f.get('expected_values',[]))
                target=' / '.join(str(v).strip(' "“”') for v in expected[:2])
                if f['reason']=='value_missing':action='value 누락 → '+target
                elif f['reason']=='specification_conflict':action='명세 담당자가 기준을 먼저 확인'
                elif label.startswith('cafeteria__dining__'):action='동결 범위 확인 필요 · 수정 보류'
                else:
                    actual=f.get('platform_observed_values',{}).get(platform,[])
                    shown=' / '.join(str(v) for v in actual[:2]) if f.get('field') in ('event_name','screen_view','event_category','platform') else ''
                    action=REASONS.get(f['reason'],'파라미터 확인')+(' '+shown if shown else '')+(' → '+target if target else '')
                tier=0 if f['reason'] in ('value_missing','fixed_value_mismatch','enum_value_mismatch','event_name_mismatch','event_category_mismatch','screen_view_mismatch') and not label.startswith('cafeteria__dining__') else 1
                priorities.append((tier,f.get('platform_counts',{}).get(platform,0),env,platform,label,action,title))
    if table_rows is not None:
        return '\n'.join(lines)
    lines+=['','우선 확인']
    used=set()
    for tier,count,env,p,label,reason,title in sorted(priorities,key=lambda x:(x[0],-x[1],x[2:])):
        key=(env,p,label)
        if key in used:continue
        used.add(key);lines.append(f'• {env}/{p} {title}: {reason}')
        if len(used)==3:break
    if not used:lines.append('• 확인된 오류 없음. 미관측·입력 대기는 정상 수집과 구분합니다.')
    lines+=['','미관측 ≠ 미구현. 담당자 실행 체크와 과거 기록은 아래 상세에 보존합니다.']
    return '\n'.join(lines)


def notion_request(token,method,path,payload=None):
    req=urllib.request.Request('https://api.notion.com/v1/'+path,method=method,
        headers={'Authorization':'Bearer '+token,'Notion-Version':'2025-09-03','Content-Type':'application/json'},
        data=None if payload is None else json.dumps(payload).encode('utf8'))
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req,timeout=40) as response:return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code==429 and attempt<3:
                delay=exc.headers.get('Retry-After','1')
                time.sleep(min(10,int(delay)) if delay.isdigit() else 1)
                continue
            raise RuntimeError('Notion HTTP '+str(exc.code)+'; check report access and API response') from None
        except (OSError,ValueError):raise RuntimeError('Notion request failed; check report before retrying') from None


def plain(block):
    return ''.join(t.get('plain_text',t.get('text',{}).get('content','')) for t in block.get('paragraph',{}).get('rich_text',[]))


def probe_write(token,request=None):
    if not token:raise RuntimeError('Notion report token missing')
    call=request or (lambda method,path,payload=None:notion_request(token,method,path,payload))
    page=call('GET','blocks/'+PAGE+'/children?page_size=100')
    if page.get('has_more'):raise RuntimeError('Probe requires a bounded report header')
    matches=[b for b in page['results'] if b.get('type')=='paragraph' and plain(b).splitlines()[0:1]==[MARKER]]
    if len(matches)!=1:raise RuntimeError('Expected exactly one managed summary paragraph')
    block=matches[0];rich=[]
    for item in block['paragraph']['rich_text']:
        if item['type']!='text':raise RuntimeError('Probe only supports existing plain-text report summary')
        rich.append({k:item[k] for k in ('type','text','annotations') if k in item})
    call('PATCH','blocks/'+block['id'],{'paragraph':{'rich_text':rich}})
    final=call('GET','blocks/'+block['id'])
    if plain(final)!=plain(block):raise RuntimeError('Notion probe readback mismatch')
    return {'notion_write_verified':True,'content_unchanged':True,'bigquery_queried':False,'slack_sent':False}


def version_rows(report, environment):
    rows=[]
    for platform, name in [('IOS','iOS'),('ANDROID','Android')]:
        matches=[candidate for candidate in report.get('version_candidates',[]) if candidate['platform']==platform]
        if not matches:
            status='조회 실패' if report.get('failure_type') else '입력 대기' if not report.get('complete') else '새 버전 미관측'
            rows.append([environment+' · 후보',name,'—','—','—','—',status])
            continue
        candidate=matches[0]
        first=candidate['first_seen_kst']
        seen='최근 4일 첫 관측 '+first[5:16].replace('T',' ')+' KST' if first else '관측 시각 확인 불가'
        extra=f' · 외 {len(matches)-1}개는 상세' if len(matches)>1 else ''
        rows.append([environment+' · 후보',name+' '+candidate['app_version'],
            *[str(candidate[key]) for key in ('normal','mismatch','unobserved','outside')],
            f"검수 로그 {candidate['events']:,}건 · {seen}{extra}"])
    return rows


def version_details(report, environment):
    lines=[f'## {environment} iOS·Android 새 버전 검수', '',
           '기준 버전보다 높은 버전의 오늘 로그를 각각 검수합니다. 관측 시각은 조회한 최근 4일 범위에 해당합니다.', '']
    candidates=report.get('version_candidates',[])
    if not candidates:
        lines.append('조회 실패' if report.get('failure_type') else
                     '입력 대기' if not report.get('complete') else '새 버전 관측 없음')
    for row in candidates:
        lines += [f"### {row['platform']} {row['app_version']} (기준 {row['baseline']})", '',
                  f"첫 관측 {row['first_seen_kst'] or '미확인'} · 검수 로그 {row['events']:,}건",
                  f"정상 {row['normal']} · 불일치 {row['mismatch']} · 미관측 {row['unobserved']} · 명세 밖 {row['outside']}", '']
        for finding in row['findings']:
            label=finding.get('label','')
            label=label if re.fullmatch(r'[A-Za-z0-9_ ()-]{1,180}',label) else '라벨 형식 확인 필요'
            lines.append(f"- `{label}` · {REASONS.get(finding['reason'],'확인 필요')} · {finding['platform_counts'].get(row['platform'],0)}건")
        lines.append('')
    return '\n'.join(lines)


def update_summary_table(call, page_blocks, summary, rows):
    """Only the table immediately after the managed paragraph belongs to the daily summary."""
    expected=[TABLE_HEADER,*rows]
    if len(rows) not in (6,8,10) or any(len(row)!=len(TABLE_HEADER) for row in rows):
        raise ValueError('Invalid daily report table dimensions')

    def cells(row):
        return [[{'type':'text','text':{'content':value}}] for value in row]

    def read_rows(table):
        page=call('GET','blocks/'+table['id']+'/children?page_size=100')
        blocks=page['results']
        if page.get('has_more') or len(blocks) not in range(7,len(expected)+1,2) or any(b['type']!='table_row' for b in blocks):
            raise RuntimeError('Unexpected daily report table rows')
        values=[[''.join(t.get('plain_text',t.get('text',{}).get('content','')) for t in cell)
                 for cell in b['table_row']['cells']] for b in blocks]
        return blocks,values

    following=page_blocks[page_blocks.index(summary)+1:]
    if following and following[0]['type']=='table':
        table=following[0]
        blocks,old=read_rows(table)
        if old[0]!=TABLE_HEADER or table['table']['table_width']!=len(TABLE_HEADER):
            raise RuntimeError('Table after daily summary has an unexpected header')
        if len(old)<len(expected):
            call('PATCH','blocks/'+table['id']+'/children',{'children':[
                {'type':'table_row','table_row':{'cells':cells(row)}} for row in expected[len(old):]]})
        for block,before,after in zip(blocks[1:],old[1:],rows):
            if before!=after:
                call('PATCH','blocks/'+block['id'],{'table_row':{'cells':cells(after)}})
    else:
        body={'type':'table','table':{'table_width':len(TABLE_HEADER),
              'has_column_header':True,'has_row_header':False,'children':[
                  {'type':'table_row','table_row':{'cells':cells(row)}} for row in expected]}}
        result=call('PATCH','blocks/'+PAGE+'/children',{'after':summary['id'],'children':[body]})
        table,=result['results']
    _,saved=read_rows(table)
    if saved!=expected:
        raise RuntimeError('Notion daily table readback mismatch')
    return table['id']


def publish(token,text,detail_url,request=None,*,table_rows=None):
    """Update the managed summary and its table while preserving historical blocks."""
    if not token:raise RuntimeError('Notion report token missing')
    if not text.startswith(MARKER+'\n'):raise ValueError('Summary marker missing')
    if not re.fullmatch(r'https://github.com/BCSDLab/(?:KOIN_DATA_LOGGING|KOIN-DATA-LOGGING)/actions/runs/\d+(?:#summary-\d+)?',detail_url):
        raise ValueError('Invalid detail URL')
    call=request or (lambda method,path,payload=None:notion_request(token,method,path,payload))
    blocks=[];cursor=None;seen=set()
    while True:
        path='blocks/'+PAGE+'/children?page_size=100'
        if cursor:path+='&start_cursor='+urllib.parse.quote(cursor,safe='')
        page=call('GET',path);blocks.extend(page['results'])
        if not page.get('has_more'):break
        cursor=page.get('next_cursor')
        if not cursor or cursor in seen:raise RuntimeError('Notion pagination incomplete')
        seen.add(cursor)
    matches=[b for b in blocks if b.get('type')=='paragraph' and plain(b).splitlines()[0:1]==[MARKER]]
    if len(matches)!=1:raise RuntimeError('Expected exactly one managed summary paragraph')
    table_id=update_summary_table(call,blocks,matches[0],table_rows) if table_rows is not None else None
    rich=[{'type':'text','text':{'content':text[i:i+1800]}} for i in range(0,len(text),1800)]
    rich.append({'type':'text','text':{'content':'\n상세 결과 보기','link':{'url':detail_url}}})
    payload={'paragraph':{'rich_text':rich}}
    block_id=matches[0]['id'];call('PATCH','blocks/'+block_id,payload)
    final=call('GET','blocks/'+block_id)
    if plain(final)!=text+'\n상세 결과 보기':raise RuntimeError('Notion summary readback mismatch')
    return {'page_id':PAGE,'block_id':block_id,'table_id':table_id,'readback_verified':True}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',default='reports/daily');parser.add_argument('--publish',action='store_true')
    parser.add_argument('--probe-notion',action='store_true')
    parser.add_argument('--probe-notion-write',action='store_true')
    args=parser.parse_args();today=datetime.now(KST).date();start=today
    if args.probe_notion_write:
        print(json.dumps(probe_write(os.getenv('NOTION_REPORT_TOKEN',''))));return
    if args.probe_notion:
        token=os.getenv('NOTION_REPORT_TOKEN','')
        if not token:raise RuntimeError('Notion report token missing')
        # A read-only connection probe: publishing is independently verified after deployment.
        page=notion_request(token,'GET','pages/'+PAGE)
        if page.get('id','').replace('-','')!=PAGE:raise RuntimeError('Unexpected report page')
        print(json.dumps({'notion_report_access':True,'writes':False,'slack_sent':False}));return
    # send is explicitly false and no webhook is needed by this entry point.
    reports=audit(start,args.output,'.audit-state/daily',send=False,end=today,include_intraday=True,discover_versions=True)
    environments=(('production','Production'),('stage','Stage'))
    if os.getenv('GITHUB_STEP_SUMMARY'):
        version_sections=[version_details(reports[key],name) for key,name in environments]
        Path(os.environ['GITHUB_STEP_SUMMARY']).write_text('\n\n'.join([*version_sections,detail_markdown(reports)]),encoding='utf8')
    folder=Path(args.output)/(start.isoformat()+'_to_'+today.isoformat())
    catalog=json.loads((folder/'contract-snapshot.json').read_text(encoding='utf8')) if (folder/'contract-snapshot.json').is_file() else {'by_label':{}}
    rows=[]
    text=summary_text(reports,catalog,rows);(folder/'notion-summary.txt').write_text(text,encoding='utf8')
    for key,name in environments:
        rows.extend(version_rows(reports[key],name))
    (folder/'notion-table.json').write_text(json.dumps([TABLE_HEADER,*rows],ensure_ascii=False),encoding='utf8')
    detail=next((r.get('detail_url') for r in reports.values() if r.get('detail_url')),'')
    if args.publish:
        receipt=publish(os.getenv('NOTION_REPORT_TOKEN',''),text,detail,table_rows=rows)
        (folder/'notion-publish.json').write_text(json.dumps(receipt),encoding='utf8')
    print(json.dumps({'daily_summary_written':True,'notion_published':args.publish,'slack_sent':False}))
    if any(r.get('failure_type') for r in reports.values()):raise SystemExit(1)

if __name__=='__main__':
    try:main()
    except Exception as exc:
        # Neither a credential nor an HTTP request/response is printed.
        print('Daily report failed: '+str(exc) if type(exc) in (RuntimeError,ValueError) else 'Daily report failed: '+type(exc).__name__)
        raise SystemExit(2)
