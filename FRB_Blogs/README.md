# FRB Blogs v0.5 — GA探索用データ取得（Phase 1）

Qiita・はてなブログ・note・Zennの公開記事の取得 → SQLite（articles 1テーブル）→ カテゴリー別Markdown全件出力。

## 初回

1. 初回セットアップZIPを `F:\FRB` に展開します。`F:\FRB\FRB_Blogs` と `F:\FRB\make_FRB_Blogs_zip.bat` ができます。既に運用DBがある場合は初回ZIPの空DBで上書きしないでください。
2. Python 3.10以上を用意してください。記事同期だけなら外部パッケージの追加は不要です。GA同期は別途 google-analytics-data が必要です。
3. PowerShellを開き、`F:\FRB\FRB_Blogs\sync_full.bat` を実行します。Qiitaアカウントは設定済みの `tamasub`。公開記事のみ対象です。APIキーは不要です。
4. `database/frb_articles.db` と `export/Unclassified_All.md`、`logs/article_sync.log` を確認してください。

## GA探索用データ取得（v0.5 / Phase 1）

GAアクセスデータは超わがまま集計のための実験材料。既存の記事DBに分析用スナップショットを追加します。記事同期とは独立したバッチで、既存記事・手動分類・メモ・Markdown出力には触れません。

1. 認証済みの同じWindowsユーザーで `python -m pip install google-analytics-data` を実行（導入済みなら不要）。
2. `F:\FRB\FRB_Blogs\sync_ga.bat` を実行。既定は日本時間の昨日までの30日間。任意期間は `sync_ga.bat --start 2026-11-01 --end 2026-11-30`（両端含む）。開始日・終了日はセットで指定します。
3. `logs/ga_sync.log` の `COMMITTED` と `database/frb_articles.db` の `ga_access_detail` / `ga_access_snapshot` を確認。

`config/ga_sync.json` は取得定義。Qiita/ZennのプロパティID、8ディメンション、2メトリクス、既定期間、ページサイズ、タイムアウトを指定。取得期間はスナップショット全体のメタ情報。既定ではPVをINTEGER、ENG秒をREALとして保存し、書式変換しません。取得ディメンションはTEXT、論理キーは property_id＋全ディメンション。サービスはプロパティ定義から付加。取得結果のタイトルや `(not set)` 等は加工・除外しません。プロフィール等も取得したまま保存します。日付は既定の取得ディメンションには含めません。項目変更時にはテーブル列も変わります（将来のVIEWや宝箱定義との互換性を要確認）。初期版は単純な英数字・アンダースコアの項目名に限定し、カスタムディメンションのコロン付き名称等は未対応。

全プロパティの全ページをメモリに取得し、列名・row_count・重複・数値型を検証した後、同一トランザクションでGAテーブルを洗い替えします。失敗時は旧スナップショットを保持し終了コード1。正常な0件は正常な空スナップショットとして反映。既存DBがない場合は作成せず停止。既存記事同期と同じOSロックを利用。GA取得中は他の同期バッチを同時実行できません。GAテーブルは当バッチ専用で、独自トリガーや手書き行を置かないこと。GAの集計・しきい値・サンプリングによる制約はメタ情報と警告で確認できます。ページ間に同じ行数のままデータが変動する場合等は完全には検知できません。APIの全返却行取得は生イベントの完全性を保証しません。

認証はGoogle Auth Platformのパーソナルモード＋gcloud ADC。再認証の例（実際のクライアントファイル保存先に合わせる）:

```powershell
gcloud auth application-default login --client-id-file="C:\Users\tsub-\.config\google-OAuth-cli\client_secret.json" --scopes="https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/analytics.readonly"
```

認証JSONやADCは共有・Git登録禁止。上記のcloud-platformはgcloud ADCの要求スコープであり、GA操作自体は読み取り専用。既存ADCを置換する場合は他の利用アプリへの影響に注意。実APIでは既に手動の取得実験に成功済みですが、新しいバッチでの実通信・Windows実行は未確認。API仕様: https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/properties/runReport 。

宝箱への登録、記事DBとの結合VIEW、超わがまま集計は後続フェーズ。

## はてなブログの設定（v0.2）

差分ZIPは `F:\FRB` に展開して上書きします。既存DBやMDはZIPに含まれません。設定の `hatena.username` と `hatena.blog_id` は、ブログの管理画面の詳細設定 → AtomPub に表示されるルートエンドポイントと照合してください。初期値は `tamasub364` / `tamasub364.hatenablog.com`（ブログURLからの仮設定）です。公開ブログ1つを対象とします。非公開ブログ・有料記事はAI共有前に内容を確認してください。

アカウント設定のAPIキーを `%USERPROFILE%\.config\hatena\credentials.json` に保存します。FRB Launchの起動は不要です。JSONは平文なのでユーザー権限で管理し、Git・共有ZIP・チャットに入れないでください。既存の環境変数は使用しません。キーは書き込み権限も持ち得ますが、このプログラムはGETしか行いません。はてなを一時停止するには `hatena.enabled` を `false` にします。

```json
{"api_key": ""}
```

初回のみPowerShellで伏字入力して設定ファイルを作る例（既存ファイルは上書きします）:

```powershell
$dir = Join-Path $env:USERPROFILE '.config\hatena'
New-Item -ItemType Directory -Path $dir -Force | Out-Null
$secret = Read-Host "Hatena API key" -AsSecureString
@{api_key = [System.Net.NetworkCredential]::new('', $secret).Password} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $dir 'credentials.json') -Encoding UTF8
Remove-Variable secret
```

その後は `sync_daily.bat` のみで認証情報を読み込みます。ブログIDはURLではなく `tamasub364.hatenablog.com` のようなドメイン名を設定します。

公式API: https://developer.hatena.ne.jp/ja/documents/blog/apis/atom/ 。一覧は7件/ページで `rel=next` を追跡します。日次は公開記事最大50件（下書きを除外するため取得ページ数は増える場合があります）。各サービスの初回判定は独立しています。Qiita登録済みのDBでも、はてなが0件なら日次モードで全件取得します。2回目以降は先頭50件を対象とし、古い記事の変更は全件モードで補完してください。

Markdown記法の本文は原文を `body` と `body_markdown` に保存します。HTMLモードの本文はHTML原文、はてな記法は描画済みHTMLを `body_markdown` に入れます（Markdown文書内のHTMLとして保持し、Markdown記法への変換は行いません）。`body` には元の記法を残します。XMLの各記事情報も `raw_data` に保存します。投稿元のカテゴリは `tags`、独自分類は従来の `category` です。削除候補は正常に最終ページまで取得し公開記事が1件以上ある全件取得時のみ付与します。全件数を独立検証できるAPIではないため、候補はあくまで候補です。空一覧、全件下書き、認証・通信エラー、ページの重複等では候補を付与しません。ブログを変更する場合は既存のはてな記事との混在を避けるため処理を停止します。

## noteの設定（v0.3・非公式API）

`config/article_sync.json` の `note` に `enabled: true`、`username: juicy_roses3305`、`timeout_seconds: 30`、`request_interval_seconds: 1.0` を追加済み。APIキー・Cookieは不要です。自分の無料公開テキスト記事だけを対象とします。有料・限定・非テキスト記事は除外します。

一覧は `https://note.com/api/v2/creators/{username}/contents?kind=note&page=1`、本文は `https://note.com/api/v3/notes/{key}`。初回または全件モードは一覧末尾まで、日次は取得順の対象記事最大50件。リクエスト間隔は1秒以上・直列実行・リダイレクトやHTTPエラーは停止（再試行なし）。仕様変更や通信エラー時にはnoteのDB更新全体を中止し、既存データを保持します。他サービスの同期と既存DBのMD出力は従来通りです。

一覧に非表示記事が含まれない可能性があるため、noteの取得では全公開記事の完全性を保証せず、削除候補の自動判定は常に無効とします。ログの `verified_complete=False` は正常な取得でも表示されます。HTML本文は原文を `body`、同じHTMLを `body_markdown` に保存し、既存エクスポーターで出力します。Markdown記法変換は行いません。更新日時がAPIにない場合は公開日時を使います。本文や必須項目が欠損した場合は上書きしません。

非公式APIのため動作保証はなく、noteの利用条件に従って使用してください。取得できない場合は `note.enabled: false` に変更し、Qiita・はてなの同期を続けられます。実APIでの検証は利用環境で必要です。

## Zennの設定（v0.4・非公式API）

`config/article_sync.json` の `zenn` に `enabled: true`、`username: frb_tamasub`、`timeout_seconds: 30`、`request_interval_seconds: 1.0` を追加済み。認証情報・Cookie・追加パッケージは不要です。公開された自分の記事だけを対象とします。

一覧は `https://zenn.dev/api/articles?username={username}&order=latest&page=1`、詳細は `https://zenn.dev/api/articles/{slug}`。初回と全件モードは `next_page` が null になるまで追跡し、日次は最大50件。noteと共通のHTTP GET・アクセス間隔制御を利用し、直列に1秒以上の間隔を空けます。403・429・リダイレクト等で停止し、途中の取得結果ではZennのDBを更新しません。他サービスの同期と既存DBのMD出力は従来通りです。

### Zennの日次差分取得（2026-12-13）

日次は従来どおり一覧順の対象最大 `daily_limit` 件（既定50件）を確認し、DBの既存記事と一覧の明示的な `body_updated_at`、ID・slug・公開日時・タイトル・URLが一致し、保存済み本文が利用可能な記事は詳細GETを省略します。省略した記事のDB行（`last_fetched_at` を含む）を変更せず、Markdown全件出力では既存本文を使用します。新規・変更・削除候補・更新日時が欠損/不正・その他キャッシュ照合不能な記事は詳細を取得します。FULL/初回は従来どおり全件の詳細を取得します。

一覧で把握できないタグのみの変更や、更新日時に反映されない本文変更、日次対象外の古い記事の更新は検出できない場合があります。必要時は `sync_full.bat` で照合してください。非公式APIのため実環境での更新日時の信頼性は未検証です。noteは一覧の更新契約を確認できていないため従来の詳細取得を維持します。

ログには `zenn: START DAILY`、一覧ページ、詳細取得対象slug、`listing_pages`（一覧GET数）、`detail_requests`（詳細GET数）、`reused`（詳細省略数）、`collected`（詳細から収集した数）を出力します。従来の `received` とDB更新件数は詳細取得分のみを表します。通信間隔・失敗時の保全・削除候補の扱いは変更していません。

一覧の `total_count` が null のため、Zennの削除候補自動判定は常に無効（`verified_complete=False` は正常）。記事IDは数値IDの文字列、取得URLにはslugを使用します。本文 `body_html` は `body` / `body_markdown` に原文のまま保存し、`body_format` は `html`。タグは `topics[].display_name`（欠損時はname）、更新日時は `body_updated_at`（ない場合は公開日時）です。既存DB・スキーマ・分類・メモを変更する移行処理はありません。公開状態や著者、ID、slug、本文などの検証に失敗した場合は更新しません。

宝箱の `FRB全記事データベース（本文付き）` の `action_rules` で `condition: in` の `value` に `zenn` を追加してください（`["hatena", "note", "zenn"]`）。既存の `html.preview` を再利用します。実行コードは変更不要です。HTMLの埋め込み・リンクなどは既存プレビューの安全制約に従います。

非公式APIのため利用条件に従って使用し、必要に応じて `zenn.enabled: false` で停止してください。添付された実レスポンスから必要項目を抽出したテストデータ（一覧48件と詳細1件）を使って検証しています。2ページ目以降や他の記事詳細は模擬応答で検証し、実APIの通信は利用環境で確認してください。

## 運用

| BAT | 動作 |
|---|---|
| sync_ga.bat | GA全件取得・GAテーブルのみ洗い替え（既定30日） |
| sync_full.bat | 全公開記事を取得・DB差分更新・MD出力 |
| sync_daily.bat | 投稿日順の先頭50件を取得・DB差分更新・MD出力。サービスごとの初回は全件取得 |
| export_only.bat | 通信せずDBから全件MD出力 |
| reset_hatena.bat | 明示確認後、DBバックアップ・はてな行のみ削除・MD再出力（通信なし） |

### はてなの初期化（任意・今回の再取得用）

DB Browser等の編集画面を閉じ、`reset_hatena.bat` を実行して `RESET HATENA` と入力します。DB全体のバックアップは `database/backups/before_reset_hatena_*.db` に保存されます。Qiita行は削除しません。はてなの分類・メモ・ID等は初期化されます。公開ブログ自体への削除操作は行いません。次に `sync_daily.bat` を実行すると、はてなが0件なので既存の初回全件取得処理が動きます。MD出力失敗時はDB削除が確定済みの場合があるためログを確認し `export_only.bat` で再出力してください。

日次はQiitaの公開ユーザー記事一覧APIの先頭50件です。古い記事の編集は漏れる可能性があるため、必要に応じて全件モードを実行してください。全件モードは最大100件/ページ、100ページ。API仕様: https://qiita.com/api/v2/docs 。

## 分類

新規記事の `category` は `unclassified`。DB Browser for SQLite等で `articles.category` と `memo` を編集し、保存してください。例えば `frb` / `launch` / `studio` / `ai_collaboration`。自動最新化でこれらの値は変更されません。分類後に `export_only.bat` を実行すると移動先・移動元のMDがともに更新されます。

`config/article_sync.json` の `category_filenames` で出力ファイル名を指定できます。未登録カテゴリーも安全なファイル名（ハッシュ付き）で自動出力します。既定ではカテゴリーを横断媒体でまとめます。`export` は自動生成専用領域です。手書きのファイルを同名で置かないでください。Markdown本文は原文を維持します。HTML・はてな記法の記事は前述のHTML形式を出力します。投稿日（JST）降順、記事ごとに日付・タイトル・URL・更新日時・タグ・区切り線を出力します。全件再生成し、内容が同一なら書き換えません。ファイルごとに一時ファイルから原子的に置き換えます（出力集合全体が一つのトランザクションになるわけではありません）。

## データ保護

取得を全て検証してから1トランザクションで登録・更新。記事IDとサービスで一意。通常の同期では削除なし。明示的な reset_hatena のみ例外。Qiitaは全件取得で Total-Count と件数が一致したとき、はてなは前述の全件条件を満たしたときだけ、不在記事を削除候補として記録します。公開停止・非公開化でも候補になるため、削除の確定ではありません。日次50件の不在や通信エラーは候補にしません。候補も本文保持・出力継続。再取得で候補解除。取得失敗時は既存DBからエクスポートを試み、終了コード1を返します。バッチ二重起動はOSロックで防ぎます。

## チャット貼り付け用ZIP

`F:\FRB\make_FRB_Blogs_zip.bat` を実行すると、同じルートに `FRB_Blogs_YYYYMMDD_HHMMSS_ffffff.zip` を作ります。ソース、設定、SQL、テスト、BAT、READMEのみ。DB実データ、MD出力、ログ、バックアップ、キャッシュは標準で除外。実データの調査が必要な時だけ `make_FRB_Blogs_zip.bat --include-data` を明示的に指定してください（DBには本文・分類・メモに加えてGAのアクセス統計が含まれ得るので共有前に確認）。API認証情報はプロジェクト外のユーザー設定に保存し、共有ZIPには含めません。

## テスト

`python -m unittest discover -s tests -v` （FRB_Blogsをカレントにして実行）。

## 未対応

カテゴリー専用UI、タスクスケジューラ登録、クラウド共有は次フェーズ。初回セットアップに含まれるDBは空です。実APIとWindows BATは配布元の環境での確認が必要です。
