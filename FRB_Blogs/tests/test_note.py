import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from contextlib import closing
from urllib.error import HTTPError
from urllib.parse import urlsplit, parse_qs

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from collector_note import collect, NoRedirect
from article_sync import run
from repository import connect, apply_articles
from collector_qiita import normalize as qiita_normalize

CONFIG=json.loads((ROOT/'config'/'article_sync.json').read_text())
CONFIG.get('zenn', {})['enabled']=False
SOURCE=CONFIG['note']
USER=SOURCE['username']
BODY='<h2>見出し</h2><p>日本語の本文</p>'

def item(i, **kw):
    return dict(key=f'n{i:012x}', name=f'note記事{i}', price=0, status='published',type='TextNote', publishAt='2026-12-01T12:00:00+09:00', **kw)

def detail(i, **kw):
    data=dict(key=f'n{i:012x}', name=f'note記事{i}', price=0,status='published',type='TextNote', publish_at='2026-12-01T12:00:00+09:00',updated_at='2026-12-02T12:00:00+09:00',user={'urlname':USER},body=BODY,hashtag_notes=[{'hashtag':{'name':'FRB'}}])
    data.update(kw)
    return data

def fixture(entries, calls, overrides=None):
    pages=[entries[i:i+10] for i in range(0,len(entries),10)] or [[]]
    def fetch(url, timeout):
        calls.append(url)
        u=urlsplit(url)
        if '/contents' in u.path:
            p=int(parse_qs(u.query)['page'][0])-1
            return {'data':{'contents':pages[p],'isLastPage':p==len(pages)-1}}
        key=u.path.split('/')[-1]; i=int(key[1:],16)
        return {'data':detail(i, **((overrides or {}).get(i,{})))}
    return fetch

def scan(entries, *, full=True, limit=50, calls=None, overrides=None):
    return collect(SOURCE,full=full,limit=limit,fetch=fixture(entries, calls if calls is not None else [],overrides),sleep=lambda n:None)

class TestNote(unittest.TestCase):
    def test_full_pagination_and_html(self):
        calls=[]; pauses=[]
        rows,verified=collect(SOURCE,full=True,fetch=fixture([item(i) for i in range(23)],calls),sleep=pauses.append)
        self.assertEqual((len(rows),verified,len(calls),len(pauses)),(23,False,26,25))
        self.assertTrue(all(n>=1 for n in pauses))
        self.assertEqual((rows[0]['body'],rows[0]['body_markdown'],rows[0]['body_format']),(BODY,BODY,'html'))
        self.assertEqual(json.loads(rows[0]['tags']),['FRB'])
        self.assertEqual(rows[0]['url'],f'https://note.com/{USER}/n/n000000000000')
    def test_daily_limit(self):
        calls=[]; rows,verified=scan([item(i) for i in range(80)],full=False,calls=calls)
        self.assertEqual((len(rows),verified,len(calls)),(50,False,55))
    def test_exclusions(self):
        entries=[item(i) for i in range(6)]
        entries[1]['price']=100; entries[2]['canRead']=False; entries[3]['type']='ImageNote'; entries[4]['status']='draft'
        calls=[]; rows,_=scan(entries,calls=calls,overrides={5:{'is_limited':True}})
        self.assertEqual([r['title'] for r in rows],['note記事0'])
        self.assertEqual(len(calls),3)
    def test_fallback_timestamp_and_tags(self):
        rows,_=scan([item(1)],overrides={1:{'updated_at':None,'hashtag_notes':None,'hashtags':[{'name':'日本語'},'FRB'],'note_draft':{'body':'private'}}})
        self.assertEqual(rows[0]['published_at'],rows[0]['updated_at'])
        self.assertEqual(json.loads(rows[0]['tags']),['日本語','FRB'])
        self.assertNotIn('private',rows[0]['raw_data'])
    def test_bad_detail(self):
        for bad in ({'body':''},{'user':{'urlname':'other'}},{'price':None},{'key':'nwrong'},{'publish_at':'bad'}):
            with self.subTest(bad=bad),self.assertRaises(ValueError): scan([item(1)],overrides={1:bad})
    def test_duplicates_invalid_envelope(self):
        with self.assertRaises(ValueError): scan([item(1),item(1)])
        with self.assertRaises(ValueError): collect(SOURCE,full=True,fetch=lambda *a:{'message':'error'},sleep=lambda n:None)
        self.assertEqual(scan([]),([],False))
    def test_http_failure_stops(self):
        for code in (403,429):
            calls=[]; good=fixture([item(1),item(2)],calls)
            def fetch(url,timeout):
                if url.endswith('n000000000002'):
                    raise HTTPError(url,code,'blocked',{},None)
                return good(url,timeout)
            with self.assertRaises(HTTPError): collect(SOURCE,full=True,fetch=fetch,sleep=lambda n:None)
            self.assertEqual(len(calls),2)
        self.assertIsNone(NoRedirect().redirect_request(None,None,302,'',{},'https://example.com'))
    def test_batch_atomicity_and_no_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); cfg=copy.deepcopy(CONFIG); cfg['qiita']['enabled']=False; cfg['hatena']['enabled']=False
            dbpath=root/cfg['paths']['database']
            q=qiita_normalize(dict(id='q',title='Qiita',url='https://qiita.com/tamasub/items/q',body='keep',created_at='2026-12-01',updated_at='2026-12-01'))
            with closing(connect(dbpath)) as db: apply_articles(db,'qiita',[q])
            calls=[]
            def initial(c,*,full,limit):
                calls.append(full); return scan([item(1),item(2)],full=full)
            self.assertEqual(run(cfg,root,'daily',note_collector=initial),0)
            self.assertEqual(calls,[True])
            with closing(connect(dbpath)) as db:
                with db: db.execute("UPDATE articles SET category='launch',memo='人間' WHERE platform='note' AND article_id='n000000000001'")
            def daily(c,*,full,limit):
                calls.append(full); return scan([item(1)],full=full,overrides={1:{'body':'<p>変更</p>'}})
            self.assertEqual(run(cfg,root,'daily',note_collector=daily),0)
            self.assertEqual(calls,[True,False])
            # Even if a future collector mistakenly claims completeness, note never marks candidates.
            self.assertEqual(run(cfg,root,'full',note_collector=lambda *a,**k:(daily(None,full=True,limit=50)[0],True)),0)
            with closing(connect(dbpath)) as db:
                before=[tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')]
                self.assertEqual(len(before),3)
                self.assertEqual(tuple(db.execute("SELECT category,memo,body FROM articles WHERE article_id='n000000000001'").fetchone()),('launch','人間','<p>変更</p>'))
                self.assertEqual(db.execute('SELECT sum(is_deleted_candidate) FROM articles').fetchone()[0],0)
            def fail(*a,**kw): raise OSError('network failure fixture')
            self.assertEqual(run(cfg,root,'daily',note_collector=fail),1)
            with closing(connect(dbpath)) as db: self.assertEqual([tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')],before)
            self.assertIn('<p>変更</p>',(root/'export'/'Blog_Launch_All.md').read_text())
            self.assertIn('keep',(root/'export'/'Blog_Unclassified_All.md').read_text())
            self.assertEqual(run(cfg,root,'export',note_collector=lambda *a,**kw:self.fail('network')),0)

if __name__=='__main__': unittest.main()
