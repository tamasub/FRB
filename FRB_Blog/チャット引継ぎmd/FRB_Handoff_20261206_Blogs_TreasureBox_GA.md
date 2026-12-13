# FRB引継ぎ — FRB Blogs / Treasure Box / GA探索環境

- 作成日：2026-12-06
- 状態：FRB Blogs v0.4の実装確認済み／GA探索環境は設計相談段階
- 復元資料：ユーザーが貼り付けた前チャット最後のAI回答、回収できた過去会話の一部、最新版添付ZIP・SQLite実データ。
- 注意：前チャット全文は回収できていない。本書では実装確認済みの事実、回収した方針、直前の設計案、今回の補足提案を区別する。未承認案を確定仕様へ昇格させない。

## 0. 最重要：次の会話で再開する場所

> GAをデータの正本として扱い、我々はGAから取得したデータを自由に探索するための環境を作りたい。

> ひょっとして我々、GAの閲覧数を取得したいんじゃなくて、GAを超わがままサーチの探索対象にしたいんちゃうかねぇ～～？？（笑）

上記は前チャット最後のAI発言。固定的なブログアクセス解析ダッシュボードを作る方向ではなく、GAの問い合わせ定義から探索対象テーブルを生成し、FRB Treasure Box（宝箱）の既存の探索能力を利用する方向に到達したところでチャットが終了した。次はこの案についてユーザーと意識合わせする。GA実装着手の承認は確認できていない。

## 1. 既存の思想・制約（過去会話から回収）

- 既存能力を別入口向けに再実装しない。**超わがままサーチのコアロジックは唯一実装。**
- FRB Studioは超わがままサーチの故郷。JSON・SQLite等のデータソースを既存能力で扱う方向。
- 宝箱は既存SQLite能力を利用する。SQLite型受け渡しとAirGrid接続の共通化について前チャットで報告あり（宝箱側ソースは今回の添付に含まれず、実装の再確認は未実施）。
- DataとViewの分離を維持する。FRB Blogs固有の取得処理と、汎用探索能力は異なる責務。
- 目的は自由に探索して新しい問いを作れること。最初から固定レポート・グラフ・専用検索画面を大量に作ることではない。

## 2. FRB Blogs 現在地（添付を直接確認）

### 入力資産

- `FRB_Blogs_20261206_181916_964210.zip`：FRB Blogs v0.4、23ファイル（ディレクトリ項目を含むZIPエントリは24）。
- `frb_articles.db`：実データ、15,593,472 bytes、SQLite `PRAGMA quick_check` = `ok`。
- 運用想定パス：`F:\FRB\FRB_Blogs`、DBは `database/frb_articles.db`。
- ZIPにはソース・設定・テスト・README等があり、DB実データは別添。GA取得実装、Treasure Box本体のソースは含まれない。

### 取得済みの記事

| platform | 記事数 | 削除候補 |
|---|---:|---:|
| qiita | 141 | 0 |
| hatena | 33 | 0 |
| note | 6 | 0 |
| zenn | 61 | 0 |
| 合計 | 241 | 0 |

最終取得記録は2026-12-06 17:48〜17:49 JST（DB記録はUTC）。以前の141件という報告は現在の全件数ではない。

### 実装構造

```text
FRB_Blogs/
  config/article_sync.json
  scripts/
    article_sync.py        # 同期・排他・モード・サービスごとの処理
    collector_qiita.py
    collector_hatena.py
    collector_note.py
    collector_zenn.py
    credentials.py
    public_json_http.py
    repository.py          # 記事の差分登録・更新・削除候補・明示reset
    schema.sql
    markdown_exporter.py  # カテゴリー別MD全件出力
    make_chat_zip.py
  tests/                   # 4媒体とreset関連
  sync_full.bat
  sync_daily.bat
  export_only.bat
  reset_hatena.bat
  README.md
```

- Python 3.10以上・標準ライブラリのみ（現行Blogs）。
- Qiita公開記事API、はてなAtomPub、note/Zennの非公式APIで公開記事を収集。日次は各媒体の先頭50件、媒体ごとの初回は全件。全件モードもあり。
- はてな認証は `%USERPROFILE%\.config\hatena\credentials.json`。認証情報はプロジェクト外に保持しZIPに含めない。
- 取得結果の検証後に媒体単位でトランザクション更新。通常の同期では物理削除しない。note/Zennは一覧完全性の保証がないため削除候補判定をしない。
- `category` / `memo` は人間の資産として同期で保持する。本文等は取得元から更新。`content_hash`で変更を判定。
- カテゴリー別Markdownを再生成し、AIへの共有に活用する。HTML原文はMarkdown内HTMLとして保持する。
- 既存の宝箱 `FRB全記事データベース（本文付き）` の `action_rules` に zenn を追加し、`html.preview` を再利用する手順がREADMEに記載されている。設定反映の実機確認は今回未実施。

### DB構造

`articles` 1テーブル。`id INTEGER PRIMARY KEY`、`UNIQUE(platform, article_id)`。

```text
id, platform, article_id, category, title, url,
published_at, updated_at, tags, body, body_format, body_markdown,
content_hash, first_fetched_at, last_fetched_at, last_changed_at,
is_deleted_candidate, deleted_candidate_at, deleted_candidate_reason,
memo, raw_data
```

Zennの `article_id` は数値IDの文字列であり、URLに含まれるslugとは異なる。GAとの記事照合時に同一視しないこと。

### 今回の検証

添付ZIPを一時ディレクトリに展開し `python -m unittest discover -s tests -q` を実行：42件 PASS（失敗なし）。DBは読み取り専用で確認。Windows BAT、実API通信、宝箱との実機接続は再検証していない。ソースとDBは変更していない。

## 3. GA探索環境の構想（前チャット最後の設計案）

### 3.1 正本とライフサイクルを分ける

| 観点 | FRB Blogs | GA探索環境 |
|---|---|---|
| 目的 | 知識資産の蓄積 | データの探索・分析 |
| 正本 | 各ブログサービス（分類・メモはローカルが正本） | Google Analytics |
| ローカルDB | `frb_articles.db` | `ga_workspace.db`（仮名） |
| データ管理 | 永続化 | 分析用作業データ |
| 更新 | INSERT / UPDATE | 取得成功時の全件洗い替え |
| 構造 | 固定 articles | 問い合わせ定義に従う |
| 論理キー | platform + article_id | Dimensionsの組み合わせ（複数プロパティを混在させる場合はproperty_idも） |

GAの過去統計を独自に日次蓄積・履歴管理・差分更新する仕組みは不要という案。必要期間をGAに問い合わせ、できる範囲で細かな粒度の結果を取得し、同じ結果を多面的に探索する。取得失敗時は前回の正常な取得結果を維持する。

### 3.2 責務分離（設計案）

```text
Google Analytics / GA4（統計データの正本）
  ↓ property_id・期間・Dimensions・Metrics
共通GA取得コンポーネント（runReport）
  ↓ 表形式の取得結果
SQLite ga_workspace.db（問い合わせごとの作業テーブル）
  ↓ 既存SQLite接続・既存超わがままサーチ
FRB Treasure Box / AirGrid
  ↓
検索・ソート・集計・比較・記事DBとの紐付け・AI共有
```

前チャット途中では Zenn/Qiita を `property_id` で切り替える共通GA取得、まずJSON結果を取得して後続でSQLite/宝箱接続、という案が出ていた。最後の回答ではSQLiteの作業テーブルまで構想が発展。どこまで実際にGAプロパティの設定や認証が済んでいるかは未回収。具体的なIDは本書に含めない。

### 3.3 問い合わせ定義がテーブル構造を決める

前チャットで示された例（正式スキーマではない）：

```json
{
  "table": "ga_access_detail",
  "dimensions": ["date", "hostName", "pagePath", "country", "deviceCategory"],
  "metrics": ["screenPageViews", "activeUsers", "userEngagementDuration"]
}
```

- Dimensions：指定した粒度を構成する論理キー。
- Metrics：その粒度における数値。
- 期間：問い合わせ条件。各行へ開始日・終了日を重複格納する必要はなく、取得結果全体のメタ情報とする案。`date` をDimensionとして指定した場合は日付列が存在する。
- 定義変更に応じてテーブル構造を変える。GAから返る列を活用する。固定的な統計テーブルの増殖を避ける。
- 複数プロパティを同一テーブルに格納する場合は `property_id` をキーに追加する案。

### 3.4 元チャットの仮データ（実績値ではない）

| 日付 | 記事 | 国 | 端末 | PV | activeUsers | ENG秒 |
|---|---|---|---|---:|---:|---:|
| 12/01 | A | 日本 | PC | 5 | 3 | 320 |
| 12/01 | A | 日本 | Mobile | 3 | 2 | 120 |
| 12/01 | A | 米国 | PC | 2 | 1 | 80 |
| 12/02 | A | 日本 | PC | 8 | 5 | 580 |
| 12/02 | B | 日本 | Mobile | 6 | 4 | 210 |
| 12/02 | B | 米国 | PC | 3 | 2 | 160 |

同一の仮データから、国別（日本22 PV／米国5 PV）、記事別（A18 PV／B9 PV）、端末別（PC18 PV／Mobile9 PV）等を再問い合わせなしで探索する。

ただしGA Data APIの結果はイベント生データではなく指定粒度の集計結果。PVは基本的に合算可能だが、`activeUsers` のようなユニーク人数は単純SUMでは正しい上位粒度の値にならない。必要に応じてGAへ別粒度で問い合わせる。詳細化しすぎるとGA側の集約・省略等により完全な内訳が得られない場合がある。これらは前チャットの注意点。実装にあたりGA公式仕様を改めて確認すること（今回の引継ぎでは外部検証をしていない）。

## 4. 次の設計相談に残す問い（今回の補足・未承認）

重要：以下は失われた会話の決定事項ではなく、再開時の候補。

1. 共通GA取得コンポーネントをどのフォルダー・プロジェクトに配置するか。Blogsの専用処理として閉じ込めない方向を検討する。
2. 取得定義の契約：プロパティ、期間、dimensions、metrics、フィルター、出力テーブル、取得メタ情報の扱い。認証方式・実プロパティID・準備済み手順を確認する。
3. GAの型をSQLiteへ引き渡す契約と、既存宝箱が列追加・削除をどのように認識するか。既存の共通接続を調べる。新しい検索エンジンは作らない。
4. 洗い替えの安全性：ページングを含め全取得結果を検証してからトランザクション内で対象テーブルとメタ情報を切り替える案。途中失敗時は前回結果を保持。正常な0件と失敗を区別する。複数プロパティ時の成功判定範囲は未決。
5. GAの集計可能性：PV等の加算指標と、ユニーク数・率・平均値等を区別し、安易なSUMを防ぐ。GA側データ品質情報も検討する。
6. 記事DB連携：`articles.url` と GAの `hostName` / `pagePath` を使う照合案。プロパティと媒体の対応、URL正規化、記事以外のページ、不一致行の扱いは未決。記事DBにGA指標を永続的に書き込むことは前提としない。

### 最初の小さな成功（提案）

まず1プロパティ・1問い合わせ定義・1作業テーブルで、GA取得→SQLite→宝箱の既存超わがままサーチで探索、という一周を目指す。前チャットでは先にJSONを観測する案もあったので、取得結果の検証を先に置くことは自然。記事結合や専用ダッシュボードは初回の必須要件にしない。

検証候補：取得列・型・行数の一致、全件洗い替え、途中失敗時の前回保持、正常0件、列変更、既存の探索能力の再利用。Windows/実GA検証は別途必要。

## 5. 次のAIへ

- ユーザーに最初から経緯を説明させない。ここまでの情報で続きの設計相談を行う。
- GAを取得すること自体を目的化しない。GAを自由探索の対象にするという発見を中心に据える。
- 既存Blogsの実装にGAが含まれていると誤認しない。宝箱側の実装詳細やGA認証状況を推測で確定しない。
- 未承認の設計案を実装済み・確定済みとして扱わない。追加調査や承認が必要なのは残っている判断だけ。
- 実装に進むときは最新版ソースを確認し、差分ZIPで返す従来の協働方法を尊重する。

