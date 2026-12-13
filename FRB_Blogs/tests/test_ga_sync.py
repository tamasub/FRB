import copy
from contextlib import closing
from datetime import date
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
from types import SimpleNamespace as NS
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from ga_collector import validate_config, resolve_dates, collect_property
from ga_sync import run, append_snapshot, report_columns, DETAIL, META, LATEST
from repository import connect, apply_articles
from collector_qiita import normalize
from make_chat_zip import make_zip
from article_sync import exclusive_lock

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT/'config'/'ga_sync.json').read_text())
ARTICLES = json.loads((ROOT/'config'/'article_sync.json').read_text())


def response(request, rows, total, *, warning=False):
    return NS(dimension_headers=[NS(name=d['name']) for d in request['dimensions']],
              metric_headers=[NS(name=m['name'], type_='TYPE_INTEGER') for m in request['metrics']],
              rows=[NS(dimension_values=[NS(value=x) for x in key], metric_values=[NS(value=str(x)) for x in values]) for key, values in rows],
              row_count=total, metadata=NS(time_zone='Asia/Tokyo', currency_code='JPY', data_loss_from_other_row=warning,
              subject_to_thresholding=False, sampling_metadatas=[], empty_reason=''))


class Client:
    def __init__(self, rows, fail=None, warning=False):
        self.rows, self.fail, self.warning, self.calls = rows, fail, warning, []
    def run_report(self, *, request, timeout, retry):
        self.calls.append(request)
        pid = request['property'].split('/')[-1]
        if pid == self.fail: raise OSError('simulated failure')
        items = self.rows[pid]
        offset, limit = request['offset'], request['limit']
        return response(request, items[offset:offset+limit], len(items), warning=self.warning)


class TestGA(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)/'FRB_Blogs'; self.root.mkdir()
        self.path = self.root/ARTICLES['paths']['database']
        self.cfg = copy.deepcopy(BASE); self.cfg['page_size'] = 1
        self.ids = [p['property_id'] for p in self.cfg['properties']]
        self.data = {self.ids[0]: [(('qiita.com','/a','日本語タイトル','Japan','Hyogo','Akashi','google','organic'), (4, 2.5)), (('qiita.com','/b','記事B','Japan','Tokyo','Chuo City','t.co','referral'), (3, 10))], self.ids[1]: [(('zenn.dev','/c','記事C','Japan','Osaka','Osaka','google','organic'), (2, 5))]}
        with closing(connect(self.path)) as db:
            apply_articles(db,'qiita',[normalize(dict(id='a',title='保存対象',url='https://qiita.com/tamasub/items/a',created_at='2026-12-01T10:00:00+09:00',updated_at='2026-12-01T10:00:00+09:00',body='本文',tags=[],private=False))])
            with db: db.execute("UPDATE articles SET category='研究',memo='手動設定'")
        self.original = self.query('SELECT * FROM articles')
    def query(self, sql):
        with closing(sqlite3.connect(self.path)) as db: return db.execute(sql).fetchall()
    def sync(self, client=None, config=None):
        return run(config or self.cfg, ARTICLES, self.root, client or Client(self.data), start='2026-11-06', end='2026-12-05')
    def snapshot(self):
        return self.query(f'SELECT * FROM {DETAIL} ORDER BY snapshot_id,property_id,pagePath'), self.query(f'SELECT * FROM {META} ORDER BY id')
    def test_all_properties_pages_and_types(self):
        client = Client(self.data, warning=True)
        self.assertEqual(self.sync(client), 3)
        self.assertEqual([r['offset'] for r in client.calls], [0,1,0])
        self.assertEqual(len(client.calls[0]['order_bys']), 8)
        self.assertEqual(self.query(f'SELECT sum(screenPageViews),sum(userEngagementDuration) FROM {DETAIL}'), [(9,17.5)])
        self.assertEqual(self.query(f'SELECT typeof(screenPageViews),typeof(userEngagementDuration) FROM {DETAIL} LIMIT 1'), [('integer','real')])
        self.assertEqual(self.query('SELECT * FROM articles'),self.original)
        meta = self.query(f'SELECT start_date,end_date,row_count,reports_json FROM {META}')[0]
        self.assertEqual(meta[:3], ('2026-11-06','2026-12-05',3))
        self.assertTrue(json.loads(meta[3])[0]['pages'][0]['data_loss_from_other_row'])
    def test_append_same_range_and_empty_valid(self):
        self.sync(); first=self.snapshot()
        key,_=self.data[self.ids[0]][0]
        self.data[self.ids[0]][0]=(key,(20,4.5))
        self.assertEqual(self.sync(),3)
        self.assertEqual(self.query(f'SELECT id,row_count FROM {META} ORDER BY id'),[(1,3),(2,3)])
        self.assertEqual(self.query(f'SELECT * FROM {DETAIL} WHERE snapshot_id=1 ORDER BY property_id,pagePath'),first[0])
        self.assertEqual(self.query(f'SELECT * FROM {META} WHERE id=1'),first[1])
        self.assertEqual(self.query(f'SELECT sum(screenPageViews) FROM {LATEST}'),[(25,)])
        self.assertEqual(self.query(f'SELECT count(*) FROM {DETAIL}'),[(6,)])
        self.data[self.ids[0]]=[]; self.data[self.ids[1]]=[]
        self.assertEqual(self.sync(),0)
        self.assertEqual(self.query(f'SELECT count(*) FROM {DETAIL}'),[(6,)])
        self.assertEqual(self.query(f'SELECT id,row_count FROM {META} ORDER BY id'),[(1,3),(2,3),(3,0)])
        self.assertEqual(self.query(f'SELECT count(*) FROM {LATEST}'),[(0,)])
        self.assertEqual(self.query('SELECT * FROM articles'),self.original)

    def seed_legacy(self, empty=False):
        cols=report_columns(self.cfg)
        fields=', '.join(f'"{n}" {t} NOT NULL' for n,t in cols.items())
        key=', '.join(['property_id', *self.cfg['dimensions']])
        rows=[] if empty else [('qiita',self.ids[0],*self.data[self.ids[0]][0][0],4,2.5)]
        meta=(1,'2026-10-01','2026-10-30','2026-10-31T12:00:00+00:00',len(rows),json.dumps(self.cfg), '[{"old":true}]')
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(f'CREATE TABLE {DETAIL} ({fields}, PRIMARY KEY ({key}))')
            db.executemany(f'INSERT INTO {DETAIL} VALUES ({",".join("?" for _ in cols)})',rows)
            db.execute(f'CREATE TABLE {META} (id INTEGER PRIMARY KEY CHECK(id=1), start_date TEXT NOT NULL, end_date TEXT NOT NULL, fetched_at TEXT NOT NULL, row_count INTEGER NOT NULL, definition_json TEXT NOT NULL, reports_json TEXT NOT NULL)')
            db.execute(f'INSERT INTO {META} VALUES (?,?,?,?,?,?,?)',meta)
            db.execute(f'CREATE VIEW existing_ga_view AS SELECT service,pagePath FROM {DETAIL}')
        return rows,meta

    def test_migrate_legacy_preserves_exact_values_and_timestamp(self):
        rows,meta=self.seed_legacy()
        self.sync()
        self.assertEqual(self.query(f'SELECT * FROM {META} WHERE id=1'),[meta])
        self.assertEqual(self.query(f'SELECT * FROM {DETAIL} WHERE snapshot_id=1'),[(1,meta[3],*r) for r in rows])
        self.assertEqual(self.query(f'SELECT count(*) FROM {LATEST}'),[(3,)])
        self.assertEqual(self.query('SELECT count(*) FROM existing_ga_view'),[(4,)])
        self.assertEqual(self.query('SELECT * FROM articles'),self.original)
        self.sync()
        self.assertEqual(self.query(f'SELECT id,row_count FROM {META} ORDER BY id'),[(1,1),(2,3),(3,3)])

    def test_migrate_empty_legacy(self):
        _,meta=self.seed_legacy(empty=True)
        self.sync()
        self.assertEqual(self.query(f'SELECT * FROM {META} WHERE id=1'),[meta])
        self.assertEqual(self.query(f'SELECT count(*) FROM {DETAIL} WHERE snapshot_id=1'),[(0,)])

    def test_migration_and_append_rollback_together(self):
        rows,meta=self.seed_legacy()
        before=self.path.read_bytes()
        cfg=copy.deepcopy(self.cfg); cfg['metrics'][0]['type']='real'
        with self.assertRaises(ValueError): self.sync(config=cfg)
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(self.query(f'SELECT * FROM {DETAIL}'),rows)
        self.assertEqual(self.query(f'SELECT * FROM {META}'),[meta])

    def test_legacy_custom_index_is_not_silently_dropped(self):
        self.seed_legacy()
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(f'CREATE INDEX custom_ga ON {DETAIL}(service)')
        before=self.path.read_bytes()
        with self.assertRaises(ValueError): self.sync()
        self.assertEqual(self.path.read_bytes(),before)

    def test_second_property_failure_preserves_db_bytes(self):
        self.sync(); before=self.path.read_bytes()
        with self.assertRaises(OSError): self.sync(Client(self.data,fail=self.ids[1]))
        self.assertEqual(self.path.read_bytes(),before)
    def test_sql_failure_rolls_back_ddl_rows_meta(self):
        self.sync(); before=self.snapshot()
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(f"CREATE TRIGGER fail_insert BEFORE INSERT ON {DETAIL} WHEN NEW.pagePath='/b' BEGIN SELECT RAISE(ABORT,'test failure'); END")
        with self.assertRaises(sqlite3.IntegrityError): self.sync()
        self.assertEqual(self.snapshot(),before)
        self.assertEqual(self.query('SELECT * FROM articles'),self.original)

    def test_duplicate_dimensions_and_incomplete_page(self):
        self.sync(); before=self.snapshot()
        self.data[self.ids[0]] *= 2
        with self.assertRaises(ValueError): self.sync()
        self.assertEqual(self.snapshot(),before)
        class Bad:
            def run_report(self,*,request,**kwargs): return response(request,[],1)
        with self.assertRaises(ValueError): self.sync(Bad())
        self.assertEqual(self.snapshot(),before)
    def test_row_count_change_and_header_mismatch(self):
        self.sync(); before=self.snapshot(); data=self.data
        class BadCount(Client):
            def run_report(self,**kw):
                r=super().run_report(**kw)
                if kw['request']['offset']: r.row_count+=1
                return r
        class BadHeader(Client):
            def run_report(self,**kw):
                r=super().run_report(**kw); r.dimension_headers[0].name='wrong'; return r
        for bad in (BadCount(data),BadHeader(data)):
            with self.assertRaises(ValueError): self.sync(bad)
            self.assertEqual(self.snapshot(),before)
    def test_definition_changes_columns_additively(self):
        self.sync(); before=self.snapshot(); cfg=copy.deepcopy(self.cfg); cfg['dimensions']=['country','deviceCategory']; cfg['metrics']=[{'name':'screenPageViews','type':'integer'}]
        client=Client({p:[(('Japan','mobile'),(9,))] for p in self.ids})
        self.sync(client,cfg)
        self.assertEqual([x[1] for x in self.query(f'PRAGMA table_info({DETAIL})')],['snapshot_id','fetched_at',*report_columns(self.cfg),'deviceCategory'])
        self.assertEqual(self.query(f'SELECT * FROM {DETAIL} WHERE snapshot_id=1 ORDER BY property_id,pagePath'),[(*r,None) for r in before[0]])
        self.assertEqual(self.query(f'SELECT pagePath,deviceCategory,screenPageViews FROM {LATEST}'),[(None,'mobile',9),(None,'mobile',9)])
        self.assertEqual(self.query('SELECT * FROM articles'),self.original)

    def test_invalid_definition_and_dates(self):
        cfg=copy.deepcopy(self.cfg); cfg['dimensions'].append('Service')
        with self.assertRaises(ValueError): validate_config(cfg)
        self.assertEqual(resolve_dates(self.cfg,today=date(2026,12,6)),('2026-11-06','2026-12-05'))
        for a,b in [('2026-12-05','2026-11-06'),('2026-11-06',None),('2026-2-1','2026-02-02')]:
            with self.assertRaises(ValueError): resolve_dates(self.cfg,a,b,today=date(2026,12,6))
    def test_missing_db_and_shared_lock(self):
        with exclusive_lock(self.root/'database'/'article_sync.lock'):
            with self.assertRaises(OSError): self.sync()
        self.path.unlink()
        with self.assertRaises(sqlite3.OperationalError): self.sync()
        self.assertFalse(self.path.exists())
    def test_invalid_metric_preserves_snapshot(self):
        self.sync(); before=self.snapshot(); key,_=self.data[self.ids[0]][0]
        self.data[self.ids[0]][0]=(key,('not-a-number',2))
        with self.assertRaises(ValueError): self.sync()
        self.assertEqual(self.snapshot(),before)
    def test_share_zip_public_config_only(self):
        folder=self.root/'config'; folder.mkdir()
        for f in ['article_sync.json','ga_sync.json','client_secret.json']: (folder/f).write_text('{}')
        (folder/'nested').mkdir(); (folder/'nested'/'ga_sync.json').write_text('{}')
        with zipfile.ZipFile(make_zip(self.root)) as z:
            self.assertEqual(set(z.namelist()),{'FRB_Blogs/config/article_sync.json','FRB_Blogs/config/ga_sync.json'})

if __name__=='__main__': unittest.main()
