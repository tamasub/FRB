# FRB Logos Lab — Qiita実API接続（試作）

前回のログ改善版に上書きする差分。Python標準ライブラリのみ。`runtime.py`、`logos_def.json`、`logos_data.json`、`operations.py` は変更しない。実行時に取得・更新executorだけ実API用へ差し替える。

## 実行

Qiitaの https://qiita.com/settings/applications で `read_qiita` と `write_qiita` の個人用アクセストークンを作る。実行時に入力（非表示）。または既存の環境変数 `QIITA_TOKEN` を使用。トークンはJSONやログに記録しない。

PowerShellでLabフォルダーから実行。

```powershell
python -X utf8 run_qiita.py
python -X utf8 run_qiita.py --apply --limit 1
python -X utf8 run_qiita.py --apply
```

1行目は実記事取得・置換予定のみ（PATCHなし）。2行目は最大1件の更新試行、3行目は残り全件の更新試行。各 --apply 実行で改めて取得・プレビューし、認証ユーザー・変更予定を確認して `UPDATE` と入力した場合だけ更新。同じ実行内のプレビューを更新に利用する。確認入力以外は中止。

## 今回の制約

- `FRB` と完全一致するタグ名だけを `FRB研究所` に変更。大小文字を区別。別表記はコンソールに表示。
- 本文、タイトル、公開状態、slide、Organization、タグのversionsを保持。重複タグになる記事、キャンペーン・アドベントカレンダー関連の記事は手動確認としてスキップ。
- 変更された記事だけ、Runtimeが1記事ずつ更新executorを呼ぶ。直前の個別GETで取得時から変更があればスキップ。PATCH後に再GETし送信項目を比較。競合確認は原子的ではないため実行中はQiitaを別途編集しないこと。
- APIエラーや検証不一致で以降のPATCHを停止する。PATCH通信エラーは更新有無が不明なため「更新結果未確認」とする。自動リトライ・ロールバックなし。
- `out/qiita/<実行日時>/preview` に更新前データ・変換後予定データ・ログ、`apply` に実行結果・ログ。`journal.jsonl` にPATCH開始と各実行結果を逐次記録。`after.json` は変換予定データであり、実際に全件更新成功したことを表すものではない。`results.json` と `trace.md` で確認する。取得データには限定共有記事の本文も含まれる場合があるので、公開・Git登録しないこと。
- 模擬実行は従来どおり `python -X utf8 run.py`。テストは `python -X utf8 -m unittest -v`。
- 実アカウント・Windowsでの動作は未確認。最初は1件の実更新で確認を推奨。
