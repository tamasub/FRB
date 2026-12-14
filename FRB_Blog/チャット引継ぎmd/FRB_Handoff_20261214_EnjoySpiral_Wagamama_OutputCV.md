# FRB研究所 高密度引継ぎ — 2026-12-14
> 対象：12/13後半〜12/14の会話。EnjoySpiral／憲法37条／Grid・Choice Combo・超わがままセット／Output CV／GA履歴／組み合わせの増幅。旧引継ぎ `FRB_Handoff_20261213_EnjoySpiral_CV(1).md` を更新・補完する。旧文書の未実装記述は本書の実装記録を優先。ただし最新実環境の正本は次回添付で確認する。設計合意・差分作成・自動テスト・Windows受入・人間承認を混同しない。

## 0. 次のAIへの最短再起動文脈
- 所長=tamasub、AI=師匠。関西風の軽い対話、笑い歓迎。FRB研究所は釣り竿感度計測から始まり、現在はFRB FamilyとAI協働の研究も進める。目的は効率化そのものではなく「楽しむほど、もっと楽しめる世界」。小さな成功から次のアイデアを生む。急がず加速する。
- 今回の主成果：**共通化＝カプセル化**を徹底。Grid、Python WebView、Choice Comboを先行整備し、検索＋集計＋Outputを超わがままセットに一体化。CVで適用可能なOutput能力の集合を導出する構造を実装。GA取得を洗い替えから取得単位の追記へ変更。
- 最新会話の研究テーマ：**組み合わせが生まれやすい条件は何か？** 資産数だけでなく、接続可能性・組み合わせ成立率・人間が発見する機会を増やす。まだ正式な測定指標・追加憲法としては採用していない。
- 次の実装は所長の依頼に従う。勝手にPDF・グラフ・Command Editor・Studio全面移行を始めない。最新差分は渡したが、すべての実環境適用・受入は未確認。次の添付を基準に調査。

## 1. EnjoySpiral Modelと増幅構造（思想・研究仮説）
- 正式名 FRB EnjoySpiral Model。2026-12-13宣言公開「楽しむほど、もっと楽しめる世界を作りたい」。https://qiita.com/tamasub/items/b554a0cd045976d5c401 。Enjoy=目的、Composition=成長原理、Spiral=成長構造。Enjoy→Discovery→Asset→Composition→Amplification→More Enjoy。
- 「承認済み資産を蓄積するための活動を設計するのではなく、承認済み資産が自然と積み上がっていく世界を設計する」。資産一つの追加で過去の資産にどんな可能性を与えられるか。1つの発想×100の利用先。新たな利用先も既存改善を継承する。
- 所長の判断：繰り返す16時間の作業なら32時間をかけて共通化してもいい。大きな共通化機会は研究の楽しみ。UIの見た目だけ揃えるのではなく、実装・操作・判断・保証を共通化して、同じ指摘や確認を何度も行わなくてよい状態へ。
- **コンポーネント化＝体験・改善のN倍化。CV＝振る舞いの組み合わせのN倍化。** コンポーネントの再利用から能力の再利用へ。Condition/Value/Defを名前付き独立資産として蓄積するため、CVを使おうとする行為自体が増幅しやすい資産構造を促す。機能の実装数ではなく、次のアイデアがどこまで既存資産の組み合わせだけで成立するかを重視。
- 資産100→101＝+1%。新資産が100個すべてと組み合わせ可能なら新しい二資産候補は最大100通り（順序なし、自己組み合わせなし）。C(100,2)=4950→C(101,2)=5050。実際に100通りが有用・成立する保証でも価値100倍の実証でもない。仮に新資産との成立率pなら新規成立候補の期待数100p（均一な率を置く概念モデル）。全体の組み合わせ率と新資産固有の率は区別する。
- 直近の整理案（まだ正式定義ではない）：独立性（個別用途に依存しない）、接続可能性（共通契約）、合成可能性（新能力に組み立てられる）、発見可能性（宝箱・能力ツリー）、適用可能性（CV Condition）、試行容易性（超わがままセット）、信頼性（Expected・責務保証）、蓄積性（GA履歴のように過去を消さない）。技術的に接続できることと、人間が組み合わせを発見することは別。
- 三つの増幅軸の提案：①資産数 ②組み合わせ成立率 ③人間が組み合わせを発見する機会。宝箱／Forger／Logosは資産と人が出会う場所。使用→違和感・発見→新能力→別利用先への波及がEnjoySpiralの実証候補。数値指標のために楽しみを犠牲にしない。
- 130KS目標：2026-12-10の3アプリ267.8KS→2027-06-11までに130KS。品質・機能維持、読みづらい圧縮・JSONへの複雑さ移転禁止。コード量/承認数/接続可能性等の定量化は検討を継続する。CORA、承認工学、Type Catalog、CVはこの上位目的への手段。

## 2. 憲法・判断のカプセル化（最重要制約）
- 憲法第37条：共通化＝カプセル化。責務単位で実装・HTML/表示・CSS・状態・操作・公開契約・テストをまとめる。原則 `F:\FRB_Apps\FRB_Studio\components\<責務>`。既存配信契約に必要な物理配置例外は理由を明示（Choice Comboはwwwroot）。サービス責務は第31条に従い独立。利用元は公開契約で接続し、内部処理・CSSの補完、同じ実装の複製、暗黙の制約緩和をしない。意図的なテーマ・外枠・Data指定とは区別。
- **判断のカプセル化：** コンポーネントが自分で判断できることを利用元へ委譲しない。パラメータ化で内部判断を外部に移すことも不可。公開パラメータは利用元が意図的に異なる体験を選択するため（Grid列幅永続化OFF、セット集計OFFなど）。正常動作に必要な配置・空き領域・高さ・スクロールは部品内部で判断。必要な外部サービス呼び出しも部品自身が保証する。
- 同じ制約が実装時に薄れたら新規要求ではなく既存制約不成立の是正。速度・納期・影響範囲を理由に勝手に妥協しない。満たせない場合は緩和範囲・理由・影響・代替・残リスク・終了条件・是正/検証を提示し、人間承認前に進めない。他の大きな設計判断・安全品質の承認も維持。全部完了していない共通化を完了扱いしない。
- 正本改定差分：`frb_constitution_revision/frb_coding_constraints_data_v0_3.json`（基準 `frb_coding_constraints_data_v0_3(9).json`、37条のみ＋review_revision変更、revision=`20261213-enjoyspiral-encapsulation-internal-decisions`）。他36条不変。第37条に判断カプセル化・Choice ComboのExpected追加、履歴と判断ログ、当該条文のみ確認/承認を未確認/未承認へ戻し承認者等クリア。AIは承認を代行しない。最新実環境正本の承認状態を確認すること。
- Foundation 019/027/028、憲法10/12/20/29/31/35/36/37：最新実ソース必須、既存資産調査→共通化→最小実装、標準経路迂回禁止、Forger/Logos個別業務処理ゼロ。名前付きDef参照を使う。新規IF等の原則禁止の詳細範囲は旧思想案と正式条文を区別。incident_file/phaseを確認、差分ZIP（元の階層・名称維持）、UTF-8可読、削除明示、実施/未実施テスト・残件明示。添付外台帳のインシデントを捏造しない。
- CORA=Context/Orientation/Restrictions/Accountability。Expected=責務が成立した世界の記述。保証を資産として育てる。同じ承認を二度させない、同じ指摘を二度させない。意味のある残留物は内部概念（公開に使う場合は本人の意図を確認）。

## 3. CV / Logosの現状（旧引継ぎの未実装記述を更新）
- 原則 `CV(input,condition,value) = executeDef(executeDef(input,condition),value)`。Condition/Valueは登録済みの型＋IDによる名前付きDef参照。直接条件・個別実行コードを参照に埋めない。Value省略不可、無加工もRETURN。登録済み≠人間承認済み。Type/Def/Executorの契約・保証の蓄積が目的。条件ごとにCVエンジンを作らない。
- 先行差分 `FRB_Apps_diff_20261213_CV_JSON_Routing.zip` のREADME確認済み。新文法 `全FRBリポジトリ.Git.Status`／`ダウンロード.files.最新ZIPファイル名.RETURN`／`全FRBリポジトリ.Git.Commit(ダウンロード.files.最新ZIPファイル名.RETURN)`／`全FRBリポジトリ.Git.Push`。`Expressions.compile()`→LogosData→`execute_data()`→CV。既定ConditionはWhereDef TRUE、Valueは明示。最新ZIP名はSearchDef＋RETURNの1CV。既存SmartSearch、work_operations、StudioのFieldContractResolver/DefinitionValueValidatorを再利用。任意SearchDef全機能は未対応、旧文法互換とQiita旧経路の完全CV移行は残る。
- Launchは `type: logos` JSONを通常Openで起動。`FRB_Studio/container/logos/templates/console.json` / `git_work.json` をMy Workの通常登録へ。固定virtual投影は廃止。旧 `FRB_Launch/src/logos_menu.py` はCV_JSON_Routing差分で手動削除対象（退避 `_archive/20261213/...`）。実環境で削除済みか要確認。JSONロードで実行しない。Git操作は明示実行・既存確認を維持。
- 最新のOutputCV差分でCV実装正本を `FRB_Studio/components/cv_runtime/runtime.py` へ移動。`container/logos/engine/cv.py` は互換import。単一CV実装をLogosとセットが共用。JS版CVの再実装はしない。CV自体は複数候補を返す専用エンジンではなく、Outputアダプターが登録ペアを全件実行し結果集合を構成する。

## 4. 共通化の進捗・残課題
| 対象 | 現状 | 残件 |
|---|---|---|
| FRB Grid | Wagamama系Webの先行移行 | Logos一時結果・集計結果等の列幅永続化、Studio本体/詳細/サブGrid、CSS隔離 |
| Python WebView | 共通View/Page/Profile、ローカルclipboard | Windows受入・EXE再ビルド確認 |
| Choice Combo | 共通化＋配置判断の是正差分提供、所長OK | 実機/極小サイズ/外部CSS強制上書き未保証 |
| 超わがまま検索＋集計 | セット一体化方針で差分提供 | ホスト別CSS/責務棚卸し、全制約再認定 |
| Output | CVメニューと既存コピー能力をセット内包 | 実ユーザー定義統合、将来の能力追加 |
| Command Editor | 後日対応と所長決定 | Logos入力欄全体のカプセル化 |
| Studioへのセット導入 | 将来の接続予定 | 現行画面を調べ、必要なら集計OFFで移行 |
- QtネイティブGridは所長が明示的に対象外「Qt系統はいいよ。わすれて」。Python WebViewの共通化はこれとは別。外からWin環境を推測して実機PASSにしない。

### 4.1 FRB Grid
- `FRB_Studio/components/grid/{grid.js,grid.css,README.md,tests/grid_smoke.py}`、差分 `FRB_Apps_diff_20261213_Grid_Phase1.zip`。`new FRBGrid.Grid(root,...)`／`render(options)`、`columns`,`rows`,`pageRows`,`selected`,`selectionMode`,`columnWidthPersistence`,`saveWidth`,`onWidth`,`onFormat`,`onSort`,`cell`,`total`等。GridにStudio ViewDef schemaを依存させない。
- Gridが選択・表示・列幅ドラッグ・保存ポート呼出し・TSV等を所有。既存 `FRBExplorerViewDef.presentationStore` の保存/復元を利用。外部から保存先/キーを渡すのはよいが、保存/復元処理を利用元に書かせない。保存なしは意図的OFFのみ正常契約としたい。**保存先なしの現状は未完了であり制約緩和承認ではない。** ViewDefの既存保存時機維持。
- Ctrl+C：選択セル優先（Ctrl+クリック）、行は全ページ選択範囲、ソート順/表示列順/元値を維持、TSV/CRLF、ヘッダー・チェック・操作・合計行除外、タブ/改行/引用符エスケープ。セルの非連続選択は交差範囲の未選択セルを空欄。テキスト編集中は横取りしない。`FRBMarkdownCore.copyText`を再利用。Excel実貼付未確認。

### 4.2 Python WebView
- Logos Ctrl+Cが宝箱と異なり動かない件から共通化。`FRB_Launch/src/frb_webview/__init__.py`。`create_profile`（off-record/永続）、`create_view`（profile/既存page/factory/owner/zoom/clipboard_origin）。localhostの同一明示ポートのみclipboard権限を許可、外部Browserは標準のまま。ForgerのドッキングPage状態保持。ホスト `logos_launch.py`,`option_settings_window.py`,`forger_workspace.py`,`launch_web_view.py`。
- 差分 `FRB_Apps_diff_20261213_Python_WebView.zip`、README記録：105 PASS/6 baseline FAIL、Qtテストダブル。C# WebView2対象外。実ClipboardとWindowsは未確認。問題が残る場合は共通WebViewを診断しGridに個別コピー実装しない。

### 4.3 Choice Combo（第37条是正）
- 正本 `FRB_Studio/wwwroot/js/components/choice_combo/{choice_combo.js,choice_combo.css,README.md,tests/...}`。NativeShellのwwwroot配信都合。単一/複数候補、チェック、絞り込み、選択・確定/取消・CSSを所有。文法/検索式保存は `studio_smart_search_editor.js` 側。`FRBChoiceCombo.setupChoices` または `setup`、`open/close/isOpen/destroy`。
- Logosで候補が1行しか見えず背後Gridを押し下げた。旧 `flowCompletion/layout/density/maxWidth` 等で表示を外部委譲していたため制約違反。所長のExpected：**どの利用元・どのウィンドウサイズでも利用可能領域の範囲で、①ポップアップ展開 ②背後Grid不動 ③候補をスクロール選択可能 ④利用元に表示領域判断なし。**
- 是正：固定位置の独立レイヤー（開いているdialogまたはbody）、アンカー/viewport実測で幅・上下・高さ・密度を内部決定、最大幅480/高さ350を標準、狭小時は重ねて表示・全体スクロール。表示中resize/scroll/anchor移動追従。旧layout/density/maxWidth無視、inlineへ戻さない。Space/Ctrl+Spaceトグル、Shift+Space文字、Enter/Tab/→確定、Esc取消。検索アダプターの既存multipleActive=falseによる未チェック単一補完維持。保存済み複数選択復元。
- 差分 `FRB_Apps_diff_20261213_ChoiceCombo.zip` と後続 `FRB_Apps_diff_20261213_ChoiceCombo_SelfPlacement.zip`（13ファイル）。後者README記録：320×210、画面端、表示中リサイズ、Grid不動、Logos/宝箱/ちょい掘り/Forger回帰PASS。SQLite表挿入の列選択期待値はbaseline同失敗。任意外部CSS強制上書き、物理的に操作不能な画面、Windows未保証。

## 5. 超わがままセット / Output CV（最新Apps変更の核心）
- 所長合意：検索UIと集計UIを別コンポーネントへ無理に分ける意味が薄い。**独立して再利用したい能力は分離し、一体で再利用したい体験はカプセル化。** 検索/集計エンジンとSearchDef/AggregateDefは独立維持、外部UI契約はセットに集約。Studioでは弊害があれば当初集計OFFで使ってよい。利用元がCSSで機能を隠さない。
- 基準ZIP `FRB_Apps_AI_components_20261213_221244_242114.zip` ＋ `FRBStudio_App20261213_221301.zip`。最新差分 `FRB_Apps_diff_20261213_WagamamaSet_OutputCV.zip`（24ファイル、削除なし、F:\FRB_Apps直下）。実ファイル確認済み。次回はこれを適用済みか最新添付で確認。
- 既存 `FRBWagamamaListSet.ListSet`（DataExplorer）を育てる。`FRB_Studio/components/data_explorer/data_explorer.js` / `.css`、`data_aggregation/aggregation_explorer.js`、`data_source/data_source.js` / `local_host.py`、`tools/option_settings/server.mjs`、Logos `host.py` / `console_ui/console.js` / `.css` 等。Grid、Choice Combo、検索・集計、既存Keyboarder Ex Web浮動Popupを内部利用。ホストに新規Output UI/条件判定を実装しない。外部ホストの外枠・既存連携は維持。
- 公開契約（実装済み）：`features:{aggregation:true,output:true,columns:true,definitionPersistence:true}`（既定）。集計falseはUI/コントローラ生成なし、output falseはOutput操作なし、columns falseは取込項目編集なし、definitionPersistence falseは定義選択/保存無効。`outputLabel`で主ボタン名称（未指定なら従来コピー/挿入名称）。`outputRequest(endpoint,params,options)` は任意の接続ポート、通常データAdapter.request自動利用。接続なし時はCVエラー明示。LogosはローカルAPI接続のみ。
- 所長UI要求：**「解除」ボタンの右にForger保存ボタン風のスプリットボタン**。下部コピーFooter廃止。主ボタンは従来既定（登録テンプレートまたは表）、▼で他Outputを選択すると実行（選択した方式が恒久既定になる仕様ではない）。Gridを押し下げない。選択/検索/集計状態の変化で古いメニュー/非同期応答を破棄。Forgerの構造化表/値挿入・Undo/Redo、Launchネイティブclipboard境界、Logos結果保持、Grid Ctrl+Cの標準TSVは維持。Forger保存ボタン部品自体の共通化は今回対象外。
- 問題の出発点：宝箱ではQiita記事のLink挿入用と本文用を別入口に登録。今後は入口1つで利用時のOutputを選択。「データ探索先とデータの利用方法を分離」。既存の単一 `output_template` は互換維持。実ユーザー登録は添付外で変更なし。重複定義を自動削除しない。

### 5.1 Output CVの実装契約（実ファイル確認済み）
- `components/data_explorer/output_catalog.json` に `cv_default_condition`、名前付きWhereDef/ExpressionDefの `defs`、Condition/Value参照の `pairs`。`output_cv.py` の `resolve_outputs(context,catalog=None)` が既存 `CVRuntime` を生成し、全pairsを `runtime.check_condition()` と `runtime.CV([context],...)` で実行。複数成立のValueを連結、重複Output IDは拒否。`output.available` はflagsが全true＆指定text_fieldsがすべて存在するcontextを選択、`output.offer` が登録済みoutput descriptorを返す。専用の別CVエンジンではない。
- サーバに送るのは選択の構造・有効性・全選択行で利用可能な文字列項目名（`textFields`）等のメタ情報のみ。本文等データ実体を送らない。セット内部で既存テンプレート/表変換/Grid TSV能力を利用。集計行に生データ向けテンプレートは提示しない。
| id | Condition | Value(kind) |
|---|---|---|
| legacy_template | legacyTemplate | 登録済みテンプレート |
| markdown_table | tableAllowed | table |
| single_value | valueAllowed | value |
| tsv | tableAllowed | tsv |
| article_link | rawOutputAllowed＋title,url | template `- [%title%](%url%)` |
| article_body | rawOutputAllowed＋title,body | template `# %title%\n\n%body%\n\n---\n` |
| article_body_markdown | rawOutputAllowed＋title,body_markdown | 同様のMarkdown本文 |
- Blog専用ifをUIに書かず、項目・状態の条件からメニューを導出。対応可能な既存kindを使う新テンプレートはDef/pair追加で候補を増やせる（テストあり）。任意の新ActionやPDF生成まで定義だけで動くわけではない。新しい実行能力が必要になった時だけ共通資産を育てる。Catalog正本の承認済み状態へは変更していない。
- 所長の価値観：ここが今後一番アイデアを出して楽しめるエリア。CVは条件によって単一ではなく複数の振る舞いを提供するのに有効。出力はコピーに限らない。将来グラフ、PDF、文書出力などあり得るため名称も変更可にした。生成能力と届け先の分離は設計案にとどめる。**とにかくカプセル化して一か所に機能を集中させておけば、拡張はどうにでもなる。** 将来を先回りして大量実装しない。
- 検証記録：Node43 PASS、Chromiumで新CV定義追加のみ、候補切替、機能OFF、ラベル、Grid不動、Logos実HTTP、宝箱実NodeホストCV本文出力、Forger挿入/Undo/Redo、ちょい掘り狭小レイアウト、選択性能を確認（ZIP内READMEによる）。`aggregation_explorer_smoke.py` の都市選択後待機と `explorer_viewdef_smoke.py` のデータバー背景位置/サイズはbaseline同失敗。SQLite AirGrid全ケース一括完走・全テスト・Windows Qt/WebView2・Studioメイン移行未確認。既存ホスト別CSS/レイアウト責務残り。完全なカプセル化再認定は未了。インシデント正本未添付につき未登録。

## 6. Logos Command Editor（後回し）
- 所長：この入力欄が今後主人になり各所で活躍する姿が見える。優先度高いが今はセットを先に。仮称FRB Command Editor。現状はLogos Console内のHTML/CSS/入力制御/履歴/お気に入り/能力ツリーに分散、一部Choice Combo等共用。実装未着手。
- 将来、テキスト入力・補完操作・履歴/お気に入りUI・能力ツリー・キーボード・確定イベント・CSSを部品化。Logos固有文法/能力定義/実行エンジン・保存先は接続契約にする。部品内部が保存/復元やChoice Combo等を利用。Forger内等で一つ配置するだけで同じ体験を得る。既存資産を調査してから決める。新規別実装はしない。

## 7. FRB Blogs — GA取得履歴を蓄積する（最新の実装）
- 所長「今ある情報を書き換えるのがしのびなくなってきた」。洗い替え→情報取得時点ごとの追加のみ。以前の会話で12/6実APIの30日集計はQiita242＋Zenn113＝355行と報告（現在実DBは未添付のため最新正確値未確認）。毎日355行なら年間129575行程度。生イベント数ではなく集計行。蓄積自体が将来の分析・組み合わせ資産。
- 基準 `FRB_Blogs_20261213_224022_872828.zip`、差分 `FRB_Blogs_diff_20261213_GA_AppendHistory.zip`。**F:\FRB直下へ展開**（Appsのルートとは別）。4ファイル：`FRB_Blogs/README.md`,`scripts/ga_collector.py`,`scripts/ga_sync.py`,`tests/test_ga_sync.py`（すべてFRB_Blogs配下）。実データ・認証情報含めない。v0.6。
- DB `F:\FRB\FRB_Blogs\database\frb_articles.db`。`ga_access_detail`＝全明細、従来列＋`snapshot_id`/`fetched_at`（UTC取得完了）、`ga_access_snapshot`＝取得単位メタ（id/取得時刻/期間/定義・API報告JSON/件数）、`ga_access_latest`＝最新IDのみの読取専用VIEW。最新0件ならVIEWも0行。既存記事・分類・メモ・Markdown出力と独立。
- `sync_ga.bat`（従来と同じ）、既定JST昨日まで30日、任意 `--start 2026-11-01 --end 2026-11-30` 両端含む。config/ga_sync.json：Qiita/Zenn、8 dimensions/2 metrics、ページサイズ等。PV INTEGER、ENG秒 REAL、取得dimension TEXT、未加工タイトル/(not set)維持。既定で日付dimensionなし。論理キー=snapshot_id＋property_id＋全dimension。全プロパティ全ページ取得・row_count/重複/型検証→一トランザクション追記。正常0件はメタのみ、通信/書込失敗は履歴維持終了1。過去行をUPDATE/DELETEしない。旧DBなしなら停止、OSロックで他同期と排他。
- 初回正常取得で旧snapshotをid=1として旧日時/全明細/条件・報告保持し移行。今回分id=2、以後追加。同じ期間再取得も別ID。移行＋取得を同じトランザクションで確定し失敗時旧スキーマ/データへ戻す。事前にDB編集アプリを閉じバックアップ推奨。独自index/trigger/FKがあれば削除せず停止。項目追加は列追加、廃止列/過去値を残し新取得分はNULL、同名型/大小文字変更はエラー。英数字/_以外のカスタムdimension名は未対応。
- **重大注意：毎回重複する30日間の観測結果なので、全履歴のPV単純合算は二重計上。日別アクセス履歴ではない。** 従来の宝箱アクセス分析は`ga_access_latest`へ変更するか最新snapshot_idに絞る。取得時点比較はsnapshot_id/fetched_atを軸にする。既存結合VIEW・探索定義は運用側で確認（今回未変更）。APIのしきい値・集計・ページ間変動等の限界は保持。過去洗い替えで消えた値は復元できない。
- **本引継ぎ作成時に実再検証済み：** 上記元ZIP＋差分を一時ディレクトリに展開し `python -m unittest discover -s tests` を実行。60件、終了0、OK（約1.25秒）。意図した異常系ログあり。GA移行/追記/0件/ロールバック等は模擬API＋一時SQLite。実Windows/実DB/実GA通信は未確認。運用受入はDBバックアップ→sync_ga→COMMITTEDとsnapshot/detail件数、旧値保持、latest整合の確認。記事DB正本を提供なしに書き換えない。
- Zennの日次変更なし本文取得省略（旧作業）も基準/差分READMEに存在。更新判定不明は再取得、FULLで補完、noteの詳細取得は維持。旧引継ぎ参照。

## 8. 次チャットへの持参物と再開候補
- 最新全体文脈：`ChatGPT共有用文脈v1.3.md`、`FRB_CV_Design_Principles_v0.2.md`（古い実装状況・詳細案は最新合意と比較）、最新実環境の憲法/Foundation正本、必要に応じ旧引継ぎ。現在の本ファイルは研究・開発継続用の要点でありコード正本ではない。
- Apps作業時：最新AI components ZIP＋必要に応じStudio全体ZIP。前回基準221244/221301とOutputCV差分を混同しない。差分適用状況はユーザーの新ZIPで確認。Blogs作業時：最新BlogsソースZIP、実データが必要な場合のみユーザー承認でDB添付。認証JSONは不要。
- 再開候補（優先順未決）：①組み合わせを生む条件の研究・記事化（指標は仮説）②セット/Output CVの実機確認とQiita入口整理③残ったGrid列幅永続化・ホストCSSカプセル化④Studioメイン/サブGridへの移行、集計OFF契約⑤GA移行後の最新/取得時点分析⑥Logos Command Editor⑦CV/Logos旧経路完全移行・Type Catalog整備。所長が選んだものだけ着手。
- 新要求は小さな成功→共通能力→既存資産との組み合わせ→次の成功にする。資産を増やすための活動そのものを目的にしない。機能を完成させるより、同じ種類の次の機能をどれだけ自然に生み出せるかを意識する。

## 9. 証拠の範囲
- 本書作成時に `/mnt/data` の最新基準/差分ZIPの存在、CV_JSON_Routing/Grid/Python WebView/Choice Combo SelfPlacement/OutputCV/GA AppendHistoryの内部README、Output CVのJSONとPythonソース、旧引継ぎを直接確認。GAのみ再実行60 PASS。Appsの過去テスト結果は各差分のREADME・会話の実施記録であり今回再実行していない。各差分のWindows適用済み・人間承認済みは保証しない。引継ぎ作成に伴う製品コード変更はなし。

> 要するに：機能を一つ増やすのではなく、次の機能を生み出す能力を増やす。コンポーネントとCV、データ蓄積、人間が資産に出会う体験を一緒に育てる。楽しむほど、もっと楽しめる世界へ。
