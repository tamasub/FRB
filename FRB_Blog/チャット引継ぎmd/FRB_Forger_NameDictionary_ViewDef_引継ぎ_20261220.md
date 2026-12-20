# FRB / Forger・名前辞書・ViewDef再設計 引継ぎ（高密度版）
基準: 2026-12-20 20時台（JST）。tamasub × GPT師匠 × Muse。新チャットの最優先文脈。本書は設計議論・現在位置の圧縮であり、未承認案を確定仕様や実装済みと扱わない。

## 0. 最初に読む／差分適用状況
- 最新確認済み実機由来ソースZIP: `FRB_Apps_AI_components_20261220_200305_678738.zip`（20:03、Library ID: `libfile_b11e769698c0819180f86719f32f438e`）。Launch・Studio両方、FRB_Assets、26条までのForger憲法、共通名前解決基盤を収録。
- その後にGPTが作成済みの資産差分: `FRB_Assets_diff_20261220_ViewSizeDef.zip`（Library ID: `libfile_cfc75fc30dd881918ddcd99618e7bef8`）。**実機適用はまだ未確認**。次の作業では適用後の最新生成ZIPを優先し、20:03版に無条件で上書きしない。
- 実機:`F:\FRB_Apps\`、`FRB_Launch\FRB_Assets\`。成果は原則 FRB_Apps 直下に展開する変更ファイルのみの差分ZIP。Windowsで動作するかはユーザーが確認。UTF-8で日本語可読、承認は勝手に付けない。承認済み定義の値・ハッシュは不用意に変更しない。インシデント正本が入力にない場合、既存IDを推測して更新しない。
- 関連資料: `FRB_CV_Design_Principles_v0.2.md`（12/13、設計Draft）、`FRB-20261220-作業日報.md`（Muse）、`frb_logos_constitution_data_v0_2.json`、Foundation/Coding Constraints、ChatGPT共有用文脈v1.3。最新版の憲法はソースZIP内 `FRB_Launch/FRB_Assets/_rules_docs/forger_constitution_doc.json`。旧憲法資料より現行を優先する。

## 1. 目的・設計思想（機能追加は目的ではない）
- Forger＝操作可能な文書。Markdown本文・入力/操作コンポーネント・Logos・データ探索/わがままセット等を一つの文書に自然に組み込む。人間もAIも名前付き資産を探し、選択し、組み合わせる。
- 価値の中心は「承認済み資産が自然に蓄積される世界」。コードを減らしType/Defを育てる。名前＝共有済み文脈・体験の参照キー（命名による文脈圧縮の原則）。CORA、Guarantee→Expected→Actual→Diff、承認資産再利用、同じ承認を二度させない、人間判断数最小化、外からつまめ原則。
- 名前辞書は単なる用語説明ではなく、名前の意味を一意に定める意味の正本。名前から表示/項目/制約/操作/保証等の独立資産へ到達できる世界（名前駆動アーキテクチャーは会話上の呼称・正式命名未決）。
- 資産の種類・意味・物理配置・利用実態は異なる責務。アプリは資産の所有者でなく利用者。共有/固有/文書内/実験の置き場所を参照側に強制しない。名前空間＝論理管理領域、ファイルパス＝物理配置。

## 2. Forger憲法・コンポーネント境界
- 現行Forger憲法は概念図＋前文＋26条。第1〜19条: 名前資産優先、CVは名前付き定義参照、Logosは業務意図、CVは実行構造、コンパイラ/IR/保証、名前呼び出しの再現等。
- 20条: 外部依存禁止。コンポーネントはファイル/サービス/保存先/ホスト事情を知らず、必要な解決済み定義をIFで受領。保存はホスト。21条: 単項目チェックは共通ルーチンのみ、取り込み前に完全検査。22条: Validation Typeが正しさを持つ。KEYPRESS段階で受領済み定義により弾く（後になって拒否しない）、プロパティも同様。23条: Property Gridに表示・操作責務を閉じ込め、プロパティ項目定義カタログを管理。24条: 共通資産の場所・解決基盤原則。25条: 通知共通コンポーネントのみ（トースト）。
- 26条: **共通名前資産解決基盤の利用原則**。部品名「共通名前資産解決基盤」、論理部品ID `common_named_asset_resolver`。名前空間、種別、資産ID、参照範囲から対象/解決元を特定。未登録・読込失敗・定義不正・曖昧を区別。承認された探索契約に従う。個別アプリ/コンポーネントによる探索再実装禁止。コンポーネントに基盤そのものを直接呼ばせるのでなくホストが解決しIFで渡す。
- Muse日報の成果: boolean_box toggle/checkbox/radio、number_box 入力時チェック、message_toast、資産承認の操作可能な文書（トグル→資産側approval、内容変化で未承認に戻る）、JSON側 `update_policy` による更新許可、共通 `json_update.py`、文書 `update_history: true` → 保存時に Date/User/Field/Before/After/Note を記録。自動は事実の記録、意味判断・承認は人間。

## 3. 当初のUI要求とViewDef責務（未実装）
- 動機: StudioのようにForgerでコンポーネントをマウスで幅リサイズ、Enterで改行・位置移動、Delete/Backspaceで改行解除等を普通に行いたい。コンポーネント→Markdown文章→コンポーネントの混在。連続するMarkdownをまとめるために**人間がいちいち手動Markdownコンポーネント化するのは嫌**。自然な文章入力と操作可能部品配置を両立させる。
- 今回正規化したいのは「どう見せるか」だけ。項目の入力契約/意味/Validation Type/値/データパス/処理/保存責務をViewDefに混ぜない。
- Field IDをキーに Grid一覧用とEditor用を分けて表示定義を管理。Field Pathはデータバインディングの物理パス、名前空間付きIDとは別。「Field ID=意味を持つ項目名」を基準とする構想。コンポーネントインスタンスや文書レイアウトの識別子も別に扱う必要がある。
- Forgerの文書固有ViewDefは**そのForger文書JSON内が基本**。共通参照先を見て、該当するものがなければ自分のJSON内ViewDef等を使うというtamasub案。どのIDを参照するか、優先順位、明示上書き、局所的なサイズ編集の保存先は次の設計課題。
- 注意: 既存Formatの解決は document→app→common。上記ViewDefの共通参照優先案とは別契約であり、勝手に統一しない。欠落時のみのフォールバックと異常時の拒否を区別する。
- 三層の分離: (1) FieldIDごとの Grid/Editor のサイズ分類 (2) 分類から実寸への名前付きサイズ体系 (3) 分類が未指定のときに属性から標準サイズ分類を算出する基準（**まだ未設計**）。基準で不満なとき個別size指定、さらにForger文書ごとに独自実寸体系を持てる構想。XLは使わずFULL＝全幅。

## 4. 名前辞書 NameDictionary の合意・保留
- 物理配置: `FRB_Launch/FRB_Assets/NameDictionary/`。当初commonフォルダーを作ったが、実際の20:03 ZIPでは person.json と definition_types.json がNameDictionary直下。フォルダー/ファイル名と名前空間は一致必須でない。JSON内のnamespaceが論理上の所属。同一namespaceを複数JSONに分割可、同じ完全修飾名の重複禁止。ファイル分割/改名/移動で論理名を変えない。複数ファイル探索、重複検出、互換処理の実装は未着手。
- 名前辞書の最小情報: namespace、名前/ID、meaning、responsibility、任意note。値/データ型/桁/表示幅/入力制約/操作/保証をここに置かない。どこで使われているかの正本は参照する側。利用一覧は将来検索・自動生成（逆引きインデックス）。noteは現時点の利用例メモなので許容するが、網羅性や名前解決の条件にはしない。
- 初期試作品 person.json は `{"namespace":"common.person","fields":{...}}`、DefTypeおよびサイズ名辞書は `{"namespace":"…","names":{...}}`。fields→namesへの統一は未確定、既存personは未変更。定義資産の種類と項目IDを同じ形にできるか、意識合わせを先に。
- 上位名前空間は統制する必要。現行ソースの既存: studio（Validation Type `studio.string.multi_line`、Format `studio.format.integer` 等）、core（文書情報）、qa（品質軸/リスク等）、relation（関連/承認）、business（顧客/従業員等）、context（文脈）、launch（値語彙）。提案: common（一般概念）、forger、logos等。アプリ名はその資産の定義管理領域/起源であり、利用可能範囲を縛らない。共通領域へ物理移動しても既存ID変更禁止の方向。これらを全部正式な上位リストとして承認したわけではない。
- DefTypeは最上位が必要というユーザー判断。Type/Defの違い: Type＝繰返し使うパターンと承認資産、Def＝Typeを利用した具体的な名前付き定義、CV組合せは別検証。12/13設計書§4.3では Data/Validation/Condition/Expression/Aggregate/Action/Format/Definition を上位候補としたが未決。意味領域と資産種別の軸を混同しない。
- DefType登録14種（20:03実機ZIP）: WhereDef / SearchDef / AggregateDef / ExpressionDef / ActionDef / FormatDef / ParameterDef / GraphDef / SQLDef / ContextDef / LogosDef / FieldDef / ViewDef / ExpectedDef。追加差分で **ViewSizeDef**（15種）。ParameterDefは12/13設計資料で確認・独立実体未確認。ExpectedDefはStudio FieldGroupTypeで使われる（RuleExpectedDef等）。全部をCVに渡せる・承認済みという意味ではない。
- 実例: Logos `container/logos/definitions/work.json` に WhereDef TRUE, ZIPファイル / SearchDef 最新ZIPファイル名 / ExpressionDef RETURN / ActionDef Git.Commit, Git.Push, Git.Status, files, Graph.Display, SQL.Execute / SQLDef SQL.ReadView, SQL.Transform, SQL.Update / GraphDef Graph.Configure。 `container/logos/context/work.json` のContextDef（FRB、FRB_Studio、FRB_Launch、ダウンロード、FRB記事DB 等）。 `components/data_explorer/output_catalog.json` のWhereDef/ExpressionDef（Markdown表、リンク、TSV、記事本文等）。わがままセットのsearch/aggregate/graph/setはUserDataに名前で保存。
- CV関連: 明示Input→CV(Condition,Value)→Output。ConditionはWhereDefのみでなくSearchDefも使う。Value必須、何もしないときRETURN。CVには登録済み定義IDのみ（固定値/任意実行コード直書き不可）。CVは順序、executeDefは接続、executorは能力、Defは意味。関連項目チェックは名前付き条件→CV→Constraint Resolution/IR→検証、単項目は既存Validation Type。

## 5. 試作済みFRB_Assets（実寸定義差分を含む）
20:03 ZIP内の実在構造＋最新差分:
```text
FRB_Launch/FRB_Assets/
  NameDictionary/
    definition_types.json      namespace: DefType ／ names（差分でViewSizeDef追加）
    person.json                namespace: common.person ／ fields
    view_sizes.json            namespace: common.view.size ／ names（新規）
  view_definitions/
    person_view_definitions.json  namespace: common.person ／ fields
    size_definitions.json         namespace: common.view.size（新規）
  dictionary/
  validation_types/
  property_definitions/
  event_definitions/
  exception_definitions/
  interface_contracts/
  guarantees/
  format_definitions/format_def.json  （既存の承認状態・ハッシュ維持）
  format_definitions_approval.json
  _rules_docs/forger_constitution_doc.json
  README.md
```
実際の各ファイルは最新ZIP/差分を正本として確認。

名前辞書 person:
```json
{
  "namespace": "common.person",
  "fields": {
    "address": {
      "meaning": "個人が居住する場所の住所",
      "responsibility": "個人の居住場所を表す"
    }
  }
}
```
表示定義:
```json
{
  "namespace": "common.person",
  "fields": {
    "address": {"grid": {"size": "L"}, "editor": {"size": "FULL"}}
  }
}
```
全9項目（完全名はcommon.person＋末尾）:
| Field ID末尾 | Grid | Editor |
|---|---|---|
|full_name|M|L|
|family_name|S|M|
|given_name|S|M|
|address|L|FULL|
|postal_code|S|S|
|birth_date|S|M|
|age|XS|XS|
|phone_number|M|M|
|email_address|L|L|

サイズ体系（実際の最新差分）:
```json
{
  "namespace": "common.view.size",
  "def_type": "ViewSizeDef",
  "unit": "px",
  "definitions": {
    "standard": {
      "grid": {"XS":60,"S":100,"M":160,"L":280,"FULL":"FULL"},
      "editor": {"XS":80,"S":120,"M":220,"L":360,"FULL":"FULL"}
    }
  }
}
```
論理名 `common.view.size.standard`。FULLは固定数値でなく親の利用可能全幅（Editorでは1行）。仮値、標準算出基準は別。将来的に同じnamespaceにcompact/large等を定義可、現時点では未追加。文書で独自サイズ体系を選択/定義する方式や既定profileの参照構造は未決。
- 差分は4ファイルのみ: NameDictionary/definition_types.json（ViewSizeDef追加、FormatDefの旧ZIPに未収録との備考を20:03収録確認へ更新）、NameDictionary/view_sizes.json、view_definitions/size_definitions.json、README.md。person/人のViewDef/承認済みFormat/憲法を上書きしない。名前重複なし25件・18個の分類→実寸整合確認済み。**実行基盤未接続**。

## 6. 共通名前資産解決基盤（実装済み初期段階）
- 物理コード: `FRB_Studio/wwwroot/js/components/common_named_asset_resolver/`。 `common_named_asset_resolver.js` は共通の純粋探索（globalThis.FRBCommonNamedAssetResolver）、 `asset_sources.json` は論理資産ID→ルート＋相対パス＋旧URL、`asset_sources.mjs` はNodeホスト用読取アダプター。README_JA.mdとテスト有り。
- 論理資産ID: `studio.validation_type.registry` → Studio/data/json/config/validation_type_registry_v0_1.json、`studio.format.registry` → Launch/FRB_Assets/format_definitions/format_def.json（存在しないときのみLaunch/config/format_def.json）、`studio.view_def.defaults` → Launch/config/view_def_defaults.json。URL `/frb-named-assets/<ID>` と旧URLを互換。資産配置の破損/権限エラーは隠さない。
- 注意: `studio.rules.forger_constitution` の旧設定は `FRB_Assets/rules_docs/forger_constitution.json` を参照するが、20:03実体は `_rules_docs/forger_constitution_doc.json`。旧資産は削除済み（Muse日報）。文書参照と旧承認資産の責務を区別し、必要なら契約整理して修正（無断で旧IDを別形式に付け替えない）。
- 吸収済み: 項目定義（common./studio.は共通、裸名は文書内、共通定義未供給はUNRESOLVED_COMMON）、Format（旧短縮名互換、明示・層別既定値・文書→アプリ→共通）、FieldType/FieldGroup/Enumの名前空間探索・旧短縮名／旧相対パスのbasename互換、Validation Type一意探索（FieldContractResolver/SearchCapabilityResolver）、Forger document内view_def_id探索。Nodeホスト・わがままセット・探索ViewDef・Logos Node・ChangeSetの固定資産読取を設定化。FieldType/Group/Enumキャッシュに文書内定義を含め混入防止。
- 要注意: **新設NameDictionary、共通view_definitions、ViewSizeDefは未接続**。現在のFormat等の名前解決ができたことと混同しない。共通項目定義のロード、複数JSONによる名前空間、統一名前辞書の検索/索引・検証、Studio旧Native API、Python単独Logos Consoleの配置読取、資産承認書込先権限解決などは段階移行。
- 初期差分 `FRB_Apps_diff_20261220_Common_Named_Asset_Resolver.zip`。20:03 ZIPに実装確認。新規9件PASS、既存回帰146/160 PASS（失敗14件は元ZIPと同一、欠落テストデータ/古いCSS・静的期待値等）、Windows実画面未確認。当時FRB_Assets未同梱のためFormat/資産承認の全テスト不能だったが、現在はZIPに含まれるため次の検証時に再試験可。
- テスト入口（Studioルート）: `node --test wwwroot/js/components/common_named_asset_resolver/tests/common_named_asset_resolver.test.mjs`。

## 7. ZIP生成修正・検証
- 原因: `FRB_Launch/src/ai_workspace_zip.py` の LAUNCH_DIRS にFRB_Assetsなし。追加した（`make_launch_zip.py` は変更不要）。差分 `FRB_Apps_diff_20261220_AI_ZIP_FRB_Assets.zip`（20:01作成）。20:03版にFRB_Assets収録確認＝修正反映済み。
- Launchの _make_frb_apps_ai_zip.bat で --ai。Studio/Launch両方、元の除外規則維持、空フォルダーだけは収録しない。単体8件、実CLI品質ゲート3件、試作JSONの収録・原本バイト一致/CRC確認。20:03 Windows生成ZIPで確認。
- テスト（Launchルート、PowerShell）: `$env:PYTHONPATH='src'; python -m unittest discover -s tests -p test_ai_workspace_zip.py -v`。資産定義差分は製品コード未変更。次は適用後に最新を再ZIPする。

## 8. 次のチャットで進める順序（案、実装指示ではない）
1. 最新の実機ZIP、ViewSizeDef差分が反映されたか確認。NameDictionaryと共通ViewDefのJSON実例を基準にする。必要ならForger憲法に新しい決定事項を追記するが、未決案を承認済みにしない。
2. 最上位名前空間・DefType・Field ID/Path・資産種別・スコープの関係を意識合わせ。名前辞書のfields/names統一、名前の完全修飾ルール、大文字小文字、区切り、重複/未知名・版管理、複数JSON探索を決める。名前定義と利用一覧を分離。
3. `common_named_asset_resolver` に新しい名前辞書とViewDef/ViewSizeDefの解決契約を付与する設計。ファイル名依存禁止、名前・種別から解決。名前の単位（Field ID）は変えず、定義の存在判定と優先順位を決める。既存Format/FieldType/Validation Type互換を維持。独立した探索ルーチンを増設しない。
4. Grid/Editor既定サイズ分類算出基準（型・桁数・項目属性等）とViewSizeDef実寸解決・文書内独自体系の参照/上書き規則を決める。「size指定なし→標準分類算出」「個別size指定→明示分類」「選択したサイズ体系→実幅」。
5. Forgerコンポーネント混在文章の自然なレイアウト、改行/幅調整/保存再読込を接続。文章を人間に手動グルーピングさせない。ViewDefと値/コンポーネント内部責務の混在を防ぐ。物理パスや検証処理を個別コンポーネントに持たせない。
6. 期待値・Actual・Diffの比較、欠落/破損/重複/優先順位/旧形式/文書別キャッシュ/幅・改行保存のテスト。テストと差分を人間承認につなげる。今ある実資産を先に再利用し、新しいDefや機能は不足分のみ追加。

**合言葉:** 名前を付ける→意味と責務を正規化する→名前で資産を解決する→承認済み資産を自然に蓄積する。名前を管理する前に、名前が所属する世界を管理する。
