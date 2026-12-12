"""Local, read-only Logos Console prototype (Python standard library)."""
import argparse
from copy import deepcopy
from getpass import getpass
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import re
import webbrowser
from runtime import execute, resolve
from operations import get_articles
from console_operations import display_row
from qiita_operations import QiitaAPI

ROOT = Path(__file__).resolve().parent
EXAMPLE = 'ブログ.Qiita.全記事.タグ.一覧表示(タイトル,タグ)'
SAFE_EXECUTORS = {'get_articles', 'display_row'}


def definitions():
    base = json.loads((ROOT / 'logos_def.json').read_text(encoding='utf-8'))
    extension = json.loads((ROOT / 'console_def.json').read_text(encoding='utf-8'))
    for d in base['definitions']:
        d['next'] += extension['connections'].get(d['id'], [])
    base['definitions'] += extension['definitions']
    return base


def parse(command, defs):
    # Small grammar only: dot-separated names, final column-list arguments.
    command = command.strip().translate(str.maketrans('（）．，、', '().,,'))
    if len(command) > 2000:
        raise ValueError('コマンドが長すぎます')
    match = re.fullmatch(r'([^()]+)\(([^()]*)\)', command)
    if not match:
        raise ValueError('末尾に 一覧表示(タイトル,タグ) のように列を指定してください')
    names = [s.strip() for s in match[1].split('.')]
    by_id = {d['id']: d for d in defs['definitions']}
    allowed = defs['roots']
    steps = []
    for name in names:
        candidates = [by_id[i] for i in allowed if by_id[i]['name'] == name]
        if len(candidates) != 1:
            raise ValueError(f'接続できない命令: {name}')
        d = candidates[0]
        if d['kind'] == 'operation' and d['executor'] not in SAFE_EXECUTORS:
            raise ValueError('Console v0.1 は読み取り専用です')
        steps.append({'ref': d['id']})
        allowed = d['next']
    if d.get('executor') != 'display_row':
        raise ValueError('最後の命令は一覧表示にしてください')
    names = [s.strip() for s in match[2].split(',')]
    if len(names) != len(set(names)):
        raise ValueError('列の重複指定はできません')
    columns = {c['name']: c for c in d['columns']}
    if any(n not in columns for n in names):
        raise ValueError('指定できる列: ' + ', '.join(columns))
    steps[-1]['params'] = {'columns': [deepcopy(columns[n]) for n in names]}
    return {'steps': steps}


def run_command(command, source=get_articles):
    defs = definitions()
    flow = parse(command, defs)
    chain = resolve(defs, flow)
    columns = flow['steps'][-1]['params']['columns']
    result = execute(defs, flow, {'get_articles': source, 'display_row': display_row})
    # Do not send the source, body, or private API fields to the browser.
    return {'columns': [c['name'] for c in columns], 'rows': result['results'],
            'view': '.'.join(d['name'] for d, _ in chain) + '(' + ','.join(c['name'] for c in columns) + ')',
            'trace': [{'step': e['step'], 'executor': e.get('executor'),
                       'calls': sum(c['action'] != 'skip' for c in e.get('calls', [])),
                       'targets': e.get('targets'), 'path': e.get('path')}
                      for e in result['trace']]}


def make_handler(source, mode):
    class Handler(BaseHTTPRequestHandler):
        def reply(self, status, data, content_type='application/json; charset=utf-8'):
            if not isinstance(data, bytes):
                data = json.dumps(data, ensure_ascii=False).encode('utf-8')
            self.send_response(status)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(data)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(data)

        def local(self):
            host = f'127.0.0.1:{self.server.server_port}'
            return self.headers.get('Host') == host and self.headers.get('Origin', 'http://' + host) == 'http://' + host

        def do_GET(self):
            if not self.local():
                return self.reply(403, {'error': 'local only'})
            static = {'/': ('index.html', 'text/html'), '/console.js': ('console.js', 'text/javascript'), '/console.css': ('console.css', 'text/css')}
            if self.path == '/api/config':
                return self.reply(200, {'mode': mode, 'example': EXAMPLE})
            if self.path not in static:
                return self.reply(404, {'error': 'not found'})
            name, kind = static[self.path]
            self.reply(200, (ROOT / 'console_ui' / name).read_bytes(), kind + '; charset=utf-8')

        def do_POST(self):
            if not self.local() or self.headers.get('Content-Type', '').split(';')[0] != 'application/json':
                return self.reply(403, {'error': 'local JSON only'})
            if self.path != '/api/run':
                return self.reply(404, {'error': 'not found'})
            try:
                size = int(self.headers.get('Content-Length', '0'))
                if not 0 < size <= 16000:
                    raise ValueError('入力サイズが不正')
                command = json.loads(self.rfile.read(size))['command']
                if not isinstance(command, str):
                    raise ValueError('コマンドは文字列で指定してください')
                self.reply(200, run_command(command, source))
            except (ValueError, KeyError, TypeError) as exc:
                self.reply(400, {'error': str(exc)})
            except RuntimeError as exc:
                self.reply(502, {'error': str(exc)})
            except Exception:
                self.reply(500, {'error': '実行エラー。コンソールを確認してください'})

    return Handler


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--qiita', action='store_true', help='Qiita実データを読み取り')
    parser.add_argument('--port', type=int, default=8765)
    parser.add_argument('--no-browser', action='store_true')
    args = parser.parse_args()
    source, mode = get_articles, 'サンプルデータ'
    if args.qiita:
        token = (os.environ.get('QIITA_TOKEN') or getpass('Qiita access token: ')).strip()
        if not token:
            parser.error('アクセストークンが空です')
        api = QiitaAPI(token)
        def source(value, params):
            user, _ = api.request('GET', 'authenticated_user')
            articles = api.articles()
            if any(a['user']['id'] != user['id'] for a in articles):
                raise ValueError('記事所有者が認証ユーザーと一致しません')
            return articles
        mode = 'Qiita実データ・読み取り専用'
    with HTTPServer(('127.0.0.1', args.port), make_handler(source, mode)) as server:
        url = f'http://127.0.0.1:{server.server_port}/'
        print(f'FRB Logos Console | {mode}\n{url}\nCtrl+C で終了', flush=True)
        if not args.no_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
