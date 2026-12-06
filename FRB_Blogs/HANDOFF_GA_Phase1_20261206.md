# FRB 引継ぎ — GA取得 Phase 1 / 超わがまま集計

2026-12-06｜元資材: FRB_Blogs_20261206_184801_258586.zip、FRB_Apps_AI_components_20261206_182203_303612.zip（宝箱側、今回変更なし）。前回の復元引継ぎより本書の最新判断を優先。

## Context / 目的
- 主目的は「超わがまま集計」という汎用能力を作ること。アクセス履歴の分析・読者数評価は目的ではない。GAは多次元＋数値の実験材料。統計の解釈や読者数の分析に話を逸らさない。
- 既存の宝物箱からのちょい掘りを起点に、一覧 → 集計 → 選択した集計行の根拠素データ → 再検索・再集計を再帰的に繰り返す。深さは固定しない。集計値そのものを再集計して二重計上しない。
- 一覧画面右上の「超わがまま集計」ボタンから遷移するイメージ。任意のディメンションの組合せ・順序。件数、閲覧数、ENG時間が初期の観察対象。件数の定義（行数／記事の重複除外）は最終未確定。期間はGA取得条件であり、初期集計軸には含めない。
- 「共通化とは、共通部品を増やすことではなく、新しく作らなければならないものを減らすことである。」「コードを再利用したいのではない。保証を再利用したいのである。」「DataとViewの分離が、品質保証の分離になる。」
- 集計結果は画面ではなくData。表示が気に入らなければ別のViewを作ればよい。集計の責務と表示の責務を分離。既存RuntimeにGA固有処理を持ち込まない。
- 横からつまめ（外からつまめ）原則：項目単位の幅・型・表示名等を保持し、選択された集計軸に基づきViewDefを動的に組み立てる。Data＋ViewDefを既存一覧コンポーネントへ渡す。既存検索コアは唯一実装。画面状態や探索経路の保持は後続設計。初期はViewDefの永続化不要という案。

## 認証の実績
- GA4: qiita 537271042、zenn 537262507。Google Analytics Data APIを有効化。初期プロジェクトMy First Projectのサービスアカウント鍵生成はポリシーにより拒否、通常のgcloud OAuthクライアントもGA権限で拒否。独自OAuth＋テストユーザーで認証できたが7日間制約のためパーソナルモードのデスクトップアプリへ変更。
- パーソナルモードのOAuthクライアント作成、ブラウザ認証、Python `BetaAnalyticsDataClient` のAPI呼出成功済み。追加の課金サービスを使わない。有料アップグレードはしない。無料トライアルを開始済みだが、今回の認証は別のPersonalプロジェクト。トライアル終了後の継続実機確認は未実施。
- 実際の再認証コマンド（秘密JSONそのものは共有しない）:

```powershell
gcloud auth application-default login --client-id-file="C:\Users\tsub-\.config\google-OAuth-cli\client_secret.json" --scopes="https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/analytics.readonly"
python -m pip install google-analytics-data
```

- cloud-platformを省くとgcloudが拒否。ADCはローカルに保持。Personalモードでテストモード固有7日間制約は回避する方針（長期継続の実機観測は未実施）。
- 8ディメンション＋2メトリクス同時指定の実API成功。Qiita 242行、Zenn 113行（当時30日間のrow_count、表示は各10行）。GA集計行であり記事数ではない。

## Phase 1 実装成果 / Accountability
- `config/ga_sync.json`、`scripts/ga_collector.py`、`scripts/ga_sync.py`、`sync_ga.bat`、`tests/test_ga_sync.py`、README・共有ZIP作成の設定許可リスト更新。
- DBは既存 `database/frb_articles.db` を利用。別DB構想は廃止。`articles` は読み取りで存在確認するだけ。GAは正本ではなく取得時点の作業データ。`ga_access_detail` と `ga_access_snapshot` のみ書き込み。定義変更時は列も変更。全プロパティ・全ページ正常取得後に同一トランザクションで洗い替え、失敗時旧データ維持。既存記事同期の排他を再利用。記事同期・MD出力は変更なし。
- ディメンション: hostName, pagePath, pageTitle, country, region, city, sessionSource, sessionMedium。サービスとproperty_idを付加。キー=property_id＋全ディメンション。タイトルは識別子にしない。同一パスに複数タイトルが存在することを実APIで観測済み。
- メトリクス: screenPageViews INTEGER、userEngagementDuration REAL（秒）。取得時は全行を保持し、都市・流入元・プロフィール等の除外はしない。UI側で検索・絞り込み。GA集計結果は生イベントではない。サンプリング・しきい値・other行等のメタ情報を保持。
- 初期実装判断: 既定はJSTの昨日まで30日間、日付は固定化して全ページに使用。明示期間は --start / --end。正常0件は正常な空スナップショット。既存DB不在なら停止。全取得をメモリに保持する小規模実験仕様。GAテーブルはバッチ専用。GoogleライブラリはGAバッチのみ必要。pythonコマンドは実機で成功したものを採用。
- テスト: 既存42件＋新規11件=53件PASS（Linux、模擬API）。実Windows/BATと新バッチの実API通信は未実施。既存DB本体・認証情報は配布ZIPに含めない。共有ZIPの--include-dataはGAアクセス統計も含み得るため注意。

## 次の作業
1. 差分ZIPを F:\FRB に展開し、`F:\FRB\FRB_Blogs\sync_ga.bat` を実行。ログ COMMITTED、DBテーブル・メタ情報を確認。
2. Phase 2: 最新宝箱定義と実DBから ga_access_detail を既存探索対象に登録。必要に応じて記事URLとの結合VIEWを作る。Zennの数値記事IDとURL slugは異なる。GA側はhostName/pagePathで照合、現行タイトルは記事DBから。非記事ページもLEFT JOIN等で失わない。具体的なJOIN仕様は未確定。
3. Phase 3: 超わがまま集計。集計軸自由選択、COUNT・SUM、集計結果Data、項目単位定義からViewDef組み立て。既存検索・グリッドの再利用。集計対象全件／検索結果の扱いは意識合わせ候補。
4. Phase 4: 集計行から元データを取り出し同じコンポーネントに渡す再帰探索。戻る・状態保持等の設計。GA固有ロジックなし。表示形式へのおねだりは別Viewへ。
