import unittest
from daily_report import version_rows,summary_text,publish,probe_write,update_summary_table,MARKER,PAGE,TABLE_HEADER


def reports():
    return {e:dict(start='2026-11-23',end='2026-11-28',as_of_kst='2026-11-28T14:00:00+09:00',
                  complete=False,value_collection=[dict(label='club__club_list__filter__recruiting__click',platform='WEB')],
                  findings=[dict(label='club__club_list__filter__recruiting__click',platforms=['WEB'],reason=r,platform_counts={'WEB':2}) for r in ('value_missing','event_name_mismatch')]) for e in ('stage','production')}


class DailyTests(unittest.TestCase):
    def test_table_has_six_platforms_and_errors_are_not_counted_as_zero(self):
        source=reports()
        source['stage']['failure_type']='PermissionDenied'
        rows=[]
        text=summary_text(source,{'by_label':{}},rows)
        self.assertEqual(len(rows),6)
        self.assertEqual(rows[0],['Stage','iOS','—','—','—','—','조회 실패'])
        self.assertEqual(rows[-1][:2],['Production','Web'])
        self.assertNotIn('Stage Web :',text)

    def test_creates_one_table_and_updates_only_changed_rows(self):
        summary={'id':'managed','type':'paragraph'}
        history={'id':'history','type':'heading_2'}
        rows=[['Stage','iOS','0','0','0','0','잠정'] for _ in range(6)]
        table={'id':'managed-table','type':'table','table':{'table_width':7}}
        calls=[];saved=[]
        def request(method,path,payload=None):
            calls.append((method,path))
            if path=='blocks/'+PAGE+'/children':
                self.assertEqual(payload['after'],'managed')
                saved.extend(dict(block,id=str(i)) for i,block in enumerate(payload['children'][0]['table']['children']))
                return {'results':[table]}
            if method=='GET':
                self.assertEqual(path,'blocks/managed-table/children?page_size=100')
                return {'results':saved}
            if path=='blocks/managed-table/children':
                saved.extend(dict(block,id=str(i)) for i,block in enumerate(payload['children'],start=len(saved)))
                return {'results':saved[-2:]}
            row_id=int(path.split('/')[-1])
            saved[row_id]['table_row']=payload['table_row']
        self.assertEqual(update_summary_table(request,[summary,history],summary,rows),'managed-table')
        self.assertEqual([x[0]['text']['content'] for x in saved[0]['table_row']['cells']],TABLE_HEADER)
        calls.clear()
        changed=[rows[0][:],*rows[1:]]
        changed[0][2]='4'
        update_summary_table(request,[summary,table,history],summary,changed)
        self.assertEqual([call for call in calls if call[0]=='PATCH'],[('PATCH','blocks/1')])
        changed.extend(version_rows({'complete':True, 'version_candidates':[
            dict(platform='ANDROID',app_version='5.2.5',first_seen_kst='2026-11-29T22:43:16+09:00',
                 events=10,normal=2,mismatch=1,unobserved=3,outside=4)]},'Production'))
        self.assertEqual(changed[-2][-1],'새 버전 미관측')
        self.assertEqual(changed[-1][1:6],['Android 5.2.5','2','1','3','4'])
        calls.clear()
        update_summary_table(request,[summary,table,history],summary,changed)
        self.assertEqual([call for call in calls if call[0]=='PATCH'],[('PATCH','blocks/managed-table/children')])
        changed.extend(version_rows({'complete':True},'Stage'))
        calls.clear()
        update_summary_table(request,[summary,table,history],summary,changed)
        self.assertEqual([call for call in calls if call[0]=='PATCH'],[('PATCH','blocks/managed-table/children')])
        calls.clear()
        update_summary_table(request,[summary,table,history],summary,changed)
        self.assertFalse(any(method=='PATCH' for method,_ in calls))

    def test_write_probe_keeps_the_existing_text_and_does_not_collect(self):
        calls=[];paragraph={'id':'managed','type':'paragraph','paragraph':{'rich_text':[{'type':'text','text':{'content':MARKER+'\n기존 요약'},'plain_text':MARKER+'\n기존 요약'}]}}
        def request(method,path,payload=None):
            calls.append((method,path,payload))
            return {'results':[paragraph]} if '/children' in path else paragraph
        result=probe_write('test',request)
        self.assertTrue(result['content_unchanged']);self.assertFalse(result['bigquery_queried'])
        self.assertEqual(sum(c[0]=='PATCH' for c in calls),1)

    def test_overlapping_failures_count_one_label(self):
        catalog={'by_label':{'club__club_list__filter__recruiting__click':[{'platforms':['WEB']}]}}
        text=summary_text(reports(),catalog)
        self.assertIn('Stage Web : 불일치 1 · 미관측 0 · 명세 밖 0 · 정상 0',text)
        self.assertIn('입력 대기·잠정',text)
        self.assertEqual(text.count('• stage/WEB'),1)

    def test_missing_is_not_normal_or_implementation_failure(self):
        r=reports()
        for x in r.values():x['value_collection']=[];x['findings']=[]
        text=summary_text(r,{'by_label':{'new':[{'platforms':['WEB']}]}})
        self.assertIn('불일치 0 · 미관측 1 · 명세 밖 0 · 정상 0',text);self.assertIn('미관측 ≠ 미구현',text)

    def test_requires_both_environments_and_same_period(self):
        r=reports();del r['production']
        with self.assertRaises(ValueError):summary_text(r,{'by_label':{}})

    def test_only_managed_paragraph_is_updated_and_read_back(self):
        calls=[];state={'text':MARKER+'\nprevious'}
        def paragraph(id,text):return {'id':id,'type':'paragraph','paragraph':{'rich_text':[{'text':{'content':text}}]}}
        def request(method,path,payload=None):
            calls.append((method,path,payload))
            if path.startswith('blocks/'+PAGE+'/children'):
                return {'results':[paragraph('managed',state['text']),{'id':'manual','type':'to_do','to_do':{'checked':True}}]}
            if method=='PATCH':
                self.assertEqual(path,'blocks/managed');state['text']=''.join(x['text']['content'] for x in payload['paragraph']['rich_text'])
                return paragraph('managed',state['text'])
            return paragraph('managed',state['text'])
        detail_url='https://github.com/BCSDLab/KOIN_DATA_LOGGING/actions/runs/1#summary-2'
        result=publish('test',MARKER+'\n새 요약',detail_url,request)
        self.assertTrue(result['readback_verified']);self.assertEqual(sum(c[0]=='PATCH' for c in calls),1)
        self.assertTrue(all(c[1]!='blocks/manual' for c in calls))
        patch_payload=next(c[2] for c in calls if c[0]=='PATCH')
        self.assertEqual(patch_payload['paragraph']['rich_text'][-1]['text']['link']['url'],detail_url)

    def test_missing_or_duplicate_marker_does_not_write(self):
        for n in (0,2):
            calls=[]
            def request(method,path,payload=None):
                calls.append(method)
                return {'results':[{'id':str(i),'type':'paragraph','paragraph':{'rich_text':[{'text':{'content':MARKER}}]}} for i in range(n)]}
            with self.assertRaises(RuntimeError):publish('test',MARKER+'\nnew','https://github.com/BCSDLab/KOIN-DATA-LOGGING/actions/runs/1',request)
            self.assertNotIn('PATCH',calls)

    def test_invalid_link_or_missing_token_does_not_request(self):
        def fail(*a):self.fail('No network call allowed')
        with self.assertRaises(ValueError):publish('test',MARKER+'\nnew','https://evil.invalid',fail)
        with self.assertRaises(RuntimeError):publish('',MARKER+'\nnew','https://github.com/BCSDLab/KOIN-DATA-LOGGING/actions/runs/1',fail)

    def test_readback_failure_is_not_success(self):
        def request(method,path,payload=None):
            if '/children' in path:return {'results':[{'id':'managed','type':'paragraph','paragraph':{'rich_text':[{'text':{'content':MARKER}}]}}]}
            return {'type':'paragraph','paragraph':{'rich_text':[]}}
        with self.assertRaises(RuntimeError):publish('test',MARKER+'\nnew','https://github.com/BCSDLab/KOIN-DATA-LOGGING/actions/runs/1',request)

    def test_failure_does_not_show_zero_as_success(self):
        r=reports();r['stage']['failure_type']='PermissionDenied'
        self.assertIn('조회 실패',summary_text(r,{'by_label':{}}))
