"""Live Qiita tag replacement with a preview and explicit confirmation."""
import argparse
from collections import Counter
from datetime import datetime
from getpass import getpass
import json
import os
from pathlib import Path
from run import read, report
from runtime import execute
from qiita_operations import QiitaAPI, QiitaOperations

ROOT = Path(__file__).resolve().parent


def save(out, result):
    out.mkdir(parents=True, exist_ok=True)
    for key in ('before', 'after', 'results', 'trace'):
        (out / (key + '.json')).write_text(json.dumps(result[key], ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (out / 'trace.md').write_text(report(result, mode='Qiita実データ'), encoding='utf-8')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply', action='store_true', help='確認後に実更新')
    parser.add_argument('--limit', type=int, help='実更新の最大試行件数')
    args = parser.parse_args()
    if args.limit is not None and (not args.apply or args.limit < 1):
        parser.error('--limit は --apply と一緒に1以上を指定')
    token = os.environ.get('QIITA_TOKEN') or getpass('Qiita access token: ')
    if not token.strip():
        parser.error('アクセストークンが空です')
    api = QiitaAPI(token.strip())
    user, _ = api.request('GET', 'authenticated_user')
    articles = api.articles()
    if any(a['user']['id'] != user['id'] for a in articles):
        raise ValueError('記事所有者が認証ユーザーと一致しません')
    out = ROOT / 'out' / 'qiita' / datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    out.mkdir(parents=True, exist_ok=False)

    def journal(result):
        with (out / 'journal.jsonl').open('a', encoding='utf-8') as file:
            file.write(json.dumps(result, ensure_ascii=False) + '\n')
            file.flush()
            os.fsync(file.fileno())

    ops = QiitaOperations(api, articles, user['id'], journal)
    defs, flow = read('logos_def.json'), read('logos_data.json')
    preview = execute(defs, flow, ops.executors())
    save(out / 'preview', preview)  # backup before any PATCH
    print(f"Qiitaユーザー: {user['id']} / 取得記事: {len(articles)}件")
    for result in preview['results']:
        before = ', '.join(t['name'] for t in result['before_tags'])
        after = ', '.join(t['name'] for t in result['tags'])
        print(f"[{result['status']}] {result['id']} {result['title']}\n  {before} → {after}")
        if result.get('reason'):
            print('  ' + result['reason'])
    planned = sum(r['status'] == 'PLANNED' for r in preview['results'])
    print(f'更新予定: {planned}件 / 手動確認: {len(preview["results"]) - planned}件')
    variants = Counter(t['name'] for a in articles for t in a['tags']
                       if t['name'].casefold() == 'frb' and t['name'] != 'FRB')
    if variants:
        print('大文字小文字の異なるタグ（今回は変更しない）: ' + str(dict(variants)))
    print('ログ・バックアップ: ' + str(out))
    if not args.apply or not planned:
        print('Qiitaへの書き込み: 0件')
        return 0
    print(f'最大 {min(planned, args.limit or planned)} 件を更新試行します。')
    if input('実行するには UPDATE と入力: ').strip() != 'UPDATE':
        print('中止。Qiitaへの書き込み: 0件')
        return 0
    ops.apply, ops.limit = True, args.limit
    result = execute(defs, flow, ops.executors())
    save(out / 'apply', result)
    print('実行結果: ' + str(dict(Counter(r['status'] for r in result['results']))))
    print('ログ: ' + str(out / 'apply' / 'trace.md'))
    return int(any(r['status'] in ('ERROR', 'UNVERIFIED') for r in result['results']))


if __name__ == '__main__':
    raise SystemExit(main())
