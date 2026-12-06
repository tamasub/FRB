"""Shared unauthenticated, bounded, rate-limited JSON GET for public collectors."""
import json
import math
from urllib.request import Request, build_opener, HTTPRedirectHandler

MAX_BYTES = 64 * 1024 * 1024
MAX_PAGES = 1000

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def fetch_json(url, timeout):
    req = Request(url, headers={'Accept': 'application/json', 'User-Agent': 'FRB-Blogs/0.4'}, method='GET')
    with build_opener(NoRedirect()).open(req, timeout=timeout) as response:
        raw = response.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError('Public JSON response exceeds 64 MiB')
    return json.loads(raw)

def paced_get(config, fetch, sleep):
    interval = config.get('request_interval_seconds', 1.0)
    if type(interval) not in (int, float) or not math.isfinite(interval) or interval < 1:
        raise ValueError('request_interval_seconds must be >= 1')
    timeout = config.get('timeout_seconds', 30)
    first = True
    def get(url):
        nonlocal first
        if not first:
            sleep(interval)
        first = False
        return fetch(url, timeout)
    return get
