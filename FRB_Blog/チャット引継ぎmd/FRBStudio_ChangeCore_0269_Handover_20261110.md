# FRB Studio Change Core｜新チャット引継ぎ・高密度圧縮版

> **引継ぎ作成：2026-11-10／開発・検証記録の最終日：2026-11-01**  
> **結論：Step 5の共通Change Gate/F12接続は実装・自動テスト完了。Step 4のWindows CLIスモーク16/16 PASS。Step 5のWindows実画面受入、文書単位の完全共通化、Launch接続、node.exe同梱配布は未完了。次はWindows F12実機受入→文書ChangeSetの共通保証経路に進む。**

## 0. 継続する作業の識別子・規約

- **incident_file**：`data/json/01_main/_studio_work_incident_data_v2.json`
- **work_item_id**：`studio_work_0269`
- **phase**：`studio-external-changeset-core-v0_1`
- **件名**：Studio共通Change Core／外部ChangeSet受入とPython連携
- **現ステータス**：`確認中`／`IN_PROGRESS`。実装全体を「完了」にしない。
- **最新Studio全体ZIP（本会話で最後に受領）**：`FRBStudio_App20261101_220836.zip`（**Step 5差分適用前の基準**）。
- **最新差分**：`FRBStudio_0269_Step5_SharedGate_F12_20261101.zip`（上記ZIPに対する変更12ファイル）。
- **実際にユーザー環境でStep 5差分を適用済みかは未報告**。新チャットでは**現時点の最新 `FRBStudio_App*.zip` を添付してもらい、それを正本として差分確認**。過去ZIPを無条件に積み重ねない。
- **foundation_rule_019「GitHub基準ソースとZIP返却契約」**：指定された最新ZIPと必要ならGitHub基準を照合し、改修したファイルだけを差分ZIP返却。raw URL：`https://raw.githubusercontent.com/tamasub/FRB/main/tools/FRBStudio_App/data/json/00_rules/frb_foundation_rules_data_v0_1.json`。
- **constitution_32「構造化記述の原則」**：変更／理由／対象／判断／確認／残課題／リスク／次作業は短いMarkdown見出しと箇条書きで。既存データ不破壊。UTF-8可読JSON（日本語を `\uXXXX` に逃がさない）。
- **基本原則**：CORA（Context／Orientation／Restrictions／Accountability）、Expected＝「責務が成立した世界の記述」、Expected→Actual→Diffで外側から観測。**外からつまめ**（既存F12/画面を壊さず外部入口と共通部品を増設）。「人間の承認対象を差分へ絞る」。

## 1. ゴールと責務分担【合意済み】

- **起点**：Python製FRB LaunchのFilesからファイル／フォルダーをDropし、Launch設定JSONに登録。Studio編集画面を常駐させない。
- **Launch側**：UI操作を解釈し、登録先ページ／親／順序／タイトル／アクションなど**完成レコードと変更要求**を作る。Launchの固有構造を知ってよい。
- **Studio共通Core側**：Dropを知らず、汎用ChangeSet（複数操作・複数レコード）を受理→承認済み定義で検証→Expected→Actual→Diff→競合確認→全件成否で安全に保存→構造化結果を返す。
- **業務非依存**：`page_id=work`、`parent_item_id=folders`などLaunch固有値をCoreにハードコードしない。同じパスの複数登録を勝手に禁止しない。
- **最重要受入**：**Studio画面も外部CLIも「同じ責務・同じ保証」を使う**。同じ判定関数だけを共有しても、要求構築／Expected生成／文書全体の検証・保存が別なら完全共通化とは言わない。
- **v0.1実装境界**：1 ChangeSet＝1 JSON文書、複数 `add`、`position=end`、既存Tree検証。Update／Delete／Move／他位置への追加／複数ファイル原子性は未実装。
- **Python接続**：`subprocess`→`node tools/change_core/cli.mjs`、JSON stdin/stdout、**HTTP/TCP Portなし**。将来、正規 `node.exe` とライセンス同梱で別途Nodeインストール不要を目指す（未実証）。

## 2. 実装と実証の履歴（混同禁止）

| 段階 | 実装・判断 | テスト／受入 | 残った境界 |
|---|---|---|---|
| **Step 1** 調査 | Field Definition / Tree / F12 / NativeShell保存の実体を棚卸し。Nodeから既存JSサービス再利用可能と確認。ChangeSet契約案。 | 既存Node **14/14 PASS** | Core/保存未実装時点の記録 |
| **Step 2** 外部最小Core | 複数Add、ViewDef/Tree、条件付きField Definition、独立Expectedと全体ActualのDiff照合、SHA-256、協調ロック、一時ファイル置換、dry_run/commit CLI。 | Node **25/25 PASS** | Studio画面未接続。Linux検証のみ |
| **Step 3** タイムアウト＋保存 | 約3.9MB・257件のインシデント保存がNativeShell前段`JavaScriptSerializer`約2MB既定上限で応答なし→30秒タイムアウト。大容量コマンドを前段で二重解析せずDispatcherへ。Studio画面の保存CAS、Pythonラッパー、ポータブル準備スクリプト。 | Linux Node **37/37**、Python **2/2**。**ユーザーWindows実機でインシデント編集・保存成功** | UIとCLIの業務検証/Expected生成は別。Node配布未検証 |
| **Step 4** 共通Diff | ブラウザ/Node共有`change_diff.js`。一時JSONだけを使うWindowsスモーク作成。PowerShell 5.1で日本語エラーが文字化け→ProcessStartInfoでUTF-8 stdin/stdout/stderr指定へ修正。 | Linux Node **40/40**、Python **2/2**。**ユーザーWindows実機：サクラエディタ変更後のStudio保存が409 CONFLICT** | この409は**SHA競合**の実証で、OS排他そのものとは別 |
| **Step 4 Windows受入** | CLIスモーク：`dry_run`、複数Add、日本語、古いSHA、協調ロック、OSレベルの排他ハンドル、非協調外部更新、元データ維持、一時ファイル清掃。 | **ユーザー実機16/16 PASS**。最後に`SUCCESS: Windows CLI filesystem smoke 16 assertions passed.` | 電源断耐性・完全レース排除までは証明しない |
| **Step 5** 共通Gate＋F12 | `change_gate.js`をブラウザ/Nodeで共用。Field Definition採否、Expected/Actual一致、F12既存・新規行の反映／不一致ロールバック。既存UIの操作順序維持。 | **Linux Node 45/45、Studio静的630/630、Python2/2 PASS**。F12 VMテスト実施。 | **Step 5 Windows NativeShell/WebView2実画面F12は未受入**。完全な文書単位共通化ではない |

### 2a. Windowsスモークの実際の成功コマンドと結果

```powershell
# Studioルートで実行。テスト対象は自動生成した一時JSONのみ。
powershell -NoProfile -ExecutionPolicy Bypass -File tests/change_core/windows_changeset_smoke.ps1 -NodeExecutable node
```

- ユーザーの実行ログ：`PASS` 16件、`SUCCESS: Windows CLI filesystem smoke 16 assertions passed.`
- 内容：PREVIEW無変更／2 Add一括Commit／行保存／UTF-8往復／古いSHA拒否／競合エラーメッセージ正常解釈／無変更保持／協調ロック／Windows OS排他／非協調編集拒否／後始末。
- **Step 4受入結果をStep 5 F12の実機合格と誤記しない。**

## 3. 現時点のコンポーネントと責務

| ファイル | 責務・現在地 |
|---|---|
| `tools/change_core/change_core.mjs` | NodeのChangeSet適用、複数Add、Expected/Actual。Step 5で共通Gateへ接続 |
| `tools/change_core/cli.mjs` | `--config`指定のNode CLI、stdin/stdout JSON、dry_run/commit |
| `tools/change_core/storage.mjs` | `.studio-changeset.lock`協調ロック、基準SHA再確認、同一ディレクトリ一時ファイル＋sync/rename |
| `tools/change_core/field_validation.mjs` | Nodeから既存Field Definition検証Serviceを再利用。Step 5で共通Gate採否に接続 |
| `wwwroot/js/services/changeset/change_diff.js` | `compareDiff`・`compareExpectedActual`、Node/ブラウザ共有、DOM/IO非依存 |
| `wwwroot/js/services/changeset/change_gate.js` | Step 5新設。`assessFieldValidation`・`assessExpectedActual`・`assessRowCommit`。`ACCEPT`と「Field Definition未宣言の明示SKIPPED」を許容、その他拒否 |
| `wwwroot/js/runtime/detail_save.js` | 既存F12の検証後反映を共通Gateへ。既存行は不一致時復元、新規行は追加撤回。F7/F8・関連Grid・Markdownを維持 |
| `wwwroot/index.html` | 共通Diff→Gate→F12順に読込。Step 5でキャッシュバージョン更新 |
| `wwwroot/js/core/native_host_bridge.js` | Studio UIのGET時SHA保持、POSTで`file.writeTextCas`経由に接続（通常JSON保存） |
| `NativeShell/NativeShellForm.cs` / `NativeCommandDispatcher.cs` | 大容量メッセージ解析の回避、許可パス・CAS・SHA・協調ロック・`File.Replace`。Step 5ではC#未変更 |
| `tools/change_core/python_client.py` | Python subprocessラッパー。Linux結合テスト2/2 PASS |
| `tools/change_core/prepare_portable.ps1` | Node.exe/ライセンスを与えて配布フォルダー組立。Windows実配布は未検証 |
| `tests/change_core/change_core.test.mjs` | CLI、Diff、Gate、F12 VMなどのテスト |
| `tests/change_core/windows_changeset_smoke.ps1` | Windows専用の一時JSON安全テスト（16/16受入済み） |

### 3a. ChangeSet v0.1の基本契約（例）

```json
{
  "schema_version": "studio_changeset_v0_1",
  "request_id": "external-add-001",
  "mode": "dry_run",
  "document_ref": "approved_launch_config",
  "base_sha256": "<元JSONの生バイトSHA-256>",
  "view_def": "launch/frb_launch_maintenance_view_def_v0_1.json",
  "view_id": "items_view",
  "operations": [{
    "operation": "add",
    "section_id": "items",
    "placement": {"group_id":"work", "parent_id":"folders", "position":"end"},
    "records": [{"title":"example.txt", "item_kind":"command"}]
  }]
}
```

- `document_ref`はCLIの信頼済み設定に登録された許可対象の参照名。要求本文の任意絶対パスを無条件に書かない。
- `group_id`／`parent_id`は汎用契約名で、実際のフィールドは`section.tree`定義から解決する。例の値はLaunch専用の**サンプル**。
- 親とグループは既存データに存在する必要がある。既存行を無条件に再採番しない。新規UUIDはExpected/Actual生成の前に確定。
- `mode`は`dry_run`か`commit`。応答は`PREVIEW`／`COMMITTED`／`CONFLICT`／`REJECTED`等と`errors[]`、Expected/Actual/Unexpected Diff。失敗は`saved=false`。
- Field DefinitionがViewDefに未指定なら**`SKIPPED_FIELD_DEFINITION_NOT_DECLARED`**。業務制約がすべて検証された意味ではない。

## 4. 「できていること」と「できていないこと」

### 到達済み【根拠あり】

1. **外部CLI**：単一JSONの複数Add、Expected/Actual照合、不一致・競合・途中失敗時の保存拒否（テスト済み）。
2. **保存保証プロトコル**：UI/CLIでSHA-256競合・協調ロック名・一時ファイル置換の方針を共有。WindowsではStudio正常保存、サクラ更新後の409、CLIスモーク16/16をユーザーが確認。
3. **再利用**：既存`StudioTreeModel`と、Field Definition指定時の既存検証Serviceを利用。DiffとGateはブラウザ/Nodeで同じJSソース。
4. **F12**：Step 5 VM試験では既存行・新規行の正常反映／検証拒否／不一致ロールバック。静的回帰630/630 PASS。
5. **Python**：PythonからNode CLI経由のdry_run/commit/競合応答（Linux 2/2）。Port不要。

### 残課題【未保証／要受入】

1. **Step 5のWindows F12実機受入**：既存行の編集→F12→保存→再読込、新規行、Field Definition違反、関連Grid、Markdown編集、エラー時原本維持。**現時点でユーザー報告なし**。
2. **本丸：文書全体の責務共通化**：UIはF12行単位反映、CLIは文書ChangeSet Add。共通Gateの採否は共有済みだが、UI側のChangeSet要求構築、独立Expected生成、文書全体の制約検証→Commitは**単一実行経路ではない**。
3. **配布**：正規`node.exe`＋ライセンス同梱のWindows実行、企業PCの実行制限・更新／配布テスト未実証。
4. **FRB Launch実接続**：Files Drop→Python完成レコード作成→Node ChangeSet→JSON保存→結果表示は未実装・未受入。直前の会話でLaunchフォルダーツリーの質問があったが、**ユーザーが取り消し、Studio作業の継続を明示**。Launch UI変更へ脱線しない。
5. **原子性の限界**：v0.1は単一JSON文書の一括保存。複数ファイルのトランザクション、電源断・プロセスKill耐性、非協調外部アプリの保存直前割り込みを完全に排除したわけではない。ロック取り残しは実行中プロセスを確認してから扱う。
6. **他の保存経路**：`/api/defs`、`/api/markdown`、VirtualDataの複数POST等まで一括して同じ保証へ移行したわけではない。
7. **契約拡張**：Update/Delete/Move、前／後挿入、複数ファイル原子化、`request_id`の冪等性は先送り。**既存にない禁止制約を追加しない**。

## 5. 次チャットでの作業順序【提案】

1. **正本確認**：最新の`FRBStudio_App*.zip`を添付してもらい、Step 5差分が取り込まれているか、incident `studio_work_0269` の状態・既存テストが変わっていないか確認。
2. **Step 5受入**：Windows実画面F12の確認内容を示し、ユーザー実機結果を受け取る。未確認をPASSとしない。
3. **Step 6の設計と最小実装**：既存UI操作を壊さず、**単一レコード編集要求をChangeSet契約へ翻訳する純粋関数**を境界に置き、F12行単位→文書全体のExpected/Actual検証を段階的に接続。保存経路は既存CASを優先再利用。全画面の一斉置換をしない。
4. **回帰**：Change Core/Tree/Definition/F12 Node・Python・Studio静的テストとWindowsスモークを継続。拒否時に既存データが変わらないことを重視。
5. **インシデントと納品**：`studio_work_0269`に変更理由・対象・判断・テスト・リスク・次作業を簡潔なMarkdownで更新し、**差分ZIPだけを返却**。Windows実機未確認項目を明示。
6. **後段**：Node同梱配布→Launch(Python)実接続。Launch固有レコード生成はLaunch側に残す。

### Step 5のテストコマンド（次回の回帰基準）

```bash
node --test tests/change_core/change_core.test.mjs tests/change_core/native_bridge_cas.test.mjs tests/tree/tree_model.test.cjs tests/definition/cross_field_definition_test.test.mjs tests/qa/studio_ctrl_q_close.test.cjs
node --test tests/qa/static/*.test.mjs
python -m unittest discover -s tests/change_core -p 'test_*.py' -v
```

- 2026-11-01実測：順に **45/45、630/630、2/2 PASS**（Linux）。次回実行結果とは分けて記載。

## 6. 参照資材・移行時に渡すファイル

- **必須**：このMD、**最新版の**`FRBStudio_App*.zip`（次チャットで添付）。
- **直近差分**：`FRBStudio_0269_Step5_SharedGate_F12_20261101.zip`。これ自体はアプリ全体ではない。
- **Step 5の詳細**：`data/markdown/STUDIO_CHANGE_CORE_STEP5_0269.md`（Step 5差分ZIP内にも収録）。
- **Step 4の詳細**：`data/markdown/STUDIO_CHANGE_CORE_STEP4_0269.md`（以前の差分に収録）。
- **Step 3の詳細**：`data/markdown/STUDIO_CHANGE_CORE_STEP3_0269.md`。
- **Step 2の詳細**：`data/markdown/STUDIO_CHANGE_CORE_STEP2_0269.md`。
- **Step 1の詳細**：`data/markdown/STUDIO_CHANGE_CORE_STEP1_0269.md`。
- **別件Launch資材**：`launch_app_20261101_221529.zip`は参考資料。今回のStudio Step 5では変更していない。

## 7. 次チャットに貼る最短の再開指示

> 添付の`FRBStudio_ChangeCore_0269_Handover_20261110.md`を読み、`studio_work_0269`（phase `studio-external-changeset-core-v0_1`）を継続してください。最新`FRBStudio_App*.zip`を正本とし、Step 5の共通Change Gateまで実装済み、Windows CLIスモーク16/16 PASS、Linux Node45/45・Studio静的630/630・Python2/2 PASS。ただし**Step 5 Windows F12実画面受入と文書ChangeSetの完全共通化は未達**。まず差分適用状況を確認し、F12実機受入の整理からStep 6の共通文書保証へ段階的に進めてください。foundation_rule_019／constitution_32厳守。変更ファイルだけの差分ZIPと、インシデント更新・検証結果・未確認事項を返してください。Launch UI作業にはまだ移らないでください。

---

**一行要約**：**「外部ChangeSetの安全保存」と「UI/CLI共通のDiff・受入Gate」は成立。次は“Studio画面も同じ文書ChangeSetで保証する”最後の接続を、安全に、小さく進める。**
