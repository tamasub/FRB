# FRB 高密度引継ぎ — 超わがまま集計 v0.3 / 宝箱・GA探索
2026-12-07｜tamasub × AI｜直近開発: 2026-12-06。最新合意・実装を優先し、過去READMEの矛盾する旧仕様は採用しない。

## 0. 再開地点（最重要）
- GA取得→既存SQLite→宝箱→超わがままサーチ→超わがまま集計→検索条件による深掘り、まで実装済み。最新納品 **FRB_Super_Aggregation_UI_v0.3_EditableDrill_diff.zip**。ユーザー実機でv0.2の画面・深掘りを確認し、v0.3納品後も操作会話を継続。v0.3の全シナリオのWindows確認までは未記録。
- **深掘りはデータの範囲を固定することではなく、探索条件を具体化すること。** 元Data＋元項目定義を共通参照し、親検索条件と集計行の条件を合成して次の検索欄へ渡す。条件を編集・全解除すると元の全件に戻れる。v0.2の「深掘り先を抽出済みデータで固定」は明示撤回済み。隠れた固定フィルター禁止。
- 直前の会話: 複数行選択→上部「選択行の素データを掘る」でOR条件を生成可能。各行右端→とキーボード→は現在単一行。選択行上の→を複数選択対応にする案は出たが未承認・未実装。まず現状で使う方針。次の明示依頼を待つ。勝手に機能追加しない。
- 目的は汎用探索能力。GAはその実験材料。アクセス数・読者評価の議論へ逸らさない。ユーザーが本当に知りたいデータに出会ったときに力を発揮する「人間の好奇心を邪魔しない探索環境」を育てる。

## 1. Context / Orientation / Restrictions（合意）
- 集計結果は画面ではなくData。DataとViewの分離が品質保証の分離になる。表示を変えるなら別Viewを追加。検索・集計・表示・取得・永続化の責務を混ぜない。
- 「共通化とは、共通部品を増やすことではなく、新しく作らなければならないものを減らすことである。」「コードを再利用したいのではない。保証を再利用したいのである。」外から／横からつまめ原則: 既存の保証済み部品を壊さず、外側の接続点と定義で拡張。
- 超わがままサーチのロジックは唯一実装。既存GridAggregatorのSUMを再利用。集計結果Data＋動的ViewDefを既存DataExplorerに渡す。GA固有処理を共通Runtimeへ持ち込まない。
- **検索条件は集計母体を決める。集計条件は集計粒度を決める。** 集計結果への検索ではない。素データを検索→集計→既存グリッド表示。集計数値そのものを次の集計入力にしない（二重計上防止）。
- 探索自由度優先。巨大データ対策（絞り込みキャッシュ、SQLプッシュダウン、上位固定条件ラベル）は必要性発生後。現時点では全件参照でよい。元行オブジェクトの非破壊。階層ごとに条件・画面状態を保持。永続化なし。
- 小さな差分で実装→責務単位の自動テスト→接続/実画面テスト→ユーザー実機→違和感回収。CORA（Context/Orientation/Restrictions/Accountability、Expected→Actual→Diff）。人間承認対象は判断差分に限定。最新添付を基準に変更ファイルだけZIP、UTF-8可読。インシデント正本/phase指定があれば従う。今回の資材には該当正本/指定なし、更新していない。

## 2. 資材・配置・履歴（上書き順）
- Windows: 共通アプリ `F:\FRB_Apps\FRB_Studio` / `F:\FRB_Apps\FRB_Launch`。Blogsは別ルート `F:\FRB\FRB_Blogs`。
- 最新ユーザー添付の共通部品ZIP: `FRB_Apps_AI_components_20261206_211418_109422.zip`（v0.3適用前の基準）。次回は最新の実機側ZIPをもらい、v0.3適用有無を確認。旧ベースへv0.3だけ適用してもv0.1/v0.2以前の依存が揃うとは限らない。
- 差分納品履歴（累積ではない）:
  1. `FRB_Blogs_v0.5_GA_Phase1_diff.zip` → F:\FRB
  2. `FRB_Launch_Treasure_Menu_20261206_diff.zip`（5ファイル）→ F:\FRB_Apps、別納品 `frb_treasure_box_GA追加.json`
  3. `FRB_Super_Aggregation_Core_v0.1_diff.zip`（3新規ファイル）
  4. `FRB_Super_Aggregation_UI_v0.1_diff.zip`（8ファイル）
  5. `FRB_Super_Aggregation_UI_v0.2_FilterBefore_diff.zip`（5ファイル）
  6. `FRB_Super_Aggregation_UI_v0.3_EditableDrill_diff.zip`（6ファイル、最新）
- 詳細資料: `FRB_Handoff_20261206_Blogs_TreasureBox_GA.md`（初期構想、別DB案等は旧）、`FRB_Handoff_20261206_GA_Phase1.md`（GA実装時点）。`FRB_Studio/components/data_aggregation/README.md`, `README_UI_20261206.md`, `README_FILTER_BEFORE_AGGREGATION_20261206.md`, **`README_EDITABLE_DRILL_20261206.md`**（最新契約）。

## 3. UI・操作契約（現行v0.3）
- 宝箱一覧の右上「超わがまま集計」から遷移。元検索条件を引継ぎ、検索欄は集計条件エリアより上。「集計母体の抽出条件」、母体抽出件数/全件数と集計結果件数を別表示。
- 集計軸候補: チェックボックスなし、候補クリックで末尾に追加→候補から消える。集計軸・順序: ドラッグ＆ドロップで並べ替え（上下ボタン不要）、×で削除→候補に復活。列順は軸配列順。変更即時再集計。設定欄折り畳み可。
- 候補は既存表示列のスカラー項目。数値軸も可。非表示列・配列/オブジェクトは軸候補外。検索は元の全fields・rowsを参照（非表示列も検索エンジンの既存契約に従う）。軸にない項目も検索・値補完できる。
- 初期軸0個=全体総計。初期指標はレコード件数＋有限数値/NULL/欠損のみの表示数値列SUM。チェックで変更、最後の1指標は解除不可。意味的に合算可能かは利用者判断。COUNT DISTINCT/AVG等、演算許可リストは未実装。
- 集計は検索結果全件（表示ページ100件に限定しない）。検索変更・解除で再集計。検索途中の未確定条件では最後の正常表示を保持しコピー/深掘り不可、確定不正条件はエラー。古い表示行を新しい結果IDとして掘らない。結果変更時に選択解除、ソート列が残ればソート維持。
- 集計結果は既存グリッド（幅/型/キャプション/ソート/選択/ページ/表コピー・挿入）。集計値に元数式を再適用しない。素データは既存行アクション・出力テンプレートを復元。
- →/選択行の素データを掘る→元Data＋生成検索条件の素データ一覧→条件編集・再集計→任意階層の探索。戻ると検索・軸/指標・ソート・選択・列・ページ・スクロール状態を復元。宝箱へ戻る/閉じると探索状態破棄。AirGrid単体探索への入口は対象外。

## 4. 深掘り検索式の厳密な契約（v0.3で変更）
- 親条件 AND 選択集計行。軸複数=AND、行複数=タプル単位OR。親ORは括弧保護。軸なし総計は親条件のみ。表示ソート位置ではなく元結果インデックス。例 `市区町村!=Akashi ((国==Japan サービス==qiita) OR (国==Taiwan サービス==zenn))`。
- `=` 部分一致、`==` 従来完全一致（大小区別なし）、`===` 新規JSONスカラー厳密一致（大小・型区別）。通常は読みやすい `==` を優先し、元Data全件に対し集計キーと検索評価が一致するか検査。不一致/NULL/空文字等は `===`。例 `国==="Japan"`, `項目===null`, `項目===""`。欠損とNULLは同一、空文字は別。既存引用処理、厳密一致はJSONエスケープ。`==` で先頭等号を探すなら `項目=="=値"`（`===`予約化）。厳密一致の値補完も型保持。
- `buildDrillQuery` は生成式を同じ検索エンジンで実行し、Coreの `result.drill(indexes)` の結果と件数・順序・行参照が一致することを遷移前に確認。不一致ならエラーで集計画面維持。Core.drillは正解参照であり、次画面の固定母体には使わない。裏側だけの条件を追加しない。
- 例: 元条件＋国条件で171件、国条件を消せば元条件のみ、全解除で全355件（当時実験の母体）。具体的件数はスナップショット依存。新規階層でも元Dataを参照し、横方向へ条件変更可能。

## 5. ソース地図 / Accountability
以下パスは `FRB_Studio/` 相対（共通コンポーネント）。ブラウザIIFEのグローバルを使用。新規ホスト独自の実装を作らない。
- `components/data_source/data_source.js`: `FRBDataSource` (`SQLiteAdapter`, `JSONAdapter`, `TreasureAdapter`, `Registry`)。TreasureAdapter.snapshot→`{rows,fields,visibleFields}`。raw＋computed fields、表示列定義を組み立てる。検索型推定はStudioSmartSearch、計算はFRBExpressionEvaluator。隠し項目もfieldsに保持。
- `components/data_explorer/data_explorer.js`: `FRBDataExplorer.DataExplorer` 共通一覧。`openTreasure`→`openTreasureSource`。`searchSource()` は集計sessionまたは自身rows/fields。`search({draft})` は共通parse/evaluate、集計session時に `aggregation.rebuild(filteredRows)` へ渡す。`hits=[{r,i}]`（iは元行ID）、`sortHits`, `drawRows`（100件ページ）, `finish`（表/テンプレート）など。キーボード次操作と行→は `drill(i)`。集計入口はオプショナル接続。
- `components/data_aggregation/aggregation_core.js`: `FRBDataAggregation.aggregate({rows,fields,dimensions,metrics})`。`dimensions:['country','service']`、`metrics:[{operator:'count',as:'count'},{operator:'sum',field:'pv',as:'total'}]`。返値 `{rows,sourceIndexes,drill(resultIndexes)}`。凍結済み結果・索引。UI/検索/DB非依存。既存 `wwwroot/js/responsibilities/grid_aggregator.js` の `GridAggregator.build` にSUMを委譲、COUNTのみなら依存なし。入力を浅くコピー、元行参照は維持（探索中の元行変更は禁止）。drillは和集合・重複除外・入力順。
- Core制約: COUNT(*)、SUMは宣言number＋有限JS数値のみ（文字列数値の暗黙変換なし）、NULL/欠損skip、全NULL→NULL、非有限合計は拒否。JS Number精度。軸は文字列/数値/真偽値/NULL、型付きタプル、大小区別、NULL=欠損、空文字/0は別。軸0個は空入力でも総計1行、軸あり空入力0行。入力初出順、列順は配列。重複ID・未知演算等は例外。探索用情報は結果Dataへ混ぜない。
- `components/data_aggregation/aggregation_view.js`: `FRBAggregationView.definition(fields,axes,metricKeys)` →列定義＋Core用metrics。幅/表示名/型継承、衝突回避ID、COUNT幅80px、軸とSUMで同一元項目も別ID。計算済み値に元数式再適用禁止。
- `components/data_aggregation/aggregation_explorer.js` / `.css`: `FRBAggregationExplorer`。`enter` が元rows/fields/候補をsessionに保持、`rebuild` で集計＆動的定義、`change` で条件変更、`paint` で条件UI、`capture/restore/back` で探索スタック。`drill` は `buildDrillQuery` (static公開) を呼び、元rows/fields/出力設定と新queryをセットして一覧へ。`v.drill=i=>this.drill([i])`、複数選択ボタンは `this.drill([...v.selected])`。ここが次回矢印UXを変える場合の接続点。
- `wwwroot/js/responsibilities/smart_search_engine.js`: `StudioSmartSearch` parse/evaluate/tokenize等。v0.3で `scalar_exact`/`===` 追加。`wwwroot/js/ui/studio_smart_search_editor.js`: `StudioSmartSearchEditor.quoteAtom`、項目値補完、v0.3厳密一致の型保持補完。既存の意味を変えない。
- `components/generic_editor/markdown_assets.mjs`: 共通ホストのアセット一覧、既存GridAggregatorと新集計部品登録済み。Launch/Forgerの呼び出し側変更なし。`FRB_Launch/src/ai_workspace_zip.py` が共通部品共有ZIP生成。
- v0.3差分は aggregation_explorer.js、smart_search_engine.js、studio_smart_search_editor.js、aggregation_drill_query.test.mjs、aggregation_explorer_smoke.py、README_EDITABLE_DRILL_20261206.md のみ。Core/既存GridAggregator/ViewDef/一覧本体/CSS/DB/UserDataは不変。

## 6. テスト / Expected → Actual
最新納品README記録（今回の引継ぎ作成時は再実行していない）:
- Node 30/30 PASS = Core16 + View3 + drill query8 + Treasure backend3。Chromium/Playwright 集計画面5シナリオPASS、既存検索draft・一覧layout smokeもPASS。
- 実DnD、候補復活、100行超全件集計、軸外検索、数値検索をSUM前に適用、0件/未確定/不正/古いID保護、複数軸/行OR、厳密一致/補完、親OR、深掘り条件解除、再帰探索、状態復元、元Data・定義非破壊、既存表出力を検証。
- Core初回の関連既存 `components/function_registry/tests/function_registry.test.mjs` で1件既存FAIL（VM側 `StudioSmartSearch.inferFieldType` 不足、Core追加前も再現）。最新30件の対象とは別。全体回帰・Windows Qt WebEngine・大規模性能は未保証。実機で確認できた範囲と模擬テストを区別する。

```powershell
cd F:\FRB_Apps\FRB_Studio
node --test components/data_aggregation/tests/aggregation_core.test.mjs components/data_aggregation/tests/aggregation_view.test.mjs components/data_aggregation/tests/aggregation_drill_query.test.mjs tests/option_settings/treasure_box_explorer.test.mjs
python components/data_aggregation/tests/aggregation_explorer_smoke.py
python components/generic_editor/tests/treasure_search_draft_smoke.py
python components/generic_editor/tests/common_explorer_layout_smoke.py
```

## 7. GA / FRB Blogs / Treasure Box（実験環境の再現に必要な範囲）
- FRB Blogs v0.4: Qiita/はてな/note/Zennの公開記事取得→SQLite→カテゴリ別MD出力。記事正本は各媒体、category/memoはローカル人間資産として保持。日次先頭50件/初回全件、通常物理削除しない。`articles` のキー `(platform,article_id)`。Zenn数値IDとURL slugは別。GAは記事の更新責務と分離。
- v0.5 GA: 既存 `F:\FRB\FRB_Blogs\database\frb_articles.db` 内の `ga_access_detail`, `ga_access_snapshot` のみ更新。別DB案撤回。GAが正本、ローカルは必要期間の作業スナップショット。全プロパティ・全ページ正常取得後にトランザクションで洗い替え、失敗時旧データ保持。正常0件も正常。既存articlesを壊さない。既存排他再利用。
- 設定 `config/ga_sync.json`、`scripts/ga_collector.py`, `scripts/ga_sync.py`, `sync_ga.bat`, `tests/test_ga_sync.py`。標準はJST昨日まで30日、`--start`/`--end`。期間は取得条件で、初期dimensionではない。GAライブラリはGA取得時のみ。Qiita property 537271042、Zenn 537262507。GA4 Data APIを有効化済み。
- 8 dimensions: `hostName,pagePath,pageTitle,country,region,city,sessionSource,sessionMedium`。付加 `service,property_id`。キーproperty_id＋全dimensions。タイトル単体は識別子でない。同一path複数titleあり。指標 `screenPageViews` INTEGER、`userEngagementDuration` REAL秒。取得時除外なし、メタ情報はsnapshotに保持。GA集計行を生イベント/ユニーク人数/記事件数と混同しない。記事結合VIEWは未実装・未確定。
- サービスアカウント鍵作成・デフォルトgcloud OAuthは失敗。独自Desktop OAuthの外部テストモードは成功したが7日制約、Personalモードへ移行し実API成功。長期継続は未検証。課金サービスを追加しない。秘密JSON/ADC/DB実データは共有ZIPに混ぜない。ローカル認証手順（必要時のみ）:

```powershell
gcloud auth application-default login --client-id-file="$env:USERPROFILE\.config\google-OAuth-cli\client_secret.json" --scopes="https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/analytics.readonly"
python -m pip install google-analytics-data
cd F:\FRB\FRB_Blogs
.\sync_ga.bat
```

- GA Phase1模擬テスト53件PASS（既存42＋新規11）。ユーザーWindows実機の同期成功、Forgerでテーブル確認、宝箱で検索動作確認。期間2026-11-06〜12-05のスナップショットが当時の入力。
- 宝箱設定 `%LOCALAPPDATA%\FRBLaunch\UserData\frb_treasure_box.json`。既存 `data_sources`＋`view_defs`、sourceの `caption,url,data_type,output_template,view_def_id,columns,sort,table,row_actions`。GA sourceを4番目に追加した別JSON納品済み。表示: service/pageTitle/country/region/city/sessionSource/sessionMedium/2数値指標、hidden: property_id/hostName/pagePath。`市区町村!=Akashi` 等既存検索動作確認。設定定義とUserDataが混在する問題は将来分離（今回触らない）。
- Launch Files List右クリック: 「Exp列へ戻る」後に「宝箱から探索」。Ctrl+Menu: 「設定を表示」後に同項目。差分 `FRB_Launch/src/app.py`, `src/launch_action_menu_model.py`、関連テスト2、README。既存宝箱を開く入口追加であり別UI再実装なし。

## 8. 保留と次の判断
- 直近はv0.3の実機確認・操作違和感の回収。複数選択→ボタン入口の統一案は任意: 選択行上の→なら全選択、未選択行→なら単一行、キーボード→も同じ、という提案のみ。承認されれば既存drillへの接続変更で済む見込み。現在の上部ボタンで複数行OR深掘りは実装済み。親検索にORを書く操作とも区別する。
- 巨大データ最適化、COUNT DISTINCT/AVG、集計演算の外部許可定義、条件/ViewDef保存、チャート/ピボット等別View、宝箱設定とUserDataの分離、GA記事JOINは保留。必要が出てから判断。不要な責務・品質保証対象を増やさない。
- 次のAIへ: 新しい依頼の最新添付を調査し、過去の納品ファイルを無条件に最新と見なさない。仕様・実装・未確認を区別し、勝手な制約追加をしない。差分ZIP＋検証報告が基本。口調は自然に親しみやすく、技術的判断は厳密に。ユーザーに経緯を最初から説明させない。

## 9. 本書作成時の確認範囲
2026-12-07、現在の会話と旧引継ぎMD、Core/UI v0.1/v0.2/v0.3各差分ZIPのREADME、最新差分aggregation_explorer.jsおよびv0.2 data_explorer.jsの接続箇所、ZIP収録一覧を確認。本書は引継ぎであり、ソース・DB・設定の変更およびテスト再実行はしていない。以前のREADMEにある抽出済み母体固定などの旧設計は本書のv0.3契約で上書きする。
