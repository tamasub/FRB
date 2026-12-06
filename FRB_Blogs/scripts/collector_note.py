"""note public free text articles via unofficial GET endpoints (no authentication)."""
import math
import re
import time
from datetime import datetime
from urllib.parse import quote, urlencode
from public_json_http import MAX_PAGES, NoRedirect, fetch_json, paced_get
from repository import json_text

BASE = 'https://note.com'
def field(item, *names):
    for name in names:
        if item.get(name) is not None:
            return item[name]
    return None

def required_text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'Invalid note field: {name}')
    return value

def key_of(item):
    if not isinstance(item, dict):
        raise ValueError('Invalid note article object')
    key = item.get('key')
    if not isinstance(key, str) or not re.fullmatch(r'n[0-9a-zA-Z]+', key):
        raise ValueError('Invalid note article key')
    return key

def is_excluded(item):
    # Do not collect paid, limited, non-text or unpublished entries.
    price = item.get('price')
    if price is not None and (type(price) not in (int, float) or not math.isfinite(price) or price < 0):
        raise ValueError('Invalid note price')
    status = item.get('status')
    kind = item.get('type')
    return (price is not None and price > 0 or
            status is not None and status != 'published' or
            kind is not None and kind not in ('TextNote', 'text', 'text_note') or
            field(item, 'is_limited', 'isLimited') is True or
            field(item, 'is_draft', 'isDraft') is True or
            field(item, 'is_published', 'isPublished') is False or
            field(item, 'can_read', 'canRead') is False)

def normalize(item, username, key):
    if key_of(item) != key:
        raise ValueError('note detail key mismatch')
    user = item.get('user')
    if not isinstance(user, dict) or user.get('urlname') != username:
        raise ValueError('note detail creator mismatch')
    if is_excluded(item):
        return None
    if item.get('price') != 0 or type(item.get('price')) not in (int, float):
        raise ValueError('note free article status not verified')
    published = required_text(field(item, 'publish_at', 'publishAt'), 'publish_at')
    # Public API may not expose the edit timestamp. Never manufacture a changing timestamp.
    updated = field(item, 'updated_at', 'updatedAt') or published
    for stamp in (published, updated):
        if not isinstance(stamp, str):
            raise ValueError('Invalid note timestamp')
        datetime.fromisoformat(stamp.replace('Z', '+00:00'))
    body = item.get('body')
    if not isinstance(body, str) or not body.strip():
        raise ValueError('note article body missing; refusing to overwrite with excerpt')
    tag_items = field(item, 'hashtag_notes', 'hashtagNotes', 'hashtags')
    if tag_items is None:
        tag_items = []
    if not isinstance(tag_items, list):
        raise ValueError('Invalid note hashtag list')
    tags = []
    for entry in tag_items:
        tag = entry.get('hashtag', entry) if isinstance(entry, dict) else entry
        name = field(tag, 'name', 'hashtag') if isinstance(tag, dict) else tag
        if not isinstance(name, str) or not name.strip():
            raise ValueError('Invalid note hashtag')
        if name not in tags:
            tags.append(name)
    return dict(article_id=key, title=required_text(item.get('name'), 'name'),
                url=f'{BASE}/{quote(username,safe="")}/n/{key}',
                published_at=published, updated_at=updated, tags=json_text(tags),
                body=body, body_format='html', body_markdown=body,
                raw_data=json_text({k:v for k,v in item.items() if k not in ('note_draft','noteDraft')}))

def collect(config, *, full, limit=50, fetch=fetch_json, sleep=time.sleep):
    username = config['username']
    if not isinstance(username, str) or not re.fullmatch(r'[a-zA-Z0-9_]+', username):
        raise ValueError('Configure note username (creator ID only)')
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError('daily_limit must be 1..100')
    request = paced_get(config, fetch, sleep)
    def get(url):
        payload = request(url)
        if not isinstance(payload, dict) or not isinstance(payload.get('data'), dict):
            raise ValueError('Invalid note API data envelope')
        return payload['data']
    output, seen = [], set()
    for page in range(1, MAX_PAGES+1):
        listing = get(f'{BASE}/api/v2/creators/{quote(username,safe="")}/contents?'+urlencode({'kind':'note','page':page}))
        items = listing.get('contents')
        if not isinstance(items, list):
            raise ValueError('Invalid note contents list')
        last = field(listing, 'isLastPage', 'is_last_page')
        if last is not None and type(last) is not bool:
            raise ValueError('Invalid note last page flag')
        for item in items:
            key = key_of(item)
            if key in seen:
                raise ValueError('Duplicate note key during pagination; retry')
            seen.add(key)
            if is_excluded(item):
                continue
            detail = get(f'{BASE}/api/v3/notes/{key}')
            article = normalize(detail, username, key)
            if article is not None:
                output.append(article)
                if not full and len(output) >= limit:
                    return output, False
        if last is True or not items:
            # Creator listing can hide published articles. Never certify completeness.
            return output, False
    raise ValueError('note page limit reached; collection cancelled')
