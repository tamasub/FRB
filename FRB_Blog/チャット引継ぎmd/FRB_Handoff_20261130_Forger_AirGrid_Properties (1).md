# FRB研究所 引継ぎ — Forger / Keyboarder Ex AirGrid / Markdown Editor

- 対象：2026-11-29夜の開発セッション（引継ぎ作成 2026-11-30）
- 状態：初期実装完了、実機体験でぼちぼち磨く段階。次の具体的改修は未指示。
- 目的：次のチャットで過去の判断・失敗・体験・実装の現在地を復元し、同じ確認や失敗を繰り返さない。
- 全体思想の参照：プロジェクト内 `ChatGPT共有用文脈v1.1.md`（2026-11-27）。本書はそこからの実践差分。実装の正は次回添付の最新ソース。ユーザーとGPT師匠の関西風・笑いのある協働を継続する。

## 0. 最重要：現在地とベースライン

最後のユーザー発言：「はい。まずは。ありがとうございます。ぼちぼち磨いていきましょう。笑い」。大規模追加・再設計を勝手に始めず、次の違和感を受け取ってから対応する。

| 種別 | ファイル |
|---|---|
| 最後の全体ソース | `FRB_Apps_AI_components_20261129_230634_761219.zip`（1326エントリ） |
| その後の最終差分 | `FRB_Apps_diff_20261129_properties_airgrid_compact.zip`（18ファイル、約73KB） |
| 適用先 | `F:\FRB_Apps\` 直下。Launch/Forger終了→上書き→再起動。exe運用なら必要に応じ再ビルド |

最後の全体ZIPは最終差分の**適用前**。再構築が必要な場合はこの2つを順番に重ねる（過去の差分を再適用しない）。次回もっと新しい全体ZIPが添付されたらそちらを優先し、適用状況を実ファイルで確認する。最終差分適用後のWindows実機スクショ・明示的な動作報告はまだない。ユーザーの謝意を全機能実機PASSと解釈しない。

本引継ぎでは上記2 ZIPの内容・README・主要コードの所在を確認したが、テスト再実行はしていない。テスト結果は前セッションの報告。古いREADMEの仕様と矛盾する場合、後続追記・最新差分の実装を優先する。

## 1. 研究思想・今回生まれた原則

FRBは釣り竿から始まり、見えないものを可視化・構造化・共有する研究へ拡張。AI協働の成功とは、人間が次は何をしようかと考え続けられること。目的固定・体験駆動型研究、小さな成功を増幅する原則、意味のある残留物（違和感を回収する）、DataとViewの分離、責務分離、操作UIの潜在化を大切にする。

### しらぁ～っとおねだりする原則（Draft）

**自分の技術力の天井で、自分の要求を決めない。**

技術的知識があるがゆえに、実装の難しさを想像して自らの要求を無意識に抑制してしまうことがある。AI協働では「自分に作れるか」ではなく「どんな体験をしたいか」を起点とする。実現できるかどうかはAIと一緒に考えればよい。自分には到底できないと思うことでも、まずは、しらぁ～っとおねだりしてみる（笑）。**自分の技術力の限界を、思考拡張の限界にしてはならない。**

- 発端：Box/Row/Column内で、その場でMarkdown Editorが起動することを半信半疑でおねだり→実機で実現。「しらぁ～っとおねだりしてきたから、今の俺がある」。FRB行動指針への追加用文章として合意。正式カタログファイルへの反映自体は未確認。
- おねだり→実現→新しい体験→今まで想像できなかった要求→再びおねだり。AIは機能だけでなく、人間の要求生成能力を拡張する可能性がある。
- Forger誕生を契機に既存の共通コンポーネントが結合し、新しい能力が生まれた。小さな成功の増幅は、単なる連鎖から複数の資産の組み合わせへ。
- UIの新しい品質語：「はかなさ」。必要な瞬間に現れ、用が済んだら自然に消える。ただし瞬殺はダメ（笑）。
- 操作体験の核心：**人間に探索の文脈を記憶させるのではなく、UIに探索の文脈を保持させる。** データ構造に人間を合わせるのではなく、データ構造に応じてUIを変える。

## 2. 各アプリ・共通部品の位置付け

- FRB Studio（JSON Object Studio）：データを育てる。JSON/ViewDefで構造化・表示・編集。超わがままサーチの故郷はJSON Studioであり、元々DB非依存。
- FRB Launch：操作をつなぐ。Windows上のPython/PySide6系アプリ。Keyboarder Exの本家＝小型ポップアップを選択行に寄り添わせて空中連鎖展開する操作思想。
- FRB Forger：2026-11-29誕生。DataJSONのViewDefで公開された項目を元JSONに保存する汎用編集環境（Studio Family Generic Editor）。Launchから使う。データを探索・選択し、文書などの成果物に組み立てる方向へ成長。専用機能を増やすより共通部品を強化する。
- Markdown Editor / Table Editor / Layout Core / Document Properties / Data Source / Data Explorer / Keyboarder Ex Web / 超わがままサーチ：共通資産。今回の能力をForger専用に閉じ込めない。
- 超わがままサーチ：検索エンジンは変更ゼロの方針を維持。JSON→SQLite→JSONと再利用。候補UIのみ複数document対応等を強化。
- Keyboarder Ex Web：ファイル選択などリスト探索。
- Keyboarder Ex AirGrid：2026-11-29命名。Keyboarder Exからの正統進化を名前に残す（「歴史を大切にしよう」）。検索可能なグリッドの階層的な空中連鎖展開。JSON専用とは定義しない。将来DB等にも応用候補（未実装）。

## 3. 実装済み：Markdown / Table / Layout の直接編集

合言葉：**普段は文書。触ればエディター。**

- Live Preview／原文切替：Generic Editorの本文枠右上に本アイコンと `</>` アイコン。選択中を強調。本文スクロールで動かない。
- Table Editor：常設操作バー・行列数表示・末尾追加ボタン撤去。右クリック（Shift+F10も）へ操作集約。行追加は左端の行境界、列追加は上端の列境界へのマウス近接→＋。ガイド表示で表・周囲が動かない。空セル最小120×24 CSS px。ロック時編集禁止。ヘッダーの上には行追加しない。
- Rich Table：原文(JSON)を表の位置で編集、切替時の寸法を維持（最小100×52）。Ctrl+Enter／チェック／外側フォーカスで有効な編集確定、Esc／×で取消。不正JSON・表定義は拒否。標準パイプ表は従来方式。ヘッダー選択色は表示のみ、保存書式に混ぜない。
- Box/Row/Column：文章をダブルクリック（またはTab→Enter）で既存compact Markdown Editorをその場で起動。Enter改行、Ctrl+Enter・外側フォーカス・親文書保存で確定、Esc取消。構造タグ・隣接部品は維持。構造そのものは原文で編集。既存のネスト制限維持。
- 前チャット報告：12/12スクリプト・62検証グループPASS。今回のチャットでBox内編集等の実機スクショあり。ただし実機IME等は別途確認。

## 4. データ探索：責務分離（絶対に逆戻りしないこと）

最大の指摘：**JSONを特定する行為と、JSONの中を掘る行為は別責務。**

```yaml
---
title: FRB Keyboarder Ex AirGrid
datasource: json_explorer_sample_data.json
---
```

- プロパティの `datasource` で取得元を定義。ここでファイルの選択・変更が必要ならKeyboarder Ex Webを起動。Windows標準ファイルダイアログに戻さない。
- 本文空行で `/` → データソースを探索：既に指定されたJSONを直接解決し、第1階層を即表示。ファイル選択を再要求しない。未指定・不存在・不正・範囲外の場合はエラーとし、別ファイルを勝手に選ばせない。
- 相対パスはForger文書ファイルの親ディレクトリー基準（Python単体実験は登録DBの親）。絶対パスは許可ルート内のみ。同名別ファイルを許容する旧仕様は廃止。
- データ取得は読み取り専用。取得した値・表・JSONコードブロックはスナップショット。元のJSON/SQLiteは書き換えない。本文編集・文書保存はForgerの元DataJSONに対して行う別責務。
- SQLiteの既存取り込みも維持。JSON専用の検索エンジンは作らない。
- 許可ルート：文書フォルダー、Downloads、FRB Studio、Launch/System、User設定。実験ホストは `--json-root` 等。ホスト側セッション認証、正規化、ルート境界、拡張子、サイズ、シンボリックリンク等を確認。任意ファイル読込に緩めない。
- 現在の上限：JSON32MB、検索20,000要素/64項目、表挿入500行/5,000セル、階層一覧は初期500件。上限超過で検索不能の場合は項目探索へフォールバック。JS安全整数範囲を超える数値の精度・JSON原文のバイト完全保持は保証しない。

## 5. Keyboarder Ex AirGrid：操作契約

### 5.1 構造に応じたView

| 到達対象 | 通常の表示・操作 |
|---|---|
| Object | Keyの一覧（Keyboarder Ex式） |
| 検索可能なArray | 即、超わがままサーチ付きグリッド（[0][1]一覧や検索起動ボタンを挟まない） |
| 単一値 | 値の確認・挿入 |
| Array/Objectセル | 件数/項目数＋矢印、選択セルから子階層へ展開 |

Object Arrayの列＝直下キーの和集合。単純値・異種Arrayはvalue列等の既存変換。表示列は全項目、取り込み列チェックは出力のみ制御（混同禁止）。レコード全体への展開も残している。検索条件例 `status=完了`、`approved=true`。1行1列は値、複数は表として挿入。子Arrayでも独立して検索・選択可能。JSON原文挿入も可。ViewDefの列名・順序反映は未対応。

### 5.2 空中戦（最重要UI体験）

本家Keyboarder Exのスクショが基準。単なる独立ウィンドウ化ではない。**コンパクトなポップアップが親の選択行・セルに寄り添って連鎖し、親を残して次の情報が見える。**

- 親一覧の位置・検索条件・選択・ページ・スクロールは維持。親で再検索・選択変更したときは古い子枝を閉じる。
- 子は選択セルを起点に追加表示。クリックまたはTabでセルへ移動→右矢印。←（一覧フォーカス時）/Escで一階層閉じ、親セルにフォーカス復元。検索入力欄の←は文字移動、候補表示中の最初のEscは候補を閉じる。挿入確定で全探索終了。
- ForgerのQtホストでは同一プロファイルの非モーダルQWebEngineView別ウィンドウ（`Tool | FramelessWindowHint`）。OSタイトルバーなし。独立ウィンドウでありながら一つの探索空間として扱う。
- ブラウザ単体は画面内の固定浮動パネル。別ウィンドウ生成不可ならフォールバック。Forger枠内の横スクロールで階層を移動する設計は不可。列数が多い場合のグリッド内部横スクロールは可。
- 第1パネルは `/` メニューの選択項目近く。画面端クランプ。QtでWeb座標がForgerから遠ければForger内カーソルまたは中央で補正。後続のgeometry要求は初回位置を維持しサイズのみ反映。右に入らなければ左側等、収まり切らない場合の重なりは現実的フォールバック。
- 余計な暗転・常設操作UI・タイトルバー・巨大余白は避ける。目標は「ウィンドウ感」ではなく「メニュー感」。

### 5.3 はかなさ（寿命契約）

- マウスで探索してから全探索領域の外へ移動し450ms続けば全消滅。親子間の移動猶予、再進入で取消。本体外側クリックは即時終了。Esc/←は一階層、取り込み確定は全閉鎖。
- 実機で0.1秒程度しか表示されなかった失敗あり。「はかな過ぎる」。Qtフォーカス変化／DOM pointerleaveをユーザー離脱と誤認していた可能性。
- 対策：ネイティブ別ウィンドウはQtのQCursor.pos()を50ms毎に観測し、探索ウィンドウ内で実際に座標が変化した後のみ離脱を認定。新規展開・キー・IME時に判定初期化と1秒保護。静止で勝手に消えない。Qtフォーカス移動だけで閉じる機能は撤去・保留（旧350ms仕様を復活させない）。ブラウザ側は別のpointer監視。自動終了では挿入・保存・強制フォーカス復元しない。
- 450ms等は初期値。Windowsでの最適な体感は今後磨く。キーボード操作やIMEを阻害しないこと。

### 5.4 最終差分：コンパクト化（最新・未実機評価）

- Object一覧：幅300 CSS px、件数に応じ高さ（上限350）。Array：列数に応じ幅310〜650、高さは件数依存（上限480）。Qt・画面による補正あり。1件2列の例は310×244想定。以前の720×550固定巨大パネルから縮小。
- 列幅は先頭100件の文字長・見出しを参考に算定。余白・行高縮小。1ページならページャー非表示、同じ項目名の重複・空ナビ領域除去。背景暗転撤去。
- AirGridの検索候補をインフロー表示。候補がボタンに重なり押せなくなる問題をテストで発見→クリックまで閉じる処理を保留し位置変動対策。SQLiteダイアログは従来表示維持。

## 6. Document Properties Editor（最終差分・スモールスタート）

きっかけ：ユーザーがObsidianのプロパティ編集スクショを提示。「原文でどうにか」ではなく項目名・型・値・追加削除をUIで扱いたい。Forger専用でなくMarkdown Editor共通部品。

- 既存YAML Frontmatter（先頭 `---`）が対象。項目名・値クリックで編集。型選択は文字列・数値・真偽値・文字列リスト。真偽値はチェックボックス、リストはタグの追加（Enter/＋）・削除。
- ＋で項目追加、ホバー/フォーカス時の×で削除。Ctrl+Enter/✓・外側フォーカス・文書保存で確定、Esc/×で取消。UndoはMarkdown Editor履歴。原文編集は残す。
- datasource行の `…` でKeyboarder Ex Webを起動し、許可済みフォルダー内のJSONを選択。ホストが選択IDを再検証しパスを保存。DBパスは文字列で直接編集可。本文側は従来どおり指定済みデータに直接入る。
- 完全なYAMLパーサーではない。単純マッピングのみ。複雑な構造、重複キー、インラインコメント付き項目等は原文へ。対象外の行・本文は保持。勝手に型・意味を変えない。
- 未対応：新規Frontmatter作成、日付型、並べ替え、過去プロパティ名の候補。今回はスモールスタート。必要が生まれるまで追加しない。

## 7. 失敗・違和感の回収ログ（再発防止・記事ネタ）

| 体験した違和感 | 回収した判断 |
|---|---|
| JSONファイルを開くとWindows標準ダイアログ | こここそKeyboarder Ex。ただしファイル特定はプロパティの仕事 |
| Arrayに[0][1]と検索起動ボタン | まず一覧を見たい。直接グリッド展開 |
| 配列セルにJSON文字列 | セル自身から子の一覧へ掘る。件数表示 |
| 子へ移動するたび親一覧消失 | 「ここはどこ？わたしはだぁ～っれ？」。UIが文脈保持 |
| 横スクロール階層案 | 本家の空中戦を継承する。地上戦ではない |
| Limitedと命名案→格下げと誤解（笑） | 正統進化を示すKeyboarder Ex AirGridに決定 |
| 実機で巨大タイトルバー付きウィンドウが乱立 | 空中戦≠ウィンドウを大量に出すこと。フレームレス・小型・寄り添い |
| 自動消滅で0.1秒しか見えない | はかなさと生命維持の両立。実際の離脱を認定 |
| 何度もファイル選択、第1窓が遠い | datasource直接解決・操作位置起点。責務分離 |
| 1～2行なのに巨大なグリッド | 最終差分で内容依存サイズ・余白縮小。実機評価待ち |
| プロパティ編集が原文頼み | Obsidian風の直接UI編集を小さく開始 |

## 8. ソース地図・検証入口

ルート相対。最新版で実際のAPI・実装を読み直してから修正する。

| 場所 | 責務 |
|---|---|
| `FRB_Studio/components/keyboarder_ex_web/airgrid.js` | AirGrid連鎖展開・ウィンドウ/探索セッション管理 |
| `FRB_Studio/components/keyboarder_ex_web/` | 本家Web版の操作・浮動パネル共通部品 |
| `FRB_Studio/components/data_explorer/data_explorer.{js,css}` | 検索グリッド・項目/行選択・取り込み |
| `FRB_Studio/components/data_source/data_source.js` / `local_host.py` | データアダプター・取得ホスト |
| `FRB_Studio/tools/option_settings/json_browse.mjs` / `server.mjs` | Nodeホスト・許可ルート・選択ID・直接パス解決 |
| `FRB_Launch/src/option_settings_window.py` | Qt別窓生成・画面配置・寿命監視。`_open_airgrid_window` / `_poll_airgrid_lifetime` / `_dismiss_airgrid` 等 |
| `FRB_Studio/components/document_properties/document_properties.{js,css}` | Frontmatter解析・UI・保存反映 |
| `FRB_Studio/components/markdown_editor/markdown_editor.js` / `document_commands.js` | Markdown本体・探索コマンド・プロパティ接続 |
| `FRB_Studio/components/slash_menu/slash_menu.js` | `/` コマンドと起動位置 |
| `FRB_Studio/wwwroot/js/ui/studio_smart_search_editor.js` | 共通検索候補UI（ownerDocument等） |
| `FRB_Studio/components/generic_editor/` | Forger等の汎用エディター・DataJSON保存 |

### README（実装判断の記録）

- `FRB_Studio/components/document_properties/README_PROPERTIES_AIRGRID_COMPACT_20261129.md`（最新）
- `FRB_Studio/components/keyboarder_ex_web/README_AIRGRID_20261129.md`（初期仕様→寿命対策→直接探索の追記。後の追記が優先）
- `FRB_Studio/components/markdown_editor/README_JSON_EXPLORER_20261129.md`（初期版。ファイル選択・一階層切替は廃止済み）
- `FRB_Studio/components/markdown_editor/README_INLINE_EDIT_20261129.md`
- `FRB_Launch/README_FORGER_DIALOG_PATH_20261129.md`（より前の共通ダイアログ、Exp、file-select、Keyboarder Ex Web契約。ForgerのGit Commit等既存利用も維持）

### テスト・実機の切り分け

最終差分で前チャット報告の5本PASS（Chromium/Playwright・loopback host・状態遷移）：

- `FRB_Studio/components/markdown_editor/tests/properties_ui_smoke.py`
- 同 `json_explorer_smoke.py` / `data_explorer_smoke.py`
- `FRB_Studio/components/generic_editor/tests/markdown_save_smoke.py`
- `FRB_Launch/tests/airgrid_lifetime_state_smoke.py`

以前の `inline_edit_20261129_smoke.py`、Node `FRB_Studio/tools/option_settings/json_resolve_smoke.mjs` も関連。ブラウザ独立5ウィンドウ、親状態保持、子検索、挿入/Undo、原本不変、既存SQLite10,476行等は前セッションで検証報告あり。軽量AI ZIPにMermaid本体がないため検証対象外。Windows Qt WebEngineはツール環境で実行できていない。実機で旧版のJSON表挿入、空中展開、タイトルバー撤去、直接探索まではスクショ確認済み。最新版の小型化・プロパティ編集・IME・DPI・複数モニター・ドック中の操作・寿命の体感は要確認。

実機確認入口：`FRB_Launch/examples/forge/FRB_Forger_JSON_Explorer.json` をForgerで開く。同じフォルダーの `json_explorer_sample_data.json` が取得元。本文空行 `/`→データソースを探索→`work_items`（直接グリッド）→ `decision_log` セル（子グリッド）→検索・行列選択・挿入。プロパティ側の `datasource` の…は別途ファイル変更。既存DBサンプル `FRB_Forger_DB_Explorer.json` も回帰候補。

## 9. 次のAIへ

- まず最新ソースと最新ユーザー指摘を正とする。最終差分未確認部分を実機PASSと言わない。
- 基本機能は既にある。これからは体験駆動で一つずつ磨く。コンパクトさ・現在地の分かりやすさ・出現位置・はかなさを重視。技術的にできたことと、操作が気持ちいいことは別。
- Forger専用実装や新しい検索エンジンを作らず、既存の共通責務へ還元する。既存のLaunch/Studio/SQLite/Git操作・DataJSON保存を壊さない。
- 修正は最新添付ZIPに基づく差分ZIPを返す。元ファイルの保持、UTF-8可読、テストでExpected/Actual/Diff、Windows未検証事項の明示。判断ログ/README・必要なテストを残す（インシデント本体が無い場合は捏造しない）。
- 未承認の追加機能・大規模設計変更・自動実行を勝手に進めない。ユーザーの次のおねだりを楽しみに待つ（笑）。

**普段は文書。触ればエディター。掘ればデータ探索。離れれば消える。**

