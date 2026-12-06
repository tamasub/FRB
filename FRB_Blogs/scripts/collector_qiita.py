"""Qiita public articles: API v2, no access token required."""
import json
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen
from repository import json_text

BASE = 'https://qiita.com/api/v2/users/'

def fetch_page(username, page, size, timeout):
    url = BASE + quote(username, safe='') + '/items?' + urlencode({'page':page, 'per_page':size})
    req = Request(url, headers={'Accept':'application/json','User-Agent':'FRB-Blogs/0.1'})
    with urlopen(req, timeout=timeout) as res:
        payload = json.load(res)
        total = res.headers.get('Total-Count')
        return payload, int(total) if total is not None else None

def normalize(item):
    if not isinstance(item, dict):
        raise ValueError('Qiita item is not an object')
    for key in ('id','title','url','body','created_at','updated_at'):
        if not isinstance(item.get(key), str) or (key != 'body' and not item[key]):
            raise ValueError(f'Invalid Qiita field: {key}')
    if item.get('private') is True:
        raise ValueError('Unexpected private article in public collection')
    tags = item.get('tags', [])
    if not isinstance(tags, list):
        raise ValueError('Invalid Qiita tags')
    return dict(article_id=item['id'], title=item['title'], url=item['url'],
                published_at=item['created_at'], updated_at=item['updated_at'],
                tags=json_text(tags), body=item['body'], body_format='markdown',
                body_markdown=item['body'], raw_data=json_text(item))

def collect(config, *, full, limit=50, fetch=fetch_page):
    """Return validated articles and completeness. Failed/unstable scans raise before DB writes."""
    username = config['username']
    timeout = config.get('timeout_seconds',30)
    size = 100 if full else limit
    if not isinstance(size,int) or not 1 <= size <= 100:
        raise ValueError('daily_limit must be 1..100')
    output, seen = [], set()
    expected_total = None
    for page in range(1,101):
        data, total = fetch(username,page,size,timeout)
        if not isinstance(data,list) or len(data)>size:
            raise ValueError('Invalid Qiita API list')
        if total is not None:
            if total < 0 or (expected_total is not None and total != expected_total):
                raise ValueError('Qiita total changed during pagination; retry')
            expected_total = total
        for item in data:
            article = normalize(item)
            aid = article['article_id']
            if aid in seen:
                raise ValueError('Qiita duplicate ID during pagination; retry')
            seen.add(aid)
            output.append(article)
        if not full:
            return output, False
        if len(data)<size or (expected_total is not None and len(output)==expected_total):
            if expected_total is not None and len(output)!=expected_total:
                raise ValueError('Qiita total mismatch; incomplete scan')
            # An unverified empty listing should never mark all prior records missing.
            return output, expected_total is not None and len(output)==expected_total
        if expected_total is not None and len(output)>expected_total:
            raise ValueError('Qiita total mismatch')
    raise ValueError('Qiita page limit reached; complete collection not verified')
