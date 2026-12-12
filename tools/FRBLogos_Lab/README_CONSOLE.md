# FRB Logos Console v0.1

既存 FRBLogos_Lab（Qiita実API対応版）に追加する差分。Python標準ライブラリのみ。
既存の Runtime / LogosDef / Logos Data / Qiita更新処理は変更しない。

## 起動（PowerShell）

```powershell
cd F:\FRB\tools\FRBLogos_Lab
python -X utf8 run_console.py
```

ブラウザが開く。最初の業務記述が入力済み。Enterまたは実行で一覧表示。次のコマンドを入力すると、以前の結果の下に追加される。↑↓でコマンド履歴。終了はPowerShellでCtrl+C。
ブラウザが開かない場合は表示された `http://127.0.0.1:8765/` を開く。ポート競合時は `--port 8766` を指定できる。

## 実データ

```powershell
python -X utf8 run_console.py --qiita
```

QiitaアクセストークンをPowerShellで入力する（環境変数 QIITA_TOKEN があればそちらを利用）。read_qiita 権限のみで可。トークンをブラウザ・ファイルへ送らない。全記事を毎回取得する。Consoleは読み取り専用で、記事更新・値置換は実行できない。
ローカルPCの127.0.0.1だけで待ち受ける。実行中はブラウザに限定共有記事のタイトル等も表示され得るため画面共有に注意。履歴はページ内のみで再読込すると消える。

## コマンド例

```text
ブログ.Qiita.全記事.タグ.一覧表示(タイトル,タグ)
ブログ.Qiita.全記事.一覧表示(記事ID,タイトル,タグ)
ブログ.Qiita.全記事.一覧表示(タイトル)
ブログ.Qiita.全記事.一覧表示(タグ,タイトル)
```

## 構造と仮仕様

- console_def.json: 既存定義への接続追加・一覧表示・列の意味とデータパス。
- run_console.py: 簡易テキスト解析 → workflow JSON → 既存 Runtime → 表用結果JSON → ローカルHTTP。
- console_operations.py: 1記事を1行に変換する display_row。記事の繰り返しは既存Runtimeのforeach。
- console_ui/: 表示・コマンド入力・履歴。HTML/CSS/JS。
- test_console.py: 単体テスト。

`.タグ` は既存selectorとして受理するが、一覧表示の粒度は記事単位（`[*]`）であり、列指定は括弧内の名前を使う。selectorで表示対象を絞り込むわけではない。`タグ` 列は1記事分のタグ名を同じセルに並べる。No.はUIで自動採番。
テキスト文法はドット区切り＋末尾の列指定のみ。IntelliSense、任意コマンド、更新系処理、履歴の永続化は未実装。

## テスト

```powershell
python -X utf8 -m unittest -v
```

実APIは利用者環境で確認。サンプルと差し替えsourceで検証済み。
