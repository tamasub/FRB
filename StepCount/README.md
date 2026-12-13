# FRB 体重測定 v0.1.1

## 設置・起動（Windows）

1. ZIP を `F:\FRB` に展開する（`StepCount` フォルダーが作成される）。
2. `F:\FRB\StepCount\step_count_config.json` のリポジトリパスを確認する。初期値は添付の `FRB_Launch/config/git_commit_options.json` にある3リポジトリを使用。
3. Python 3、Git、cloc が必要。cloc 未導入の場合は PowerShell で `winget install --id AlDanial.Cloc --exact`。PATH 更新後の新しいターミナルで `cloc --version` が通ることを確認。手動導入は https://github.com/AlDanial/cloc/releases を参照し、必要なら `cloc_command` に実行ファイルのフルパスを設定する（JSON のバックスラッシュは `\\`）。
4. `measure_step_count.bat` をダブルクリック。正常完了時に `step_count.db` が作成され、計測履歴が追加される。Launch にはこのバッチを通常の Run/Open として登録できる（動作は Windows で未確認）。

UIなしで起動する場合（将来 ActionDef から起動する場合にも利用可能）:

```powershell
py -3 F:\FRB\StepCount\record_step_count.py
```

DBだけ先に作成する場合:

```powershell
py -3 F:\FRB\StepCount\record_step_count.py --init-only
```

`--config <JSONファイル>` で別設定を利用できる。DB の相対パスは設定ファイル基準。既存 DB を消去しないよう ZIP に DB 実体は収録しない。

## 超わがまま検索・集計で確認する

`step_count.db` の `step_counts` テーブルを開く。1回の測定につき、各ファイル1レコード。

- 検索: `measurement_id` を1件に絞り、`category = implementation` を指定。
- 集計: `SUM(code_lines)`（主指標）。`repository` / `extension` / `language` でグループ化すると内訳が見える。
- テストコード: `category = test` の `SUM(code_lines)`。
- 定義資産（暫定分類）: `category = definition` の件数、`SUM(definition_lines)`。普通のJSONは `category = data` と `data_lines` に分ける。件数はファイル数であり、Def件数ではない。
- `measurement_runs` に計測日時、対象条件・ツール版・実装コード行数などを記録。`scope_id` が異なる記録は条件が変わっているため、単純比較しない。同日の再測定も別IDとして保存する。

`step_counts` のフィールド: id, measurement_id, measured_at, measured_date, scope_id, repository, file_path, extension, category, language, total_lines, blank_lines, comment_lines, code_lines, definition_lines, data_lines。

## 計測条件（設定JSONで変更）

- `extensions`: ソースの拡張子。大小文字・先頭ドットを正規化。
- `definition_extensions`: 定義・データ候補の拡張子。ソースとは重複不可。
- `repositories`: リポジトリ名とルートパス。
- `exclude_dirs` / `exclude_globs`: 依存物、アーカイブ、バックアップ等。StepCount自身も除外。初期値は既存 count_launch_steps.py の除外方針を参考にした暫定値。全外部/生成コードを識別できるわけではない。
- `test_dirs`: テスト分類用ディレクトリ名。ファイル名 test_* / *.test.* / *.spec.* もテストと扱う。
- `cloc_command`: cloc 実行コマンドの引数配列。実際の言語判定・コメント除外はclocに委譲。未計測ファイルが残った場合は全計測を失敗にし、DBに追加しない。空ファイルは0行として登録。

対象は Git 管理ファイルと Git 非無視の未追跡ファイル（作業ツリー上の実体）。無視された未追跡ファイル、削除済みファイル、シンボリックリンク・ジャンクションは除外。Git管理外のファイル全体を測定する従来のスクリプトと範囲が異なる。旧 NonBlank の結果とも直接比較しない。JSON/viewdef は UTF-8 の物理非空行数を記録し、実装コードには加算しない。定義の分類はフォルダー・ファイル名による暫定ルール。測定中にファイルを変更しないこと（作業ツリーの厳密なスナップショットは取得していない）。

## 検証・残課題

- Python unittest: 仮のcloc出力と実際の一時Gitリポジトリ・SQLiteを用いて、ファイル選択、集計、履歴追加、失敗時の未登録、初期化の非破壊性を確認。
- DB作成と `PRAGMA integrity_check` を確認。
- この環境にclocがなく、実clocによる計測およびWindows上の実行・StudioのUI表示は未確認。添付ソースZIPは全リポジトリではないため、実際の計測値は同梱していない。
- 今回は計測と記録のみ。Logos ActionDef 登録、超わがままセットのUIレス実行、グラフ表示は未変更。
- 既存アプリへの上書き変更なし。既存計測コードの空行除外方式はコメント除外を満たさないため流用せず、clocとGitを利用する。

テスト: `py -3 -m unittest discover -s tests -v`（StepCountフォルダーで実行）。

## v0.1.1 修正

Windows の cloc が非ASCIIのパスを計測できない場合に備え、非ASCII文字を含むパスのソースだけ、一時ディレクトリに元の拡張子を保った英数字名でバイト単位コピーして計測する。DBは元のファイルパスで登録し、元ファイルは変更しない。未計測ファイルが残れば従来どおり全履歴の登録を中止する。DBスキーマ・設定JSONは変更なし。Unicode名・BOM付きファイル・未計測時の未登録をモックclocで回帰確認。Windows実clocは未確認。
