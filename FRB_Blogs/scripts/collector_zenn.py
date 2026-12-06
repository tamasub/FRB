"""Zenn public articles via unofficial GET endpoints (no authentication)."""
import re
import time
from datetime import datetime
from urllib.parse import quote, urlencode
from public_json_http import MAX_PAGES, fetch_json, paced_get
from repository import json_text

BASE = 'https://zenn.dev'

def identity(item, username):
    if not isinstance(item, dict):
        raise ValueError('Invalid Zenn article object')
    aid, slug = item.get('id'), item.get('slug')
    if type(aid) is not int or aid <= 0:
        raise ValueError('Invalid Zenn article ID')
    if not isinstance(slug, str) or not re.fullmatch(r'[a-zA-Z0-9_-]+', slug):
        raise ValueError('Invalid Zenn slug')
    user = item.get('user')
    if not isinstance(user, dict) or user.get('username') != username:
        raise ValueError('Zenn article creator mismatch')
    return aid, slug

def excluded(item):
    return (item.get('is_suspending_private') is True or
            item.get('suspended_by_publication') is True or
            item.get('is_preview') is True or
            item.get('post_type') not in (None, 'Article') or
            item.get('status') not in (None, 'published'))

def required_text(item, field):
    value = item.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'Invalid Zenn field: {field}')
    return value

def normalize(item, username, expected):
    if identity(item, username) != expected:
        raise ValueError('Zenn article detail ID/slug mismatch')
    if excluded(item):
        return None
    if item.get('status') != 'published':
        raise ValueError('Zenn public status not verified')
    aid, slug = expected
    path = f'/{username}/articles/{slug}'
    if item.get('path') != path:
        raise ValueError('Zenn article path mismatch')
    published = required_text(item, 'published_at')
    updated = item.get('body_updated_at') or published
    for stamp in (published, updated):
        if not isinstance(stamp, str) or datetime.fromisoformat(stamp.replace('Z', '+00:00')).tzinfo is None:
            raise ValueError('Invalid Zenn timestamp')
    body = required_text(item, 'body_html')
    topics = item.get('topics')
    if not isinstance(topics, list):
        raise ValueError('Invalid Zenn topics list')
    tags = []
    for topic in topics:
        if not isinstance(topic, dict):
            raise ValueError('Invalid Zenn topic')
        name = topic.get('display_name') or topic.get('name')
        if not isinstance(name, str) or not name.strip():
            raise ValueError('Invalid Zenn topic name')
        if name not in tags:
            tags.append(name)
    return dict(article_id=str(aid), title=required_text(item,'title'), url=BASE+path,
                published_at=published, updated_at=updated, tags=json_text(tags),
                body=body, body_format='html', body_markdown=body, raw_data=json_text(item))

def collect(config, *, full, limit=50, fetch=fetch_json, sleep=time.sleep):
    username = config['username']
    if not isinstance(username, str) or not re.fullmatch(r'[a-zA-Z0-9_-]+', username):
        raise ValueError('Configure Zenn username only')
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError('daily_limit must be 1..100')
    get = paced_get(config, fetch, sleep)
    page = 1
    seen_ids, seen_slugs, seen_pages = set(), set(), set()
    output = []
    for _ in range(MAX_PAGES):
        seen_pages.add(page)
        listing = get(BASE+'/api/articles?'+urlencode({'username':username,'order':'latest','page':page}))
        if not isinstance(listing, dict) or not isinstance(listing.get('articles'), list) or 'next_page' not in listing:
            raise ValueError('Invalid Zenn listing envelope')
        items, next_page = listing['articles'], listing['next_page']
        if next_page is not None and (type(next_page) is not int or next_page != page+1 or next_page in seen_pages or not items):
            raise ValueError('Invalid Zenn next_page; collection cancelled')
        for item in items:
            aid, slug = identity(item, username)
            if aid in seen_ids or slug in seen_slugs:
                raise ValueError('Duplicate Zenn ID/slug during pagination; retry')
            seen_ids.add(aid); seen_slugs.add(slug)
            if excluded(item):
                continue
            payload = get(BASE+'/api/articles/'+quote(slug,safe=''))
            if not isinstance(payload, dict) or not isinstance(payload.get('article'), dict):
                raise ValueError('Invalid Zenn detail envelope')
            article = normalize(payload['article'], username, (aid, slug))
            if article is not None:
                output.append(article)
                if not full and len(output) >= limit:
                    return output, False
        if next_page is None:
            # Unofficial listing with total_count=null; never certify completeness.
            return output, False
        page = next_page
    raise ValueError('Zenn page limit reached; collection cancelled')
