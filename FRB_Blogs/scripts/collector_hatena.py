"""Hatena Blog AtomPub collector (GET only, public articles, one configured blog)."""
import base64
from urllib.parse import quote, urlsplit, urljoin
from urllib.request import Request, build_opener, HTTPRedirectHandler
from xml.etree import ElementTree as ET
from repository import json_text
from credentials import read_api_key

ATOM = '{http://www.w3.org/2005/Atom}'
APP = '{http://www.w3.org/2007/app}'
HATENA = '{http://www.hatena.ne.jp/info/xmlns#}'
HOST = 'blog.hatena.ne.jp'
MAX_PAGES = 1000

class NoRedirect(HTTPRedirectHandler):
    # Never forward Basic credentials to a redirect target.
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def fetch_page(url, username, key, timeout):
    token = base64.b64encode(f'{username}:{key}'.encode('utf-8')).decode('ascii')
    request = Request(url, method='GET', headers={
        'Accept':'application/atom+xml', 'Authorization':'Basic '+token,
        'User-Agent':'FRB-Blogs/0.2'})
    with build_opener(NoRedirect()).open(request, timeout=timeout) as response:
        # A response too large to inspect safely is a failed collection, not a deletion.
        data = response.read(64*1024*1024+1)
        if len(data)>64*1024*1024:
            raise ValueError('Hatena response exceeds 64 MiB')
        return data

def text(entry, tag, required=True):
    node = entry.find(tag)
    value = node.text if node is not None else None
    if required and (value is None or not value.strip()):
        raise ValueError(f'Missing Hatena element: {tag}')
    return value

def link(entry, rel):
    matches = [n.get('href') for n in entry.findall(ATOM+'link') if n.get('rel')==rel]
    if len(matches)>1 or (matches and not matches[0]):
        raise ValueError(f'Invalid Hatena link: {rel}')
    return matches[0] if matches else None

def normalize(entry, blog_id):
    # Fail closed on unknown publication state. Draft content is never exported.
    draft = text(entry, APP+'control/'+APP+'draft')
    if draft == 'yes':
        return None
    if draft != 'no':
        raise ValueError('Unknown Hatena draft status')
    content = entry.find(ATOM+'content')
    if content is None or len(content) or content.get('src'):
        raise ValueError('Missing or unsupported Hatena article content')
    body = content.text or ''
    mime = content.get('type')
    formats = {'text/x-markdown':'markdown','text/html':'html','text/x-hatena-syntax':'hatena'}
    if mime not in formats:
        raise ValueError('Unsupported Hatena content type')
    fmt = formats[mime]
    formatted = text(entry,HATENA+'formatted-content',False)
    if fmt == 'markdown':
        markdown = body
    elif fmt == 'html':
        markdown = body
    else:
        if formatted is None and body:
            raise ValueError('Hatena syntax article missing formatted HTML')
        markdown = formatted or ''
    url = link(entry,'alternate')
    if not url or urlsplit(url).scheme not in ('http','https') or not urlsplit(url).hostname:
        raise ValueError('Missing Hatena public article URL')
    tags = [n.get('term') for n in entry.findall(ATOM+'category') if n.get('term')]
    return dict(article_id=text(entry,ATOM+'id'), title=text(entry,ATOM+'title'), url=url,
                published_at=text(entry,ATOM+'published'),
                updated_at=text(entry,APP+'edited',False) or text(entry,ATOM+'updated'),
                tags=json_text(tags), body=body, body_format=fmt, body_markdown=markdown,
                raw_data=json_text({'blog_id':blog_id,'content_type':mime,'entry_xml':ET.tostring(entry,encoding='unicode')}))

def collect(config, *, full, limit=50, fetch=fetch_page):
    username, blog_id = config['username'],config['blog_id']
    if not isinstance(username,str) or not username or not isinstance(blog_id,str) or not blog_id:
        raise ValueError('Configure Hatena username and blog_id')
    key = read_api_key('hatena')
    if type(limit) is not int or not 1<=limit<=100:
        raise ValueError('daily_limit must be 1..100')
    base = f'https://{HOST}/{quote(username,safe="")}/{quote(blog_id,safe="")}/atom/entry'
    path = urlsplit(base).path
    url = base
    seen_pages, seen_entries, output = set(),set(),[]
    for _ in range(MAX_PAGES):
        parsed = urlsplit(url)
        if parsed.scheme!='https' or parsed.netloc!=HOST or parsed.path!=path or parsed.fragment:
            raise ValueError('Unexpected Hatena pagination URL; refusing credentials')
        if url in seen_pages:
            raise ValueError('Hatena pagination loop')
        seen_pages.add(url)
        payload = fetch(url,username,key,config.get('timeout_seconds',30))
        if b'<!DOCTYPE' in payload.upper() or b'<!ENTITY' in payload.upper():
            raise ValueError('Unexpected XML declaration in Hatena response')
        feed = ET.fromstring(payload)
        if feed.tag != ATOM+'feed' or not text(feed,ATOM+'id').startswith('hatenablog://blog/'):
            raise ValueError('Invalid Hatena Atom feed')
        feed_id = text(feed,ATOM+'id')
        if len(seen_pages)==1:
            expected_feed = feed_id
        elif feed_id!=expected_feed:
            raise ValueError('Hatena blog changed during pagination')
        entries = feed.findall(ATOM+'entry')
        for entry in entries:
            aid = text(entry,ATOM+'id')
            if aid in seen_entries:
                raise ValueError('Duplicate Hatena article during pagination; retry')
            seen_entries.add(aid)
            article = normalize(entry,blog_id)
            if article is not None:
                output.append(article)
                if not full and len(output)>=limit:
                    return output,False
        next_url = link(feed,'next')
        if not next_url:
            # No independent total count; do not mark all prior articles missing on an empty listing.
            return output, bool(full and output)
        if not entries:
            raise ValueError('Empty Hatena page with next link')
        url = urljoin(url,next_url)
    raise ValueError('Hatena page limit reached; incomplete collection')
