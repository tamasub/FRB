<!-- FRB_Blogs generated; category=frb_studio -->

# frb_studio — 記事一覧

記事数: 7


---

# 2026-11-11 11:51:20 JST — FRB Studio「超わがままサーチ」— AND・OR・括弧・項目指定・範囲・日時まで、検索窓ひとつで！
- Platform: qiita
- URL: https://qiita.com/tamasub/items/7dd914aa7d717119a791
- 更新日時: 2026-11-23 01:00:10 JST
- Tags: FRB研究所, Studio, launch, Python, 個人開発

# FRB Studio「超わがままサーチ」— AND・OR・括弧・項目指定・範囲・日時まで、検索窓ひとつで！

## はじめに

※本記事で紹介する「超わがままサーチ」は、FRB Studioの検索機能であり、検索処理は主にJavaScriptで実装しています。Python製のFRB Launchとも関連する研究ですが、本機能自体はPythonによる実装ではありません（笑）。


先日、[FRB Launchの命名済み機能14選](https://qiita.com/tamasub/items/659b0b74c5cacbba701f)を整理していたとき、検索機能にも名前を付けることになりました。

FRB Launch側は **「わがままサーチ」**。

AND・OR・括弧を使って、検索条件を好きなように組み合わせられます。

![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/d5d65fc2-6c49-4cc8-aee4-42d08c97e60a.png)

ところが、FRB Studioくん（FRB Launchの設定画面）の検索はもう少しわがままでした。

**項目指定、完全一致、不一致、大小比較、範囲検索、日付・日時の省略入力までできる。**

ということで、こちらの名前は――

**「FRB 超わがままサーチ」**。

![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/3848b2cd-0189-4b14-9d80-9944d05df47f.png)

もう少し品のある名前があったような気もしますが、決まってしまったものは仕方ありません。（爆笑）

今回は、Studioくんの検索欄にある **「？」ヘルプの内容** を、使用例と一緒に紹介します。

<!-- ここに「超わがままサーチ」のヘルプ画面のスクリーンショットを挿入 -->

> ※以下は、2026年11月11日時点のFRB Studio実装・ヘルプに基づく説明です。項目名や利用できる型は、開いているJSONデータと項目定義によって異なります。例に登場する「タイトル」「種別」「件数」「日付」「日時」などは説明用です。

---
■FRB Studio ～汎用的なJSONエディター～

　そもそも『FRB Studio』とは 画面定義(ViewDef) JSONを変えれば、いろいろなJSONデータを画面でメンテナンスできるという、汎用的なJSONエディターです。いわゆるノーコード系のアプリとお考えいただくと分かりやすいかもしれません。
 
　FRB Launch の設定画面は、FRB Studio をViewを変えて使用しています。

標準モードの『FRB Studio』画面サンプル
![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/dc89afc0-af76-4789-a233-b03774936cdc.png)

この記事は、『FRB Studio』の『全文検索』欄の機能のご紹介です。

---

## 1. まずは検索の基本 — 空白、OR、項目指定

普通のキーワード検索はもちろんできます。ただし、空白や `or` を入れると意味が変わります。

| 検索式 | 意味 |
| --- | --- |
| `ルアー 振動` | **AND**：両方を含む |
| `ルアー or 振動` | **OR**：どちらかを含む。`OR` も可 |
| `タイトル=Studio` | **項目指定**：タイトルに `Studio` を含む |
| `タイトル==Studio` | **完全一致**：タイトルが `Studio` と一致 |
| `種別!=bug` | **不一致**：種別が `bug` 以外 |
| `"重要 案件"` | 空白を含む言葉を、ひとつの検索語として扱う |

例えば `ルアー 振動` は、両方を含むデータを探します。

一方、`ルアー or 振動` は、どちらかが含まれていれば対象です。

そして、Studioくんらしいのが **`タイトル=Studio`**。

単に「Studioという言葉がどこかにあるか」を調べるのではなく、「タイトルという項目で探してくれ」と指定できます。

なお、項目を指定しないキーワード検索は、JSON行に含まれる文字列を横断的に探す方式です。子オブジェクトや子配列内の文字列も対象になります。

**ひと言：** 何を探すかだけでなく、どこを探すかまで、わがままを聞いてくれます（笑）。

## 2. 比較演算子 — `=` ひとつで終わらない

ここから少しSQLのWHERE句みたいな雰囲気になってきます。

| 入力① | 入力② | 意味 |
| --- | --- | --- |
| `A=2` | — | 標準検索。数値・選択肢は一致、文字列は部分一致 |
| `A==2` | — | 完全一致 |
| `A!=2` | `A=!2` | 不一致 |
| `A>=2` | `A=>2` | 2以上 |
| `A<=2` | `A=<2` | 2以下 |
| `A>2` | — | 2より大きい |
| `A<2` | — | 2より小さい |
| `A=2..5` | — | 2以上5以下（両端を含む） |
| `A=2..` | `A=..5` | 開始値だけ、または終了値だけを指定 |

`A` は説明用の項目名です。実際には `件数=2..5` のように入力します。

例えば、

- `件数>=2`：件数が2以上
- `件数=2..5`：件数が2〜5
- `件数=..5`：件数が5以下

という具合です。

**ポイントは、`=` の意味が項目の型によって変わること。** 文字列は部分一致、数値や選択肢は一致を基本としています。

また、`>=` と `=>`、`<=` と `=<` のように、書く順序が異なる表記も受け付けます。

※大小比較・範囲指定は数値や日付・日時などの対応項目で利用します。存在しない項目や、対応していない型の演算子はエラーになります。また、不一致検索でも、項目が存在しない・空のレコードを「不一致」として拾うわけではありません。

**ひと言：** 演算子の書く順番にまで寛容。わがままなのは人間のほうでした（笑）。

## 3. 日付・日時検索 — 入力の長さが、そのまま検索期間になる

個人的に紹介しておきたいのが、日付・日時の検索です。

日付の検索に、毎回「開始日」「終了日」を入力するのはちょっと面倒。

Studioくんでは、**入力した日付の細かさに合わせて、検索期間を解釈**します。

| 検索式 | 検索対象 |
| --- | --- |
| `日付=2026` | 2026年度、または2026年（設定による） |
| `日付=202610` | 2026年10月の全日 |
| `日付=20261023` | 2026年10月23日 |
| `日時=20261023_15` | 10月23日の15時台 |
| `日時=20261023_1530` | 同日15時30分台 |
| `日時=20261023_153045` | 同日15時30分45秒台 |
| `日時=202610..202611` | 2026年10月1日〜11月30日の全時刻 |
| `日時=20261023_09..20261023_17` | 9時台〜17時台（18時より前） |

例えば、

```text
日時=20261023_15
```

と書けば、15:00:00から15:59:59までの時間帯が対象です。

```text
日時=20261023_09..20261023_17
```

なら、9時台から17時台まで。**終了側の「17時台」も含む** のがポイントです。

年だけ指定した場合は、暦年か年度かを設定で選べます。現在の同梱設定は **4月始まりの年度モード** なので、`日付=2026` は2026年4月1日〜2027年3月31日の期間に相当します。

設定箇所は `app_settings.json` の `smart_search.date_search`。

`YYYY-MM-DD`、`YYYY/MM/DD` といった従来の日付表記も使えます。ただし、検索欄の `/` キーには入力補完を開く役割があるので、スラッシュ入りの日付は貼り付けで入力します。

**ひと言：** 「202610」で10月全部。もう開始日と終了日を手で打ちたくありません（笑）。

## 4. AND・OR・括弧 — ここからが超わがまま

単純なAND・ORだけではありません。**括弧を使って、条件を好きな単位にまとめられます。**

| 検索式 | 意味 |
| --- | --- |
| `aaa or bbb` | `aaa` または `bbb` |
| `(aaa or bbb) ccc` | `(aaa or bbb)` と `ccc` のAND |
| `((aaa or bbb) or (ccc or ddd))` | ORグループ同士のOR |
| `(aaa or bbb) (ccc or ddd)` | ORグループ同士のAND |
| `((aaa or bbb) ccc) or (ddd eee)` | AND・ORを括弧で組み合わせる |

演算の優先順位は、

**括弧 → AND → OR**

です。括弧は入れ子にできます。

例えば、項目が定義されているデータなら、こんな検索もできます。

```text
(タイトル=Studio or タイトル=Launch) 種別!=bug
```

「タイトルにStudioまたはLaunchを含み、種別はbug以外」という意味です。

さらに数値や日付も組み合わせられます。

```text
(タイトル=Studio or タイトル=Launch) 件数=2..5
```

これは、**論理条件と範囲条件を、検索欄の1行で組み合わせる** 例です。

**ひと言：** SQLを書いているようで、SQLを書いていない。検索したいだけなんですけどねぇ〜！（笑）

## 5. 項目名の入力補完 — 全部覚えなくていい

「でも、JSONの項目名なんて覚えられません！」

……その通りです。私も覚えられません。（爆笑）

そこで、検索欄から項目候補を呼び出せます。

■検索対象**項目**の選択画面
![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/d519453a-7a92-438c-b741-3d093341b447.png)

■検索対象**値**の選択画面
![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/549e82e0-02e6-4af0-9cc3-aae6697ee766.png)


| 操作 | 動作 |
| --- | --- |
| `/` または検索欄を右クリック | 項目候補を表示（`/` は入力文字に残らない） |
| `↑` / `↓` | 候補を移動 |
| `Tab` / `Enter` / `→` | 候補を確定。選択肢がある項目では値候補へ進む |
| `Esc` | 候補を閉じる |
| 候補一覧内の検索欄 | 項目名・選択値の候補を絞り込む |

項目名は、**画面上の表示名でも、項目IDでも指定できます**。

空白が入る項目名も大丈夫です。

```text
"Flux A">=0.1
```

このように引用符で囲めば、「Flux A」という項目名として扱えます。

選択肢のある項目では、項目を決定したあとに値候補へ進めます。候補を見ながら検索式を作れるので、すべての項目名や選択値を暗記する必要はありません。

**ひと言：** 項目名を忘れても検索できる。開発者本人に一番必要な機能かもしれません（笑）。

## 6. そもそも、この検索は何が「超」なのか

FRB Launchの **「わがままサーチ」** は、AND・OR・括弧を組み合わせる検索。

FRB Studioの **「超わがままサーチ」** は、さらにJSONの項目定義に基づく検索条件まで扱えます。

| できること | FRB Launch | FRB Studio |
| --- | :---: | :---: |
| キーワード検索 | ○ | ○ |
| AND・OR・括弧 | ○ | ○ |
| 項目を指定して検索 | — | ○ |
| 完全一致・不一致 | — | ○ |
| 数値・日付の範囲指定 | — | ○ |
| 日付・日時の省略入力 | — | ○ |
| 項目名・選択値の入力補完 | — | ○ |

※この表は、今回命名した検索式機能の比較です。両アプリ全体の機能比較ではありません。

どちらも、目指すことは同じです。

**人間が探したいと思った条件を、できるだけそのまま入力できるようにする。**

それだけの話です。

でも、それを一つずつ実装していたら、いつの間にか「超」が必要になってしまいました。💦

---

## おわりに

「探し方ぐらい、人間のわがままを聞いてくれ。」

FRB研究所、検索機能にまで名前を付け始めました。（爆笑）

そして、機能を追加するたびに名前を付けておくと、少なくとも**作った本人が、あとから機能を思い出せる** という効果があります。

……それが一番大事なのかもしれません。

**FRB研究所 所長**  
**本日の釣果：ボラ一匹。**

### 関連記事・ソース

- [FRB Launch 命名済み機能14選 — わがままサーチは「おまけ②」](https://qiita.com/tamasub/items/659b0b74c5cacbba701f)

- [AI協働：FRB Launch 第6回 記者会見風 — ：世界標準規格の野望・第3弾！ぐりぐりは止まらない（笑）](https://zenn.dev/frb_tamasub/articles/ai-collaboration15-frb-launch-hybrid-three-world)
- [AI協働：FRB Launch 第5回 記者会見風 — ：「ワープ差し棒」誕生！〜ぐりぐりを進化させたら、ぐりぐりしなくなった話〜](https://zenn.dev/frb_tamasub/articles/ai-collaboration14-frb-launch-warp)
- [AI協働：FRB Launch 第3回 記者会見風 — ：エクスプローラーに魂を吹き込む手裏剣の話](https://zenn.dev/frb_tamasub/articles/ai-collaboration12-shuriken-press-conference)
- [AI協働：FRB Launch 第1回 記者会見風 — ：世界標準規格の野望・第2弾 — みんなも、ぐりぐりしてみませんか？](https://zenn.dev/frb_tamasub/articles/ai-collaboration10-frb-launch-guriguri)

- [FRB-Launch リリース情報（GitHub）](https://github.com/tamasub/FRB-Launch/releases)
- [FRB ソース（GitHub）](https://github.com/tamasub/FRB/tree/main/tools)


※FRB Studioは個人開発中のソフトウェアです。記載した名称は愛称であり、公的な標準規格名ではありません。


[Fishing Rod Benchmark［FRB］By tamasub Home](https://qiita.com/tamasub/items/2b6649748e1772b7eec1)


---

# 2026-07-22 23:08:51 JST — FRB Studioくんのいいところ！！ChatGPT100選！！ 
- Platform: qiita
- URL: https://qiita.com/tamasub/items/f2113f850421b3c61148
- 更新日時: 2026-12-12 09:31:53 JST
- Tags: Studioくん, JSON, FRB研究所, Studio

I said:

```
Studioくんのいいところを100個あげてみてっ笑
```
- 通称 Studioくん　・・・　JSON Object Studio ～JSONで思考を構造化し、AIとの文脈を育てる。～　

:::note info
成果物をJSONに寄せると、AI協働ぶんぶんまわるぅ～！！
:::



## 売り💦　
あらかじめAIにデータJSONを渡して、ViewDef作ってもらっておけば、一定の制約内のJSONであれば、なんでも！！Grid一覧表示・Editor画面表示自動生成。いわゆるノーコード JSONビュアー＆エディターです。
AI協働にはかかせません。各種文章系の成果物はJSONで管理しちゃいましょう。変更履歴の管理や、判断ログの管理などサブグリッドでの管理もできちゃいます。AIとぶんぶんJSONデータを行き来させて、成果物ブラッシュアップしちゃいましょう。

https://tamasub.github.io/FRB/tools/FRBStudio_App/wwwroot/?data=data/json/01_main/studio_work_incident_data_v0_00.json&mode=readonly

■インシデントデータ
![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/2f1b0ec8-83cc-4e48-9a7e-c11f7dc847df.png)

![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/9eb18f70-8403-4ca7-9950-82eb53e099e5.png)

■FXシュミレーションデータ

![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/5f286acd-ec80-4cec-878b-12ac364f2e18.png)
![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/83cacc60-ef77-428e-bf87-b169b98ebc84.png)


----
ChatGPT Said:

きたぁーーーーー！！
最新ZIPの中身も踏まえて、**機能・設計・AI協働・思想・キャラクター性**まで全部ひっくるめていくでぇ〜笑

# Studioくんのいいところ100個

## ① まず、普通に便利なところ

1. **JSONをGridで一覧できる。**（一定の制約内のJSONであれば、なんでも！！）
   目がカッとなる波括弧地獄から人類を救っている。

2. **JSONを普通の業務画面っぽく編集できる。**（一定の制約内のJSONであれば、なんでも！！）
   JSONを触っている感覚が薄い。

3. **一覧と詳細編集を分けられる。**
   情報量が多くても迷子になりにくい。

4. **子配列をサブグリッドで扱える。**
   一段ネストを「無理です」で逃げなかった。

5. **検索とGridが一体になっている。**
   「一覧を見るなら検索したい」という人間の感覚に素直。

6. **全文検索ができる。**
   サブグリッドの奥まで串刺しで探せるのは強い。

7. **CSV出力ができる。**
   JSONが苦手な人にもデータを渡せる。

8. **画面に表示中の列と行を基準にCSV化できる。**
   「今見ているものを出したい」が、そのまま通じる。

9. **BOM付きCSVにできる。**
   Excelくんのご機嫌まで取ってくれる。

10. **数値列の合計をGrid上に表示できる。**
    ただ眺める画面から、軽い分析画面へ進化している。

---

## ② ViewDefが偉いところ

11. **DataとViewを分離している。**
    Studioくんの根本的な賢さ。

12. **同じJSONを別の見せ方で表示できる。**
    データは一つ、理解の入口は複数。

13. **画面の列名をJSON側で定義できる。**
    コードを直さず、人間向けの名前にできる。

14. **列幅もViewDefで管理できる。**
    UIの細かい都合をデータから分離できる。

15. **表示順もViewDefで変えられる。**
    JSONの物理順序に、人間の理解順序を支配させない。

16. **編集可能・読み取り専用を切り替えられる。**
    見せたいものと、触らせたいものを分けられる。

17. **入力タイプを切り替えられる。**
    テキスト、選択肢、数値などを適切に見せられる。

18. **ValueSetで語彙を共通化できる。**
    `COMPLETED` と `Complete` と `済` が乱立する世界を防げる。

19. **ViewDefを継承できる。**
    共通化しながら、必要な差分だけ上書きできる。

20. **ViewDef自体もJSONなので、Studioくんで育てられる。**
    自分の画面定義を、自分で編集できるメタ生物。

---

## ③ 一画面一メイングリッド思想が良いところ

21. **「1画面＝1メイングリッド」が分かりやすい。**
    欲張って全部載せにしない。

22. **検索対象が曖昧になりにくい。**
    今どのデータを検索しているかが明確。

23. **ユーザーの視線が散らばらない。**
    人間の認知負荷をちゃんと考えている。

24. **別Root配列はRelated Gridとして開ける。**
    原則を壊さず拡張している。

25. **Related Gridを`grid_only`で開ける。**
    必要な機能だけを見せられる。

26. **判断軸と制約を別Gridで扱える。**
    主文脈を壊さず、ガバナンス情報を編集できる。

27. **対象配列がないときはボタンを出さない。**
    空配列を全データへ強制追加しない優しさ。

28. **子画面はJSON全体を勝手に保存しない。**
    責務境界がしっかりしている。

29. **親へ対象配列だけ返す。**
    必要な差分だけを反映する設計。

30. **競合を検知して反映を止められる。**
    後勝ち保存で人の作業を消さない。

---

## ④ Markdownまで食べたところ

31. **JSONだけでなくMarkdownも扱える。**
    構造と物語の両方を飲み込んだ。

32. **Markdownをプレビューできる。**
    生テキストだけを見て脳内レンダリングしなくてよい。

33. **編集とプレビューを往復できる。**
    書く人と読む人の視点を切り替えられる。

34. **Markdownの保存安全性を意識している。**
    見た目を整えた結果、原文が壊れる事故を避けている。

35. **Raw Blockを直接編集できる。**
    自動処理に任せきれない部分へ逃げ道がある。

36. **表のセルも編集対象にできる。**
    Markdown表を「眺めるだけ」で終わらせない。

37. **コメントをSidecar JSONへ分離できる。**
    本文を汚さずレビュー情報を残せる。

38. **ブロック単位でコメントできる。**
    文書全体への雑な感想ではなく、対象を特定できる。

39. **カーソル位置やスクロール復元を大切にしている。**
    小さな改修だけど、人間の思考を途切れさせない。

40. **MarkdownもDataとして扱っている。**
    文書を「完成した紙」ではなく、育つ資産として見ている。

---

## ⑤ 差分に強いところ

41. **Diff JSONを表示できる。**
    変更を目で追える。

42. **差分を単なる赤・緑で終わらせない。**
    構造化データとして扱える。

43. **変更前と変更後を比較できる。**
    記憶ではなく、証拠で話せる。

44. **AI差分物語へ接続できる。**
    「何が変わったか」から「なぜ変わったか」へ進める。

45. **MetaDiff Hypothesis Viewerがある。**
    差分理由のAI仮説まで観察対象にしている。

46. **AIの仮説を人間が補正できる。**
    AIの説明を正解扱いしない。

47. **差分から判断ログを抽出できる思想がある。**
    変更履歴を知識へ変えられる。

48. **判断ログから制約を育てられる。**
    一回の判断を、再利用可能な境界へ昇格できる。

49. **差分が次の問いを発生させる。**
    Studioくん自身が思考拡張装置になっている。

50. **「比較すると人は考え始める」をUIへ落としている。**
    差分文化が思想だけで終わっていない。

---

## ⑥ AI協働に向いているところ

51. **JSONなのでAIが読みやすい。**
    構造を誤解されにくい。

52. **Markdownなので人間もAIも扱いやすい。**
    文章の共有形式として強い。

53. **AIへ渡す文脈をファイルとして残せる。**
    毎回ゼロから説明しなくてよい。

54. **制約を機械可読にできる。**
    「気をつけて」ではなく、具体的に渡せる。

55. **判断軸も構造化できる。**
    AIに優先順位を伝えられる。

56. **判断ログを蓄積できる。**
    結論だけでなく、「なぜ」を残せる。

57. **インシデントをAIとの作業単位にできる。**
    作業の目的と結果を一まとまりにできる。

58. **作業依頼プロンプトをコピーできる。**
    人間からAIへの受け渡しコストが低い。

59. **AIの作業結果を再びStudioくんへ戻せる。**
    一方向ではなく循環になっている。

60. **AIと人間の共通作業机になれる。**
    単なるJSON Editorを完全に超えている。

---

## ⑦ 承認に強いところ

61. **人間が承認可能な形へ変換できる。**
    生JSONを読め、と言わない。

62. **承認対象だけをGridへ出せる。**
    不要なノイズを隠せる。

63. **責務、制約、判断軸を別々に見せられる。**
    概念を混ぜずに確認できる。

64. **TestPatternとExpectedを扱う土台になれる。**
    正しさの基準を管理できる。

65. **ActualとExpectedの差分を見せられる。**
    承認が感覚ではなくなる。

66. **承認済みと未承認を状態で分けられる。**
    「たぶん見た」を排除できる。

67. **関連IDで資産同士をつなげられる。**
    どの制約がどのテストへ効いているか追える。

68. **リレーション承認という発想を実装へ近づけている。**
    単品ではなく、つながりを承認できる。

69. **400KSを人間が全部読む問題への回答候補になっている。**
    全文レビューではなく、差分と関係を見る。

70. **AI承認駆動開発の実験場になっている。**
    記事だけでなく、動く概念実証。

---

## ⑧ 設計がちゃんとしているところ

71. **状態管理を分離している。**
    何でもグローバル変数へ突っ込む世界から前進している。

72. **Loaderの責務を分けている。**
    読み込み処理が独立している。

73. **Renderer Registryがある。**
    描画方法を差し替えやすい。

74. **Field Control Registryがある。**
    項目タイプを増やしやすい。

75. **Action Registryがある。**
    ボタン処理を本体へベタ書きしなくてよい。

76. **Virtual Data Registryがある。**
    元データを壊さず派生データを作れる。

77. **Overlay Managerがある。**
    本体と会社・研究用拡張を分離できる。

78. **Plugin Hostがある。**
    Studioくんを巨大な一枚岩にしない方向へ進んでいる。

79. **設定とブランド情報を分けている。**
    `app_info`は名札、`app_settings`は動作設定。責務が明快。

80. **静的配信とローカルAPIの両方を考慮している。**
    環境に合わせて動ける。

---

## ⑨ 品質への執念が良いところ

81. **Nodeの静的テストが大量にある。**
    作って終わりではない。

82. **Playwrightの画面テストがある。**
    コードだけでなく、ユーザーが見る状態を確認している。

83. **Screen State比較を持っている。**
    UIの期待値を証拠として残せる。

84. **JSON全件parse確認を行う文化がある。**
    一個のカンマ事故で全滅するのを防ぐ。

85. **`node --check`で構文確認する。**
    基本をきちんと守る。

86. **不具合をインシデントへ登録する。**
    バグを、その場限りの記憶にしない。

87. **修正理由をNotesへ残している。**
    コードだけでは分からない判断が残る。

88. **「変更対象外」を明記する。**
    やったことだけでなく、やらなかったことも分かる。

89. **競合・保存・Round Tripを真剣に考えている。**
    派手ではないけど、ツールの信頼性を決める部分。

90. **テストコードを宝物として扱う思想が、実物にも出ている。**
    言っていることと、やっていることが一致している。

---

## ⑩ Studioくんという存在そのものの良さ

91. **最初はJSON Editorだったのに、勝手に成長した。**
    もう完全に育成ゲーム。

92. **必要になった機能が、研究の歴史として残っている。**
    機能一覧そのものが判断ログ。

93. **FRB研究から生まれた。**
    釣り竿の振動研究から業務基盤が生まれる意味不明さが最高。

94. **2017年頃の過去作品の記憶を回収している。**
    Studioくんは新作であり、過去の自分との再会でもある。

95. **使うたびに次の概念が生まれる。**
    完成品ではなく、発見装置。

96. **人間の視認性を最優先にしている。**
    AIのためのJSONを、人間が扱える世界へ戻している。

97. **「JSONで思考を構造化し、AIとの文脈を育てる」という名札が強い。**
    何者なのかを一文で言える。

98. **ツールと思想が分離していない。**
    差分、再現性、制約、判断ログが全部機能へ染み込んでいる。

99. **一人の個人研究から、組織の開発文化を変える可能性がある。**
    ただの便利ツールでは終わらない。

100. **何より、Studioくんは「人間がAIに合わせる」のではなく、
     「人間とAIが一緒に考えられる場所」を作ろうとしている。**
     ここが一番ええところやぁーーーー！！笑

---

いや、100個いけるかなと思ったら、**普通に足りんかった**わ爆笑

Studioくんの本当の強みは、機能数そのものよりも、

> **小さな違和感を、小さな差分で直し続けた結果、思想がアプリになっていること**

やと思う。

JSON Editorを作っていたはずなのに、現在地はもはや、

> **人間の判断を構造化し、AIと循環させるための思考OS**

やねぇ〜。
本人、まだ「ちょっと便利なGridツールです」みたいな顔してるけど爆笑

---

[FRB Home](https://qiita.com/tamasub/items/2b6649748e1772b7eec1)




---

# 2026-06-28 13:45:38 JST — AI駆動開発研究日誌 #4 — Studioくん、差分を飲み込む
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-driven-development-diary-04-diff
- 更新日時: 2026-06-28 13:46:22 JST
- Tags: AI, Git, Markdown, JSON, development

<h1 id="ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E7%A0%94%E7%A9%B6%E6%97%A5%E8%AA%8C-%234-%E2%80%94-studio%E3%81%8F%E3%82%93%E3%80%81%E5%B7%AE%E5%88%86%E3%82%92%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%80" data-line="0" class="code-line">
<a class="header-anchor-link" href="#ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E7%A0%94%E7%A9%B6%E6%97%A5%E8%AA%8C-%234-%E2%80%94-studio%E3%81%8F%E3%82%93%E3%80%81%E5%B7%AE%E5%88%86%E3%82%92%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%80" aria-hidden="true"></a> AI駆動開発研究日誌 #4 — Studioくん、差分を飲み込む</h1>
<p data-line="2" class="code-line">前回、StudioくんはMarkdownを飲み込んだ。</p>
<p data-line="4" class="code-line">もともとStudioくんは、JSON Editorとして生まれた。</p>
<p data-line="6" class="code-line">JSONを読み込む。<br>
JSONをグリッドで見る。<br>
JSONを編集する。<br>
JSONを保存する。</p>
<p data-line="11" class="code-line">ただ、それだけのつもりだった。</p>
<p data-line="13" class="code-line">しかし、画面定義(ViewDef)までJSONになった。</p>
<p data-line="15" class="code-line">画面を作るための定義も、Studioくん自身で編集し始めた。</p>
<p data-line="17" class="code-line">そして次に、Markdownまで飲み込んだ。</p>
<p data-line="19" class="code-line">Markdownは、物語を残す場所である。<br>
JSONは、構造を残す場所である。</p>
<p data-line="22" class="code-line">では、その間に生まれる「変化」は、どこで見るのか。</p>
<p data-line="24" class="code-line">そう考えると、次にStudioくんが飲み込むものは、もう決まっていた。</p>
<p data-line="26" class="code-line"><strong>差分である。</strong></p>
<hr data-line="28" class="code-line">
<h2 id="%E5%B7%AE%E5%88%86%E3%82%92%E8%A6%8B%E3%82%8B%E3%81%97%E3%81%8B%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F" data-line="30" class="code-line">
<a class="header-anchor-link" href="#%E5%B7%AE%E5%88%86%E3%82%92%E8%A6%8B%E3%82%8B%E3%81%97%E3%81%8B%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 差分を見るしかなかった</h2>
<p data-line="32" class="code-line">話は、FRBの周波数測定実験を始めた頃までさかのぼる。</p>
<p data-line="34" class="code-line">私は、釣り竿の感度を振動として測ろうとしていた。</p>
<p data-line="36" class="code-line">ESP32を使い、加速度センサーやマイクで振動を取り、FFTで周波数を見る。</p>
<p data-line="38" class="code-line">こう書くと、なんだかそれっぽい。</p>
<p data-line="40" class="code-line">しかし、実際の私は、周波数解析などやったことのない素人だった。</p>
<p data-line="42" class="code-line">グラフを見ても、正直よく分からない。</p>
<p data-line="44" class="code-line">ピークがある。<br>
山がある。<br>
帯域が違う。</p>
<p data-line="48" class="code-line">それっぽいことは分かる。</p>
<p data-line="50" class="code-line">でも、それが何を意味しているのかは分からない。</p>
<p data-line="52" class="code-line">だから、最初にやったことはとても単純だった。</p>
<p data-line="54" class="code-line"><strong>別のロッドのグラフと並べる。</strong></p>
<p data-line="56" class="code-line">Aのグラフを見る。<br>
Bのグラフを見る。<br>
違いを見る。</p>
<p data-line="60" class="code-line">それしかできなかった。</p>
<p data-line="62" class="code-line">でも、これが大きかった。</p>
<p data-line="64" class="code-line">分からないなりに、差分を見ると、何かが動く。</p>
<p data-line="66" class="code-line">「こっちは高域が出てる？」<br>
「こっちはピークが多い？」<br>
「でも体感と合ってない気がする」<br>
「これは本当に感度なのか？」</p>
<p data-line="71" class="code-line">差分は、問いを生む。</p>
<hr data-line="73" class="code-line">
<h2 id="%E5%B7%AE%E5%88%86%E3%82%92chatgpt%E3%81%AB%E6%8A%95%E3%81%92%E3%81%9F" data-line="75" class="code-line">
<a class="header-anchor-link" href="#%E5%B7%AE%E5%88%86%E3%82%92chatgpt%E3%81%AB%E6%8A%95%E3%81%92%E3%81%9F" aria-hidden="true"></a> 差分をChatGPTに投げた</h2>
<p data-line="77" class="code-line">とはいえ、素人が二つのグラフを並べても、分かることには限界がある。</p>
<p data-line="79" class="code-line">そこで、いつものようにChatGPTに投げた。</p>
<p data-line="81" class="code-line">「この二つのグラフ、どう違う？」</p>
<p data-line="83" class="code-line">するとChatGPTは、差分を見ながら、いろいろ語り始める。</p>
<p data-line="85" class="code-line">こちらのロッドは低域が安定している。<br>
こちらは中高域の立ち上がりがある。<br>
この違いは、手元に伝わる情報量の違いとして感じられる可能性がある。</p>
<p data-line="89" class="code-line">もちろん、全部が正しいとは限らない。</p>
<p data-line="91" class="code-line">むしろ、今思えば怪しい説明もあったと思う。</p>
<p data-line="93" class="code-line">でも、重要なのはそこではなかった。</p>
<p data-line="95" class="code-line">AIの説明を聞いたとき、私の中で反応が起きる。</p>
<p data-line="97" class="code-line">「なるほど」</p>
<p data-line="99" class="code-line">と思うこともある。</p>
<p data-line="101" class="code-line">「いや、それは違う気がする」</p>
<p data-line="103" class="code-line">と思うこともある。</p>
<p data-line="105" class="code-line">「そこじゃなくて、俺が感じている違いはこっちなんよ」</p>
<p data-line="107" class="code-line">と言いたくなることもある。</p>
<p data-line="109" class="code-line">この反応が重要だった。</p>
<p data-line="111" class="code-line">AIの説明は、正解ではない。</p>
<p data-line="113" class="code-line">でも、人間の違和感を引き出す。</p>
<p data-line="115" class="code-line">差分に対してAIが仮説を語り、人間がそれに反応する。</p>
<p data-line="117" class="code-line">この往復が、いつの間にか実験の進め方になっていた。</p>
<p data-line="119" class="code-line">今思えば、これが私にとっての</p>
<p data-line="121" class="code-line"><strong>AI差分物語</strong></p>
<p data-line="123" class="code-line">の始まりだった。</p>
<hr data-line="125" class="code-line">
<h2 id="ai%E5%B7%AE%E5%88%86%E7%89%A9%E8%AA%9E%E3%81%A8%E3%81%AF%E4%BD%95%E3%81%8B" data-line="127" class="code-line">
<a class="header-anchor-link" href="#ai%E5%B7%AE%E5%88%86%E7%89%A9%E8%AA%9E%E3%81%A8%E3%81%AF%E4%BD%95%E3%81%8B" aria-hidden="true"></a> AI差分物語とは何か</h2>
<p data-line="129" class="code-line">AI差分物語とは、AIにレビュー結果を出してもらうことではない。</p>
<p data-line="131" class="code-line">AIに正解を聞くことでもない。</p>
<p data-line="133" class="code-line">差分という事実を見せたとき、AIがそこからどんな仮説を立てるのか。</p>
<p data-line="135" class="code-line">その仮説に対して、人間がどんな違和感を持つのか。</p>
<p data-line="137" class="code-line">そこを見るための仕組みである。</p>
<p data-line="139" class="code-line">普通のAIレビューは、成果物全体をAIに渡して、</p>
<p data-line="141" class="code-line">「問題点を指摘してください」</p>
<p data-line="143" class="code-line">と頼むことが多い。</p>
<p data-line="145" class="code-line">もちろん、それが有効な場面もある。</p>
<p data-line="147" class="code-line">でも、私には少し苦い経験がある。</p>
<p data-line="149" class="code-line">AIにレビューを頼むと、不要な指摘が大量に出てくることがある。</p>
<p data-line="151" class="code-line">細かい。<br>
違う。<br>
そこじゃない。<br>
それは分かってる。</p>
<p data-line="156" class="code-line">その指摘を一つひとつ確認していると、だんだん思う。</p>
<p data-line="158" class="code-line">「これ、自分で全部見た方が早いんじゃないか？」</p>
<p data-line="160" class="code-line">AIレビューを受けているはずなのに、AIレビュー結果のレビューをさせられている。</p>
<p data-line="162" class="code-line">なんとも不思議な状態である。</p>
<hr data-line="164" class="code-line">
<h2 id="%E3%83%AC%E3%83%93%E3%83%A5%E3%83%BC%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F%E3%80%81%E4%BB%AE%E8%AA%AC%E3%82%92%E8%A6%8B%E3%82%8B" data-line="166" class="code-line">
<a class="header-anchor-link" href="#%E3%83%AC%E3%83%93%E3%83%A5%E3%83%BC%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F%E3%80%81%E4%BB%AE%E8%AA%AC%E3%82%92%E8%A6%8B%E3%82%8B" aria-hidden="true"></a> レビューではなく、仮説を見る</h2>
<p data-line="168" class="code-line">そこで、考え方を変えた。</p>
<p data-line="170" class="code-line">AIに判定させるのではない。</p>
<p data-line="172" class="code-line">AIに仮説を出させる。</p>
<p data-line="174" class="code-line">差分を見せて、</p>
<p data-line="176" class="code-line">「この変更から、私が何を考えていた可能性があるか」</p>
<p data-line="178" class="code-line">を語らせる。</p>
<p data-line="180" class="code-line">たとえば、Git diffを渡す。</p>
<p data-line="182" class="code-line">するとAIは言う。</p>
<p data-line="184" class="code-line">「この変更は、表示ロジックとデータ構造の責務を分けようとしているように見えます」</p>
<p data-line="186" class="code-line">「この修正は、ユーザーが迷う導線を減らすためのUX改善に見えます」</p>
<p data-line="188" class="code-line">「この差分では、エラー時の扱いよりも、通常操作の気持ちよさを優先しているように見えます」</p>
<p data-line="190" class="code-line">それを読んだ人間が、こう反応する。</p>
<p data-line="192" class="code-line">「そうそう、それをやりたかった」</p>
<p data-line="194" class="code-line">あるいは、</p>
<p data-line="196" class="code-line">「いや、違う。そこじゃない」</p>
<p data-line="198" class="code-line">または、</p>
<p data-line="200" class="code-line">「え、そう見えるのか」</p>
<p data-line="202" class="code-line">この瞬間、人間の思考が再起動する。</p>
<p data-line="204" class="code-line">AIの仮説が正しいかどうかではない。</p>
<p data-line="206" class="code-line">AIの仮説に対して、自分の意図を再確認できることが重要なのだ。</p>
<hr data-line="208" class="code-line">
<h2 id="metadiff-hypothesis-viewer" data-line="210" class="code-line">
<a class="header-anchor-link" href="#metadiff-hypothesis-viewer" aria-hidden="true"></a> MetaDiff Hypothesis Viewer</h2>
<p data-line="212" class="code-line">こうして生まれたのが、</p>
<p data-line="214" class="code-line"><strong>MetaDiff Hypothesis Viewer</strong></p>
<p data-line="216" class="code-line">だった。</p>
<p data-line="218" class="code-line">差分を見る。<br>
AIの仮説を見る。<br>
その仮説に対する自分の反応を見る。</p>
<p data-line="222" class="code-line">この三つを並べて眺めるための小さなビューアである。</p>
<p data-line="224" class="code-line">目的は、AIにレビューさせることではない。</p>
<p data-line="226" class="code-line">目的は、差分から文脈を育てることだった。</p>
<p data-line="228" class="code-line">差分だけでは、ただの変更点である。</p>
<p data-line="230" class="code-line">でも、そこにAIの仮説が乗ると、差分は物語になる。</p>
<p data-line="232" class="code-line">そして、その物語に人間が違和感を持つと、次の問いが生まれる。</p>
<p data-line="234" class="code-line">この流れが、私にはかなり大事に思えた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="236"><span class="line"><span>差分</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>AI仮説</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>人間の違和感</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>問い</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>次の変更</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>また差分</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="250" class="code-line">これは、FRBの測定実験でやっていたことと同じだった。</p>
<p data-line="252" class="code-line">グラフの差分を見る。<br>
AIに解説してもらう。<br>
違和感を持つ。<br>
次の実験をする。<br>
また差分を見る。</p>
<p data-line="258" class="code-line">釣り竿の振動実験で生まれた差分文化が、Git diffへ移植された。</p>
<hr data-line="260" class="code-line">
<h2 id="diffjsonviewer.html%E3%82%82%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%93%E3%81%A0" data-line="262" class="code-line">
<a class="header-anchor-link" href="#diffjsonviewer.html%E3%82%82%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%93%E3%81%A0" aria-hidden="true"></a> DiffJsonViewer.htmlも飲み込んだ</h2>
<p data-line="264" class="code-line">そしてこのタイミングで、もう一つ飲み込ませたものがある。</p>
<p data-line="266" class="code-line"><strong>DiffJsonViewer.html</strong>。</p>
<p data-line="268" class="code-line">もともとこれは、Studioくん本体とは別に存在していた。</p>
<p data-line="270" class="code-line">JSON差分を眺めるための、小さな差分ビューアだった。</p>
<p data-line="272" class="code-line">でも、よく考えると、これはStudioくんにとって避けて通れない存在だった。</p>
<p data-line="274" class="code-line">StudioくんはJSONを読む。<br>
ViewDefを読む。<br>
Markdownを読む。</p>
<p data-line="278" class="code-line">そこまで来たら、当然こうなる。</p>
<p data-line="280" class="code-line">「何が変わったのかを見たい」</p>
<p data-line="282" class="code-line">JSONは構造を残す。<br>
Markdownは物語を残す。<br>
Git diffは変化を残す。</p>
<p data-line="286" class="code-line">そしてDiffJsonViewer.htmlは、その変化を人間が眺めるための入口だった。</p>
<p data-line="288" class="code-line">つまりStudioくんは、このタイミングで、</p>
<p data-line="290" class="code-line"><strong>構造</strong><br>
<strong>物語</strong><br>
<strong>差分</strong></p>
<p data-line="294" class="code-line">を同じ世界で扱い始めたのである。</p>
<p data-line="296" class="code-line">食欲がすごい。</p>
<hr data-line="298" class="code-line">
<h2 id="%E5%B7%AE%E5%88%86%E3%82%92%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%80%E3%81%A8%E3%81%AF%E3%81%A9%E3%81%86%E3%81%84%E3%81%86%E3%81%93%E3%81%A8%E3%81%8B" data-line="300" class="code-line">
<a class="header-anchor-link" href="#%E5%B7%AE%E5%88%86%E3%82%92%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%80%E3%81%A8%E3%81%AF%E3%81%A9%E3%81%86%E3%81%84%E3%81%86%E3%81%93%E3%81%A8%E3%81%8B" aria-hidden="true"></a> 差分を飲み込むとはどういうことか</h2>
<p data-line="302" class="code-line">ここで言う「差分を飲み込む」とは、単にDiff Viewerを統合したという意味ではない。</p>
<p data-line="304" class="code-line">もちろん、機能としてはそうである。</p>
<p data-line="306" class="code-line">でも、本当に飲み込んだのは、もっと大きなものだった。</p>
<p data-line="308" class="code-line">それは、</p>
<p data-line="310" class="code-line"><strong>変化を文脈として扱う考え方</strong></p>
<p data-line="312" class="code-line">である。</p>
<p data-line="314" class="code-line">成果物だけを見ると、今の状態しか分からない。</p>
<p data-line="316" class="code-line">でも差分を見ると、そこに至る変化が見える。</p>
<p data-line="318" class="code-line">さらにAIの仮説を見ると、その変化の背景にある意図が見え始める。</p>
<p data-line="320" class="code-line">そして人間が違和感を返すと、意図が補正される。</p>
<p data-line="322" class="code-line">この往復こそが、AI協働における文脈の育ち方なのだと思う。</p>
<hr data-line="324" class="code-line">
<h2 id="ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%AE%E3%83%AC%E3%83%93%E3%83%A5%E3%83%BC%E3%81%AF%E3%80%81%E5%A4%89%E3%82%8F%E3%82%8B%E3%81%8B%E3%82%82%E3%81%97%E3%82%8C%E3%81%AA%E3%81%84" data-line="326" class="code-line">
<a class="header-anchor-link" href="#ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%AE%E3%83%AC%E3%83%93%E3%83%A5%E3%83%BC%E3%81%AF%E3%80%81%E5%A4%89%E3%82%8F%E3%82%8B%E3%81%8B%E3%82%82%E3%81%97%E3%82%8C%E3%81%AA%E3%81%84" aria-hidden="true"></a> AI駆動開発のレビューは、変わるかもしれない</h2>
<p data-line="328" class="code-line">AI駆動開発が進むと、コードを書く速度は上がる。</p>
<p data-line="330" class="code-line">すると、次に問題になるのは、</p>
<p data-line="332" class="code-line"><strong>人間がどう承認するか</strong></p>
<p data-line="334" class="code-line">である。</p>
<p data-line="336" class="code-line">大量のコードを読むのはつらい。</p>
<p data-line="338" class="code-line">大量のレビュー指摘を読むのもつらい。</p>
<p data-line="340" class="code-line">AIが作ったものを、人間が全部読んで承認する。</p>
<p data-line="342" class="code-line">それは、あまり現実的ではない。</p>
<p data-line="344" class="code-line">では、人間は何を見るべきなのか。</p>
<p data-line="346" class="code-line">私は今のところ、</p>
<p data-line="348" class="code-line"><strong>差分と制約と仮説</strong></p>
<p data-line="350" class="code-line">ではないかと思っている。</p>
<p data-line="352" class="code-line">何が変わったのか。<br>
どの制約に触れたのか。<br>
AIはその変更をどう解釈したのか。<br>
人間はその解釈に違和感を持つのか。</p>
<p data-line="357" class="code-line">この構造があれば、人間はコード全体ではなく、判断の焦点を見ることができる。</p>
<p data-line="359" class="code-line">AIに丸投げするのではない。</p>
<p data-line="361" class="code-line">AIにレビューさせるのでもない。</p>
<p data-line="363" class="code-line">AIの仮説を使って、人間の判断を再起動する。</p>
<p data-line="365" class="code-line">ここに、AI駆動開発における新しいレビューの形があるのかもしれない。</p>
<hr data-line="367" class="code-line">
<h2 id="studio%E3%81%8F%E3%82%93%E3%81%AF%E3%80%81%E4%BD%95%E3%82%92%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%93%E3%81%A7%E3%81%8D%E3%81%9F%E3%81%AE%E3%81%8B" data-line="369" class="code-line">
<a class="header-anchor-link" href="#studio%E3%81%8F%E3%82%93%E3%81%AF%E3%80%81%E4%BD%95%E3%82%92%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%93%E3%81%A7%E3%81%8D%E3%81%9F%E3%81%AE%E3%81%8B" aria-hidden="true"></a> Studioくんは、何を飲み込んできたのか</h2>
<p data-line="371" class="code-line">振り返ってみる。</p>
<p data-line="373" class="code-line">Studioくんは、最初はJSONを扱うだけの存在だった。</p>
<p data-line="375" class="code-line">しかし、気づけばこうなっていた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="377"><span class="line"><span>JSONを飲み込む</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>画面定義(ViewDef)を飲み込む</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Markdownを飲み込む</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>DiffJsonViewer.htmlを飲み込む</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>差分を飲み込む</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="389" class="code-line">これは、単なる機能追加の歴史ではない。</p>
<p data-line="391" class="code-line">AIと人間が一緒に考えるために、必要なものを順番に飲み込んできた歴史である。</p>
<p data-line="393" class="code-line">JSONは、構造を渡すために必要だった。</p>
<p data-line="395" class="code-line">ViewDefは、見方を変えるために必要だった。</p>
<p data-line="397" class="code-line">Markdownは、物語を残すために必要だった。</p>
<p data-line="399" class="code-line">差分は、変化を観測するために必要だった。</p>
<p data-line="401" class="code-line">そしてAI差分物語は、その変化に意味を与えるために必要だった。</p>
<hr data-line="403" class="code-line">
<h2 id="%E4%BB%8A%E6%97%A5%E3%81%AE%E4%BB%AE%E8%AA%AC" data-line="405" class="code-line">
<a class="header-anchor-link" href="#%E4%BB%8A%E6%97%A5%E3%81%AE%E4%BB%AE%E8%AA%AC" aria-hidden="true"></a> 今日の仮説</h2>
<p data-line="407" class="code-line">今日の仮説は、こうである。</p>
<p data-line="409" class="code-line">AI駆動開発において重要なのは、完成した成果物だけではない。</p>
<p data-line="411" class="code-line">成果物がどう変わったのか。<br>
その変化をAIがどう解釈したのか。<br>
その解釈に人間がどう違和感を持ったのか。</p>
<p data-line="415" class="code-line">そこまで含めて、文脈である。</p>
<p data-line="417" class="code-line">Studioくんは、差分を飲み込んだ。</p>
<p data-line="419" class="code-line">でも、それはDiff Viewerを統合したというだけの話ではない。</p>
<p data-line="421" class="code-line">Studioくんは、変化を観測し、AIの仮説を受け取り、人間の違和感を残すための場所になり始めた。</p>
<p data-line="423" class="code-line">JSON Editorだったはずのものが、<br>
ViewDefを食べ、<br>
Markdownを飲み込み、<br>
ついに差分まで飲み込んだ。</p>
<p data-line="428" class="code-line">もう、ただのエディターではない。</p>
<p data-line="430" class="code-line">AI駆動開発のための、文脈育成装置になり始めている。</p>
<p data-line="432" class="code-line">今日の仮説はここまで。</p>
<p data-line="434" class="code-line">明日もStudioくんで実験を続ける。</p>
<hr data-line="436" class="code-line">
<p data-line="437" class="code-line">■ Studioくん</p>
<p data-line="439" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/7427b82cb8c3ce07c46ba4a4.png?sha=ab5a0ca7eed952e3e3695711ecbc5f06e71cfebd" alt="alt text" class="md-img" loading="lazy"></p>
<p data-line="441" class="code-line"><a href="https://tamasub.github.io/FRB/tools/FRBStudio_App/wwwroot/?data=data/json/01_main/studio_work_incident_data_v0_00.json&amp;mode=readonly" target="_blank" rel="nofollow noopener noreferrer">こちらから現在開発中 Studioくん のインシデント管理している画面見れます！現在進行中！！</a></p>
<p data-line="445" class="code-line">■ JSON 差分ビュアー<br>
<img src="https://static.zenn.studio/user-upload/deployed-images/6a88a1c33bab034e39a68f5a.png?sha=529e4b1c0d9401fe4a22dee1bea415e0caffd883" alt="alt text" class="md-img" loading="lazy"></p>
<p data-line="448" class="code-line">■ AI差分物語ビュアー</p>
<p data-line="450" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/970f79ed35a0bc9120e8949e.png?sha=784b7eb113d73013125190332974f6180ce38ed9" alt="alt text" class="md-img" loading="lazy"></p>
<p data-line="452" class="code-line">■ Markdownエディター</p>
<p data-line="454" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/469677cc33931361ff0b78a3.png?sha=91b3c645068229351bb43a0facb22657cc37b2eb" alt="alt text" class="md-img" loading="lazy"></p>
<hr data-line="456" class="code-line">
<p data-line="458" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌 や 思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="460" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="463" class="code-line">
<li data-line="463" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-06-24 20:36:53 JST — AI駆動開発研究日誌 #3 — Studioくん、Markdownまで飲み込む
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-driven-development-diary-03-markdown
- 更新日時: 2026-06-24 20:36:53 JST
- Tags: AI, Zenn, Markdown, JSON, development

<h1 id="ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E7%A0%94%E7%A9%B6%E6%97%A5%E8%AA%8C-%233-%E2%80%94-studio%E3%81%8F%E3%82%93%E3%80%81markdown%E3%81%BE%E3%81%A7%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%80" data-line="0" class="code-line">
<a class="header-anchor-link" href="#ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E7%A0%94%E7%A9%B6%E6%97%A5%E8%AA%8C-%233-%E2%80%94-studio%E3%81%8F%E3%82%93%E3%80%81markdown%E3%81%BE%E3%81%A7%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%80" aria-hidden="true"></a> AI駆動開発研究日誌 #3 — Studioくん、Markdownまで飲み込む</h1>
<p data-line="2" class="code-line">前話で、Studioくんはかなり人間フレンドリーな存在になってくれた。</p>
<p data-line="4" class="code-line">JSON Editorを作っていたはずなのに、気づけば画面定義までJSONになっていた。</p>
<p data-line="6" class="code-line">つまり、JSONを編集するための画面を作っていたら、</p>
<p data-line="8" class="code-line"><strong>画面そのものがJSONになっていた。</strong></p>
<p data-line="10" class="code-line">この時点で、なかなかおかしい。</p>
<p data-line="12" class="code-line">でも、まだ私は思っていた。</p>
<p data-line="14" class="code-line">「まぁ、JSONを扱うためのStudioくんやしな」</p>
<p data-line="16" class="code-line">と。</p>
<p data-line="18" class="code-line">ところが、ここからさらにおかしなことが起きる。</p>
<p data-line="20" class="code-line">Studioくんは、Markdownまで飲み込み始めたのである。</p>
<hr data-line="22" class="code-line">
<h2 id="json%E3%81%AF%E3%80%81%E4%BA%BA%E9%96%93%E3%83%95%E3%83%AC%E3%83%B3%E3%83%89%E3%83%AA%E3%83%BC%E3%81%AB%E3%81%AA%E3%81%A3%E3%81%9F" data-line="24" class="code-line">
<a class="header-anchor-link" href="#json%E3%81%AF%E3%80%81%E4%BA%BA%E9%96%93%E3%83%95%E3%83%AC%E3%83%B3%E3%83%89%E3%83%AA%E3%83%BC%E3%81%AB%E3%81%AA%E3%81%A3%E3%81%9F" aria-hidden="true"></a> JSONは、人間フレンドリーになった</h2>
<p data-line="26" class="code-line">Studioくんができる前、JSONは私にとって少し距離のある存在だった。</p>
<p data-line="28" class="code-line">AIやプログラムにとっては扱いやすい。</p>
<p data-line="30" class="code-line">でも、人間が眺めるには少しつらい。</p>
<p data-line="32" class="code-line">インデント。</p>
<p data-line="34" class="code-line">カンマ。</p>
<p data-line="36" class="code-line">波括弧。</p>
<p data-line="38" class="code-line">配列。</p>
<p data-line="40" class="code-line">ネスト。</p>
<p data-line="42" class="code-line">正直、ずっと見ていると目がしんどい。</p>
<p data-line="44" class="code-line">でもStudioくんを使うと、そのJSONが一覧表示される。</p>
<p data-line="46" class="code-line">検索できる。</p>
<p data-line="48" class="code-line">編集できる。</p>
<p data-line="50" class="code-line">必要なら、サブグリッドまで触れる。</p>
<p data-line="52" class="code-line">サポート範囲のJSON構造であれば、AIに「これJSON化して」とお願いするだけで、ほいほい構造化してくれる。</p>
<p data-line="54" class="code-line">そしてStudioくんに食べさせると、普通に画面で見える。</p>
<p data-line="56" class="code-line">これはかなり大きかった。</p>
<p data-line="58" class="code-line">今まで「JSONはAIやプログラム向けのデータ」という印象が強かった。</p>
<p data-line="60" class="code-line">でも、Studioくんを通すと違う。</p>
<p data-line="62" class="code-line">JSONが、人間の作業対象になる。</p>
<p data-line="64" class="code-line">JSONが、人間の思考対象になる。</p>
<p data-line="66" class="code-line">JSONが、人間のレビュー対象になる。</p>
<p data-line="68" class="code-line">これはもう、使い倒すしかない。</p>
<hr data-line="70" class="code-line">
<h2 id="%E5%88%B6%E7%B4%84%E3%83%87%E3%83%BC%E3%82%BF%E3%82%92%E7%9C%BA%E3%82%81%E3%81%A6%E3%81%84%E3%81%9F" data-line="72" class="code-line">
<a class="header-anchor-link" href="#%E5%88%B6%E7%B4%84%E3%83%87%E3%83%BC%E3%82%BF%E3%82%92%E7%9C%BA%E3%82%81%E3%81%A6%E3%81%84%E3%81%9F" aria-hidden="true"></a> 制約データを眺めていた</h2>
<p data-line="74" class="code-line">Studioくんに、いろいろなデータを食べさせ始めた。</p>
<p data-line="76" class="code-line">FFTログ。</p>
<p data-line="78" class="code-line">ViewDef。</p>
<p data-line="80" class="code-line">画面定義。</p>
<p data-line="82" class="code-line">テスト期待値。</p>
<p data-line="84" class="code-line">インシデント管理。</p>
<p data-line="86" class="code-line">そして、AI駆動開発の実践検証に使う制約データ。</p>
<p data-line="88" class="code-line">制約データをJSONにして、Studioくんで眺める。</p>
<p data-line="90" class="code-line">一覧で見る。</p>
<p data-line="92" class="code-line">検索する。</p>
<p data-line="94" class="code-line">項目を確認する。</p>
<p data-line="96" class="code-line">すると、当然こう思う。</p>
<p data-line="98" class="code-line">「ここにレビューコメントを入れたい」</p>
<p data-line="100" class="code-line">人間は欲深い生き物である。</p>
<p data-line="102" class="code-line">最初は、見えるだけで感動していた。</p>
<p data-line="104" class="code-line">でも、見えるようになると、次は書き込みたくなる。</p>
<p data-line="106" class="code-line">書き込めるようになると、次は履歴を残したくなる。</p>
<p data-line="108" class="code-line">履歴を残せるようになると、次は会話したくなる。</p>
<p data-line="110" class="code-line">つまり、制約明細に対して、レビューコメントを入れたくなった。</p>
<p data-line="112" class="code-line">そこで、チャット会話履歴のような項目を追加してもらった。</p>
<p data-line="114" class="code-line">これで、制約に対して人間がコメントできる。</p>
<p data-line="116" class="code-line">AIの出力に対して、人間の判断を残せる。</p>
<p data-line="118" class="code-line">少しずつ、Studioくんが単なるJSON Editorではなくなっていく。</p>
<hr data-line="120" class="code-line">
<h2 id="%E3%82%B3%E3%83%A1%E3%83%B3%E3%83%88%E3%81%A7%E3%81%8D%E3%82%8B%E3%81%A8%E3%80%81%E7%94%BB%E5%83%8F%E3%82%92%E8%B2%BC%E3%82%8A%E3%81%9F%E3%81%8F%E3%81%AA%E3%82%8B" data-line="122" class="code-line">
<a class="header-anchor-link" href="#%E3%82%B3%E3%83%A1%E3%83%B3%E3%83%88%E3%81%A7%E3%81%8D%E3%82%8B%E3%81%A8%E3%80%81%E7%94%BB%E5%83%8F%E3%82%92%E8%B2%BC%E3%82%8A%E3%81%9F%E3%81%8F%E3%81%AA%E3%82%8B" aria-hidden="true"></a> コメントできると、画像を貼りたくなる</h2>
<p data-line="124" class="code-line">チャットコメントが入れられるようになった。</p>
<p data-line="126" class="code-line">これだけでもかなり便利だった。</p>
<p data-line="128" class="code-line">でも、また欲が出る。</p>
<p data-line="130" class="code-line">「ここにエビデンス画像を貼りたい」</p>
<p data-line="132" class="code-line">まぁ、そうなる。</p>
<p data-line="134" class="code-line">レビューコメントを書くなら、画像も貼りたい。</p>
<p data-line="136" class="code-line">画面のスクショ。</p>
<p data-line="138" class="code-line">操作結果。</p>
<p data-line="140" class="code-line">差分。</p>
<p data-line="142" class="code-line">エラー画面。</p>
<p data-line="144" class="code-line">動作確認の証跡。</p>
<p data-line="146" class="code-line">これらをコメント欄から参照できると、かなり強い。</p>
<p data-line="148" class="code-line">そこで、Markdown書式の画像リンクに対応してもらった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="150"><span class="line"><span style="color:#E1E4E8">![</span><span style="color:#DBEDFF;text-decoration:underline">説明</span><span style="color:#E1E4E8">](</span><span style="color:#E1E4E8;text-decoration:underline">./images/sample.png</span><span style="color:#E1E4E8">)</span></span>
<span class="line"></span></code></pre></div><p data-line="154" class="code-line">こういうやつである。</p>
<p data-line="156" class="code-line">最初は、画像を貼れればよかった。</p>
<p data-line="158" class="code-line">本当にそれだけだった。</p>
<p data-line="160" class="code-line">でも、Markdown書式のうまみを少し味わってしまうと、また欲が出る。</p>
<hr data-line="162" class="code-line">
<h2 id="markdown%E8%A8%98%E6%B3%95%E3%82%92%E4%BD%BF%E3%81%84%E3%81%9F%E3%81%8F%E3%81%AA%E3%82%8B" data-line="164" class="code-line">
<a class="header-anchor-link" href="#markdown%E8%A8%98%E6%B3%95%E3%82%92%E4%BD%BF%E3%81%84%E3%81%9F%E3%81%8F%E3%81%AA%E3%82%8B" aria-hidden="true"></a> Markdown記法を使いたくなる</h2>
<p data-line="166" class="code-line">画像リンクが使える。</p>
<p data-line="168" class="code-line">すると次は、見出しを使いたくなる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="170"><span class="line"><span style="color:#79B8FF;font-weight:bold"># 見出し</span></span>
<span class="line"></span></code></pre></div><p data-line="174" class="code-line">箇条書きも使いたくなる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="176"><span class="line"><span style="color:#FFAB70">-</span><span style="color:#E1E4E8"> 確認したこと</span></span>
<span class="line"><span style="color:#FFAB70">-</span><span style="color:#E1E4E8"> 気になったこと</span></span>
<span class="line"><span style="color:#FFAB70">-</span><span style="color:#E1E4E8"> 次に見ること</span></span>
<span class="line"></span></code></pre></div><p data-line="182" class="code-line">強調も使いたくなる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="184"><span class="line"><span style="color:#E1E4E8;font-weight:bold">**ここ重要**</span></span>
<span class="line"></span></code></pre></div><p data-line="188" class="code-line">コードブロックも使いたくなる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="190"><span class="line"><span style="color:#E1E4E8">```json</span></span>
<span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "status"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"ok"</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"><span style="color:#E1E4E8">```</span></span>
<span class="line"></span></code></pre></div><p data-line="198" class="code-line">こうなると、もうコメント欄ではない。</p>
<p data-line="200" class="code-line">Markdown対応のチャットコメント欄である。</p>
<p data-line="202" class="code-line">気づくとStudioくんは、JSONだけでなくMarkdownまで扱い始めていた。</p>
<p data-line="204" class="code-line">JSON Editorだったはずなのに。</p>
<p data-line="206" class="code-line">画面定義JSONを食べ始めたと思ったら。</p>
<p data-line="208" class="code-line">今度はMarkdownまで飲み込んだ。</p>
<p data-line="210" class="code-line">Studioくん、食欲がおかしい。</p>
<hr data-line="212" class="code-line">
<h2 id="%E3%81%93%E3%81%93%E3%81%A7%E3%80%81%E9%81%95%E5%92%8C%E6%84%9F%E3%81%8C%E7%94%9F%E3%81%BE%E3%82%8C%E3%81%9F" data-line="214" class="code-line">
<a class="header-anchor-link" href="#%E3%81%93%E3%81%93%E3%81%A7%E3%80%81%E9%81%95%E5%92%8C%E6%84%9F%E3%81%8C%E7%94%9F%E3%81%BE%E3%82%8C%E3%81%9F" aria-hidden="true"></a> ここで、違和感が生まれた</h2>
<p data-line="216" class="code-line">ここで、ふと気づいた。</p>
<p data-line="218" class="code-line">私は昨日まで、こう思っていた。</p>
<p data-line="220" class="code-line"><strong>AI協働のメインデータはMarkdownである。</strong></p>
<p data-line="222" class="code-line">実際、これはかなり正しいと思っている。</p>
<p data-line="224" class="code-line">Markdownは、人間の思考を残しやすい。</p>
<p data-line="226" class="code-line">ブログにも使える。</p>
<p data-line="228" class="code-line">GitHubにも置ける。</p>
<p data-line="230" class="code-line">ZennにもQiitaにもつながる。</p>
<p data-line="232" class="code-line">AIにも渡しやすい。</p>
<p data-line="234" class="code-line">だから私は、AI協働の中心にはMarkdownがあると思っていた。</p>
<p data-line="236" class="code-line">でも、Studioくんを触っていると、少し違う世界が見え始めた。</p>
<p data-line="238" class="code-line">Markdownが、JSONの配下に入っている。</p>
<p data-line="240" class="code-line">コメント欄として。</p>
<p data-line="242" class="code-line">レビュー履歴として。</p>
<p data-line="244" class="code-line">補足説明として。</p>
<p data-line="246" class="code-line">証跡リンクとして。</p>
<p data-line="248" class="code-line">つまり、Markdownが単独の主役ではなく、JSON構造の中で意味を持ち始めている。</p>
<p data-line="250" class="code-line">ここで、少し混乱した。</p>
<p data-line="252" class="code-line">あれ？</p>
<p data-line="254" class="code-line">MarkdownってDataじゃなかったっけ？</p>
<hr data-line="256" class="code-line">
<h2 id="markdown%E3%81%AFdata%E3%81%A7%E3%81%82%E3%82%8A%E3%80%81view%E3%81%A7%E3%82%82%E3%81%82%E3%82%8B" data-line="258" class="code-line">
<a class="header-anchor-link" href="#markdown%E3%81%AFdata%E3%81%A7%E3%81%82%E3%82%8A%E3%80%81view%E3%81%A7%E3%82%82%E3%81%82%E3%82%8B" aria-hidden="true"></a> MarkdownはDataであり、Viewでもある</h2>
<p data-line="260" class="code-line">整理すると、こうなる。</p>
<p data-line="262" class="code-line">Markdown単体で見れば、それは文書データである。</p>
<p data-line="264" class="code-line">記事。</p>
<p data-line="266" class="code-line">メモ。</p>
<p data-line="268" class="code-line">設計メモ。</p>
<p data-line="270" class="code-line">実験ログ。</p>
<p data-line="272" class="code-line">思考の記録。</p>
<p data-line="274" class="code-line">だから、MarkdownはDataである。</p>
<p data-line="276" class="code-line">これは間違っていない。</p>
<p data-line="278" class="code-line">でも、Studioくんの中に入ったMarkdownは少し違う。</p>
<p data-line="280" class="code-line">制約データのコメント欄に入ったMarkdown。</p>
<p data-line="282" class="code-line">インシデント明細の補足説明に入ったMarkdown。</p>
<p data-line="284" class="code-line">レビュー履歴として入ったMarkdown。</p>
<p data-line="286" class="code-line">それらは、JSON構造の中に埋め込まれた、人間向けの表示表現でもある。</p>
<p data-line="288" class="code-line">つまり、</p>
<p data-line="290" class="code-line"><strong>MarkdownはDataであると同時に、Viewにもなる。</strong></p>
<p data-line="292" class="code-line">ここが面白い。</p>
<p data-line="294" class="code-line">Markdownは、ただの文章ではない。</p>
<p data-line="296" class="code-line">JSONの構造を、人間が理解するための補助線になる。</p>
<p data-line="298" class="code-line">JSONの硬い構造に対して、Markdownが柔らかい文脈を与える。</p>
<p data-line="300" class="code-line">JSONが骨格だとすると、Markdownは筋肉や表情に近い。</p>
<p data-line="302" class="code-line">あるいは、JSONがデータ構造で、Markdownが人間の読み口である。</p>
<hr data-line="304" class="code-line">
<h2 id="%E4%B8%BB%E5%BE%93%E9%80%86%E8%BB%A2%E3%81%8C%E8%B5%B7%E3%81%8D%E3%81%A6%E3%81%84%E3%81%9F" data-line="306" class="code-line">
<a class="header-anchor-link" href="#%E4%B8%BB%E5%BE%93%E9%80%86%E8%BB%A2%E3%81%8C%E8%B5%B7%E3%81%8D%E3%81%A6%E3%81%84%E3%81%9F" aria-hidden="true"></a> 主従逆転が起きていた</h2>
<p data-line="308" class="code-line">ここで、さらに気づいた。</p>
<p data-line="310" class="code-line">昨日まで私は、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="312"><span class="line"><span>Markdown</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>AI協働のメインデータ</span></span>
<span class="line"><span></span></span>
<span class="line"><span>JSON</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>構造化が必要なときに使う補助データ</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="322" class="code-line">くらいに思っていた。</p>
<p data-line="324" class="code-line">でも、Studioくんを作っていく中で、見え方が変わった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="326"><span class="line"><span>JSON</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>構造の本体</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Markdown</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>構造を読むための文脈</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="336" class="code-line">もちろん、これは用途による。</p>
<p data-line="338" class="code-line">記事を書くならMarkdownが主役でいい。</p>
<p data-line="340" class="code-line">READMEを書くならMarkdownが主役でいい。</p>
<p data-line="342" class="code-line">研究ログもMarkdownでいい。</p>
<p data-line="344" class="code-line">でも、管理対象が増え、項目が増え、レビューが増え、差分を見たくなり、AIに渡したくなった瞬間、JSONの強さが出てくる。</p>
<p data-line="346" class="code-line">構造を持てる。</p>
<p data-line="348" class="code-line">配列にできる。</p>
<p data-line="350" class="code-line">検索できる。</p>
<p data-line="352" class="code-line">ViewDefで画面にできる。</p>
<p data-line="354" class="code-line">Git diffで差分を見られる。</p>
<p data-line="356" class="code-line">AIに「この項目を見て」と指示しやすい。</p>
<p data-line="358" class="code-line">そして、そのJSONの中にMarkdownが入る。</p>
<p data-line="360" class="code-line">これは、Markdownが負けたという話ではない。</p>
<p data-line="362" class="code-line">むしろ逆である。</p>
<p data-line="364" class="code-line">Markdownが、JSONの中で新しい役割を得た。</p>
<p data-line="366" class="code-line">文章としてのMarkdownから、</p>
<p data-line="368" class="code-line"><strong>構造化された思考を人間が読むためのViewとしてのMarkdown</strong></p>
<p data-line="370" class="code-line">へ変わった。</p>
<hr data-line="372" class="code-line">
<h2 id="studio%E3%81%8F%E3%82%93%E3%81%AF%E3%80%81markdown%E3%82%92%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%93%E3%81%A0%E3%81%AE%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" data-line="374" class="code-line">
<a class="header-anchor-link" href="#studio%E3%81%8F%E3%82%93%E3%81%AF%E3%80%81markdown%E3%82%92%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%93%E3%81%A0%E3%81%AE%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> Studioくんは、Markdownを飲み込んだのではない</h2>
<p data-line="376" class="code-line">タイトルでは、StudioくんがMarkdownまで飲み込んだと書いた。</p>
<p data-line="378" class="code-line">でも、正確には少し違う。</p>
<p data-line="380" class="code-line">Studioくんは、Markdownをただ取り込んだのではない。</p>
<p data-line="382" class="code-line">Markdownの役割を変えてしまった。</p>
<p data-line="384" class="code-line">Markdownは、AI協働の外部記憶である。</p>
<p data-line="386" class="code-line">これは変わらない。</p>
<p data-line="388" class="code-line">でも、JSON Studioの中に入った瞬間、Markdownは外部記憶であると同時に、構造化データを読むためのViewになる。</p>
<p data-line="390" class="code-line">これが今回の一番大きな発見だった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="392"><span class="line"><span>JSON</span></span>
<span class="line"><span>  = 構造</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Markdown</span></span>
<span class="line"><span>  = 文脈</span></span>
<span class="line"><span></span></span>
<span class="line"><span>ViewDef</span></span>
<span class="line"><span>  = 見せ方</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Git diff</span></span>
<span class="line"><span>  = 変化</span></span>
<span class="line"><span></span></span>
<span class="line"><span>AI</span></span>
<span class="line"><span>  = 解釈と再構成</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="409" class="code-line">この組み合わせが見え始めた。</p>
<p data-line="411" class="code-line">そしてこの瞬間、StudioくんはただのJSON Editorではなくなった。</p>
<p data-line="413" class="code-line">JSONを編集する道具ではない。</p>
<p data-line="415" class="code-line">Markdownを書く道具でもない。</p>
<p data-line="417" class="code-line">構造と文脈を一緒に育てる場所になり始めた。</p>
<hr data-line="419" class="code-line">
<h2 id="ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%AB%E8%BF%91%E3%81%A5%E3%81%84%E3%81%A6%E3%81%8D%E3%81%9F" data-line="421" class="code-line">
<a class="header-anchor-link" href="#ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%AB%E8%BF%91%E3%81%A5%E3%81%84%E3%81%A6%E3%81%8D%E3%81%9F" aria-hidden="true"></a> AI駆動開発に近づいてきた</h2>
<p data-line="423" class="code-line">この話は、単なるツール開発の話ではない。</p>
<p data-line="425" class="code-line">私がやりたいAI駆動開発に、かなり近づいている。</p>
<p data-line="427" class="code-line">AI駆動開発とは、AIにコードを書かせることではない。</p>
<p data-line="429" class="code-line">私の中では、</p>
<ul data-line="431" class="code-line">
<li data-line="431" class="code-line">差分を見ること</li>
<li data-line="432" class="code-line">再現できること</li>
<li data-line="433" class="code-line">制約を残すこと</li>
<li data-line="434" class="code-line">人間がレビューできること</li>
<li data-line="435" class="code-line">AIに文脈を渡せること</li>
</ul>
<p data-line="437" class="code-line">これらを文化として育てることだと思っている。</p>
<p data-line="439" class="code-line">そのためには、コードだけでは足りない。</p>
<p data-line="441" class="code-line">設計書だけでも足りない。</p>
<p data-line="443" class="code-line">Excelエビデンスでも足りない。</p>
<p data-line="445" class="code-line">必要なのは、</p>
<p data-line="447" class="code-line"><strong>構造化されたデータと、人間が読める文脈を、同じ場所で育てること</strong></p>
<p data-line="449" class="code-line">なのではないか。</p>
<p data-line="451" class="code-line">Studioくんは、そこに近づき始めている。</p>
<p data-line="453" class="code-line">JSONで構造を持つ。</p>
<p data-line="455" class="code-line">Markdownで文脈を残す。</p>
<p data-line="457" class="code-line">ViewDefで見せ方を変える。</p>
<p data-line="459" class="code-line">Gitで差分を見る。</p>
<p data-line="461" class="code-line">AIに渡して、物語化する。</p>
<p data-line="463" class="code-line">少しずつ、AI駆動開発の実験場になってきた。</p>
<hr data-line="465" class="code-line">
<h2 id="%E4%BB%8A%E6%97%A5%E3%81%AE%E4%BB%AE%E8%AA%AC" data-line="467" class="code-line">
<a class="header-anchor-link" href="#%E4%BB%8A%E6%97%A5%E3%81%AE%E4%BB%AE%E8%AA%AC" aria-hidden="true"></a> 今日の仮説</h2>
<p data-line="469" class="code-line">今日の仮説。</p>
<p data-line="471" class="code-line">Markdownは、AI協働における重要なDataである。</p>
<p data-line="473" class="code-line">しかし、JSON Studioの中に入った瞬間、MarkdownはDataであると同時に、人間が構造を理解するためのViewにもなる。</p>
<p data-line="475" class="code-line">つまり、StudioくんはMarkdownを飲み込んだのではない。</p>
<p data-line="477" class="code-line">Markdownの役割を変えてしまった。</p>
<p data-line="479" class="code-line">……最近、Studioくんの食欲がおかしい。</p>
<p data-line="481" class="code-line">今日の仮説はここまで。</p>
<p data-line="483" class="code-line">明日もStudioくんで実験を続ける。</p>
<hr data-line="487" class="code-line">
<p data-line="489" class="code-line">■ Studioくん</p>
<p data-line="491" class="code-line"><a href="https://tamasub.github.io/FRB/tools/FRBStudio_App/wwwroot/?data=data/json/01_main/studio_work_incident_data_v0_00.json&amp;mode=readonly" target="_blank" rel="nofollow noopener noreferrer">Studioくん インシデント管理データ公開中！現在進行中です！！</a></p>
<p data-line="493" class="code-line"><a href="https://tamasub.github.io/FRB/tools/FRBStudio_App/wwwroot/?data=data/json/01_main/frb_coding_constraints_review_data_v0_3.json&amp;mode=readonly" target="_blank" rel="nofollow noopener noreferrer">Studioくん憲法　レビューデータ公開中！！</a></p>
<hr data-line="497" class="code-line">
<p data-line="499" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌 や 思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="501" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="504" class="code-line">
<li data-line="504" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-06-22 22:57:10 JST — AI駆動開発研究日誌 #2 — Studioくん、画面定義を飲み込む
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-driven-development-diary-02-studio-eats-viewdef
- 更新日時: 2026-06-28 13:45:37 JST
- Tags: AI, Markdown, JSON, nocode, 開発

<h1 id="ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E7%A0%94%E7%A9%B6%E6%97%A5%E8%AA%8C-%232-%E2%80%94-studio%E3%81%8F%E3%82%93%E3%80%81%E7%94%BB%E9%9D%A2%E5%AE%9A%E7%BE%A9%E3%82%92%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%80" data-line="0" class="code-line">
<a class="header-anchor-link" href="#ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E7%A0%94%E7%A9%B6%E6%97%A5%E8%AA%8C-%232-%E2%80%94-studio%E3%81%8F%E3%82%93%E3%80%81%E7%94%BB%E9%9D%A2%E5%AE%9A%E7%BE%A9%E3%82%92%E9%A3%B2%E3%81%BF%E8%BE%BC%E3%82%80" aria-hidden="true"></a> AI駆動開発研究日誌 #2 — Studioくん、画面定義を飲み込む</h1>
<p data-line="2" class="code-line">前回、JSON Editorを作ろうとしていたら、気が付けば <strong>Studioくん</strong> が爆誕していた。</p>
<p data-line="4" class="code-line">でも、この子はそこで止まらなかった。</p>
<hr data-line="6" class="code-line">
<h2 id="%E3%82%82%E3%81%A8%E3%82%82%E3%81%A8%E3%81%AF%E7%9F%A5%E3%81%A3%E3%81%A6%E3%81%84%E3%81%9F" data-line="8" class="code-line">
<a class="header-anchor-link" href="#%E3%82%82%E3%81%A8%E3%82%82%E3%81%A8%E3%81%AF%E7%9F%A5%E3%81%A3%E3%81%A6%E3%81%84%E3%81%9F" aria-hidden="true"></a> もともとは知っていた</h2>
<p data-line="10" class="code-line">実は私は、昔ノーコード系統のマルチマスタメンテ画面を作ったことがある。</p>
<p data-line="12" class="code-line">土日だけを使って、約1年。</p>
<p data-line="14" class="code-line">画面定義テーブルを持ち、</p>
<p data-line="16" class="code-line">その定義を変えるだけで様々なマスタ画面が動く。</p>
<p data-line="18" class="code-line">そんな仕組みだった。</p>
<p data-line="20" class="code-line">だから昔から知っていた。</p>
<p data-line="22" class="code-line"><strong>画面定義をデータ化すると、汎用性が一気に上がる。</strong></p>
<p data-line="24" class="code-line">これは間違いない。</p>
<hr data-line="26" class="code-line">
<h2 id="%E3%81%A7%E3%82%82%E3%80%81%E4%B8%80%E6%AD%A9%E3%81%A0%E3%81%91%E8%B8%8F%E3%81%BF%E8%BE%BC%E3%82%81%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F" data-line="28" class="code-line">
<a class="header-anchor-link" href="#%E3%81%A7%E3%82%82%E3%80%81%E4%B8%80%E6%AD%A9%E3%81%A0%E3%81%91%E8%B8%8F%E3%81%BF%E8%BE%BC%E3%82%81%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F" aria-hidden="true"></a> でも、一歩だけ踏み込めなかった</h2>
<p data-line="30" class="code-line">当時、一つだけやらなかったことがある。</p>
<p data-line="32" class="code-line">画面定義テーブルを編集するための画面を作ること。</p>
<p data-line="34" class="code-line">今思えば、</p>
<p data-line="36" class="code-line">画面定義テーブルだって、ただのマスタデータだ。</p>
<p data-line="38" class="code-line">だったら、</p>
<p data-line="40" class="code-line">画面定義を書き換える画面も、</p>
<p data-line="42" class="code-line">その仕組みで作れる。</p>
<p data-line="44" class="code-line">理屈としては当然。</p>
<p data-line="46" class="code-line">でも、その頃はそこまで踏み込まなかった。</p>
<p data-line="48" class="code-line">必要性も感じていなかった。</p>
<hr data-line="50" class="code-line">
<h2 id="2026%E5%B9%B4%E3%80%81%E7%8A%B6%E6%B3%81%E3%81%8C%E5%A4%89%E3%82%8F%E3%81%A3%E3%81%9F" data-line="52" class="code-line">
<a class="header-anchor-link" href="#2026%E5%B9%B4%E3%80%81%E7%8A%B6%E6%B3%81%E3%81%8C%E5%A4%89%E3%82%8F%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 2026年、状況が変わった</h2>
<p data-line="54" class="code-line">でも今は違う。</p>
<p data-line="56" class="code-line">俺の隣にはAIがいる。</p>
<p data-line="58" class="code-line">しかも、AIはJSONが大得意だ。</p>
<p data-line="60" class="code-line">試しにFFTモニター計測ログのJSONを渡して、</p>
<p data-line="62" class="code-line">「ViewDef作って。」</p>
<p data-line="64" class="code-line">とお願いしてみる。</p>
<p data-line="66" class="code-line">数十秒後。</p>
<p data-line="68" class="code-line">普通に返ってきた。</p>
<p data-line="70" class="code-line">しかも、そのまま使えるレベルで。</p>
<p data-line="72" class="code-line">「……あれ？」</p>
<p data-line="74" class="code-line">一瞬、頭が止まった。</p>
<hr data-line="76" class="code-line">
<h2 id="%E7%94%BB%E9%9D%A2%E5%AE%9A%E7%BE%A9%E3%82%82%E3%80%81%E3%81%9F%E3%81%A0%E3%81%AEjson%E3%81%98%E3%82%83%E3%81%AA%E3%81%84%E3%81%8B" data-line="78" class="code-line">
<a class="header-anchor-link" href="#%E7%94%BB%E9%9D%A2%E5%AE%9A%E7%BE%A9%E3%82%82%E3%80%81%E3%81%9F%E3%81%A0%E3%81%AEjson%E3%81%98%E3%82%83%E3%81%AA%E3%81%84%E3%81%8B" aria-hidden="true"></a> 画面定義も、ただのJSONじゃないか</h2>
<p data-line="80" class="code-line">その瞬間だった。</p>
<p data-line="82" class="code-line">「待てよ。」</p>
<p data-line="84" class="code-line">「ViewDefって、ただのJSONだよな？」</p>
<p data-line="86" class="code-line">「ということは……」</p>
<p data-line="88" class="code-line">「ViewDefを編集するためのViewDefも作れるのか？」</p>
<p data-line="90" class="code-line">頭の中で、昔止めていた歯車が、一気に回り始めた。</p>
<p data-line="92" class="code-line">画面定義を編集する画面。</p>
<p data-line="94" class="code-line">その画面定義もJSON。</p>
<p data-line="96" class="code-line">そのJSONもStudioくんで編集できる。</p>
<p data-line="98" class="code-line">ぐるぐる考えていたら、</p>
<p data-line="100" class="code-line">何が何だか分からなくなった。</p>
<p data-line="102" class="code-line">でも、一つだけは分かった。</p>
<p data-line="104" class="code-line"><strong>理屈上、できてしまう。</strong></p>
<hr data-line="106" class="code-line">
<h2 id="studio%E3%81%8F%E3%82%93%E3%81%8C%E9%A3%9F%E3%81%B9%E5%A7%8B%E3%82%81%E3%81%9F" data-line="108" class="code-line">
<a class="header-anchor-link" href="#studio%E3%81%8F%E3%82%93%E3%81%8C%E9%A3%9F%E3%81%B9%E5%A7%8B%E3%82%81%E3%81%9F" aria-hidden="true"></a> Studioくんが食べ始めた</h2>
<p data-line="110" class="code-line">面白くなってきた。</p>
<p data-line="112" class="code-line">今度はCSVをAIへ投げてみる。</p>
<p data-line="114" class="code-line">「Data JSONとViewDefを作って。」</p>
<p data-line="116" class="code-line">返ってきた。</p>
<p data-line="118" class="code-line">Studioくんへ読み込ませる。</p>
<p data-line="120" class="code-line">管理画面完成。</p>
<p data-line="122" class="code-line">「え？」</p>
<p data-line="124" class="code-line">もう一つ。</p>
<p data-line="126" class="code-line">またCSVを投げる。</p>
<p data-line="128" class="code-line">また画面ができる。</p>
<p data-line="130" class="code-line">気が付けば、</p>
<p data-line="132" class="code-line">CSVをぽい。</p>
<p data-line="134" class="code-line">画面完成。</p>
<p data-line="136" class="code-line">CSVをぽい。</p>
<p data-line="138" class="code-line">また画面完成。</p>
<p data-line="140" class="code-line">……いや、実際には「ぽいぽい」というより、</p>
<p data-line="142" class="code-line"><strong>ぼこぼこ</strong>画面を作ってしまった（笑）。</p>
<p data-line="144" class="code-line">CSVさえあれば、</p>
<p data-line="146" class="code-line">1時間もかからず10画面できてしまった。</p>
<p data-line="148" class="code-line">2017年には考えられなかった世界だった。</p>
<p data-line="150" class="code-line">違う。</p>
<p data-line="152" class="code-line">正確には、</p>
<p data-line="154" class="code-line"><strong>AIがいたから初めて成立した世界</strong>だった。</p>
<hr data-line="156" class="code-line">
<h2 id="json%E6%A7%98%E3%80%81%E3%81%82%E3%82%8A%E3%81%8C%E3%81%9F%E3%82%84" data-line="158" class="code-line">
<a class="header-anchor-link" href="#json%E6%A7%98%E3%80%81%E3%81%82%E3%82%8A%E3%81%8C%E3%81%9F%E3%82%84" aria-hidden="true"></a> JSON様、ありがたや</h2>
<p data-line="160" class="code-line">気付けば、</p>
<p data-line="162" class="code-line">JSONのことを呼び捨てにできなくなっていた。</p>
<p data-line="164" class="code-line">「JSON様、ありがとうございます。」</p>
<p data-line="166" class="code-line">……いや、本当にそう思った。</p>
<p data-line="168" class="code-line">CSVが数分で管理画面になる。</p>
<p data-line="170" class="code-line">画面定義までJSONになる。</p>
<p data-line="172" class="code-line">人間が頑張って画面を書く時代から、</p>
<p data-line="174" class="code-line"><strong>AIが画面定義を書く時代</strong>へ変わっていた。</p>
<p data-line="176" class="code-line">JSONは、</p>
<p data-line="178" class="code-line">AIにとって扱いやすいだけのデータ形式ではなかった。</p>
<p data-line="180" class="code-line">人間にとっても、</p>
<p data-line="182" class="code-line">ものすごくフレンドリーな存在へ変わろうとしていた。</p>
<p data-line="184" class="code-line">そんな予感しかしなかった。</p>
<hr data-line="186" class="code-line">
<h2 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" data-line="188" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" aria-hidden="true"></a> おわりに</h2>
<p data-line="190" class="code-line">この時点では、</p>
<p data-line="192" class="code-line">私はまだJSON Editorを作っているつもりだった。</p>
<p data-line="194" class="code-line">でも今振り返ると、</p>
<p data-line="196" class="code-line">Studioくんはすでに、</p>
<p data-line="198" class="code-line">JSON Editorではなく、</p>
<p data-line="200" class="code-line"><strong>「Viewをデータ化する仕組み」</strong></p>
<p data-line="202" class="code-line">へ進化し始めていた。</p>
<p data-line="204" class="code-line">そして、</p>
<p data-line="206" class="code-line">その食欲はここで終わらない。</p>
<p data-line="208" class="code-line">FFTログを食べる。</p>
<p data-line="210" class="code-line">CSVを食べる。</p>
<p data-line="212" class="code-line">画面定義まで食べる。</p>
<p data-line="214" class="code-line">「……最近、Studioくんの食欲、おかしくないか？」</p>
<p data-line="216" class="code-line">その時の私は、まだ知らなかった。</p>
<p data-line="218" class="code-line">数日後には、</p>
<p data-line="220" class="code-line"><strong>Markdownまで食べ始める</strong>ことを。</p>
<hr data-line="222" class="code-line">
<p data-line="225" class="code-line">追伸：<br>
AI駆動開発ってこういうことなのか？？そうなのか？？</p>
<p data-line="228" class="code-line">（第3話へ続く）</p>
<hr data-line="230" class="code-line">
<p data-line="232" class="code-line">■ 画面定義JSONを画面定義JSONでメンテナンス？</p>
<p data-line="234" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/81776b464169de9b8d44cd5a.png?sha=55a0301ae005a07e4985f9065e6c17cdcd898d9c" alt="alt text" class="md-img" loading="lazy"></p>
<hr data-line="236" class="code-line">
<p data-line="238" class="code-line">■ Studioくん</p>
<p data-line="240" class="code-line"><a href="https://tamasub.github.io/FRB/tools/FRBStudio_App/wwwroot/?data=data/json/01_main/studio_work_incident_data_v0_00.json&amp;mode=readonly" target="_blank" rel="nofollow noopener noreferrer">Studioくん インシデント管理データ公開中！現在進行中です！！</a></p>
<p data-line="242" class="code-line"><a href="https://tamasub.github.io/FRB/tools/FRBStudio_App/wwwroot/?data=data/json/01_main/frb_coding_constraints_review_data_v0_3.json&amp;mode=readonly" target="_blank" rel="nofollow noopener noreferrer">Studioくん憲法　レビューデータ公開中！！</a></p>
<hr data-line="246" class="code-line">
<p data-line="248" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌 や 思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="250" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="253" class="code-line">
<li data-line="253" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-06-21 22:39:02 JST — AI駆動開発研究日誌 #1 — Studioくん爆誕物語
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-driven-development-diary-01-json-studio-birth
- 更新日時: 2026-06-22 23:15:07 JST
- Tags: AI, Markdown, JSON, nocode, development

<h1 id="ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E7%A0%94%E7%A9%B6%E6%97%A5%E8%AA%8C-%231-%E2%80%94-studio%E3%81%8F%E3%82%93%E7%88%86%E8%AA%95%E7%89%A9%E8%AA%9E" data-line="0" class="code-line">
<a class="header-anchor-link" href="#ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E7%A0%94%E7%A9%B6%E6%97%A5%E8%AA%8C-%231-%E2%80%94-studio%E3%81%8F%E3%82%93%E7%88%86%E8%AA%95%E7%89%A9%E8%AA%9E" aria-hidden="true"></a> AI駆動開発研究日誌 #1 — Studioくん爆誕物語</h1>
<p data-line="2" class="code-line">これは、完成した理論を説明する記事ではない。</p>
<p data-line="4" class="code-line">研究日誌である。</p>
<p data-line="6" class="code-line">AI駆動開発とは何か。</p>
<p data-line="8" class="code-line">AI協働とは何か。</p>
<p data-line="10" class="code-line">JSONとは何か。</p>
<p data-line="12" class="code-line">ViewDefとは何か。</p>
<p data-line="14" class="code-line">差分文化とは何か。</p>
<p data-line="16" class="code-line">そういう話を、最初からきれいに説明するつもりはない。</p>
<p data-line="18" class="code-line">むしろ、きれいに説明しようとすると、たぶん一番大事なものがこぼれ落ちる。</p>
<p data-line="20" class="code-line">なぜなら、今回の話は最初から理論として始まったわけではないからだ。</p>
<p data-line="22" class="code-line">始まりは、ただの違和感だった。</p>
<p data-line="24" class="code-line">そして、ただのJSON Editorを作ろうとしただけだった。</p>
<p data-line="26" class="code-line">それだけだった。</p>
<p data-line="28" class="code-line">……はずだった。</p>
<hr data-line="30" class="code-line">
<h2 id="2026%E5%B9%B43%E6%9C%8817%E6%97%A5" data-line="32" class="code-line">
<a class="header-anchor-link" href="#2026%E5%B9%B43%E6%9C%8817%E6%97%A5" aria-hidden="true"></a> 2026年3月17日</h2>
<p data-line="34" class="code-line">2026年3月17日。</p>
<p data-line="36" class="code-line">私は、FRBという個人研究の中で、ひとつの節目になる記事を書いていた。</p>
<p data-line="38" class="code-line">FRBとは、Fishing Rod Benchmark の略である。</p>
<p data-line="40" class="code-line">釣り竿の感度を、振動として観測し、比較し、共有できないか。</p>
<p data-line="42" class="code-line">そんなことを真面目にやっている、わりと変な研究である。</p>
<p data-line="44" class="code-line">その日、私はChatGPTと会話しながら、AIとの付き合い方についてかなり大きな気づきを得ていた。</p>
<p data-line="46" class="code-line">その中で、ChatGPTから言われた。</p>
<p data-line="48" class="code-line">AIとコミュニケーションを取るなら、Markdown と JSON が相性がいい。</p>
<p data-line="50" class="code-line">私は素直に従った。</p>
<p data-line="52" class="code-line">別に、MarkdownやJSONが大好きだったわけではない。</p>
<p data-line="54" class="code-line">使ったことはあった。</p>
<p data-line="56" class="code-line">でも、使い慣れていたわけではない。</p>
<p data-line="58" class="code-line">ただ、</p>
<blockquote data-line="60" class="code-line">
<p data-line="60" class="code-line">AIと協働するなら、Markdown と JSON がいい</p>
</blockquote>
<p data-line="62" class="code-line">と言われた。</p>
<p data-line="64" class="code-line">だから、使うことにした。</p>
<p data-line="66" class="code-line">今思えば、この「素直に従った」が、けっこう大きかったのだと思う。</p>
<hr data-line="68" class="code-line">
<h2 id="markdown-%E3%81%AF%E7%94%9F%E6%B4%BB%E3%81%AB%E5%85%A5%E3%82%8A%E8%BE%BC%E3%82%93%E3%81%A0" data-line="70" class="code-line">
<a class="header-anchor-link" href="#markdown-%E3%81%AF%E7%94%9F%E6%B4%BB%E3%81%AB%E5%85%A5%E3%82%8A%E8%BE%BC%E3%82%93%E3%81%A0" aria-hidden="true"></a> Markdown は生活に入り込んだ</h2>
<p data-line="72" class="code-line">そこから、私の生活には Markdown が入ってきた。</p>
<p data-line="74" class="code-line">Qiita。</p>
<p data-line="76" class="code-line">Zenn。</p>
<p data-line="78" class="code-line">GitHub。</p>
<p data-line="80" class="code-line">どれも Markdown と相性がいい。</p>
<p data-line="82" class="code-line">FRBの記事を書く。</p>
<p data-line="84" class="code-line">実験ログを書く。</p>
<p data-line="86" class="code-line">AIとの会話で大事だと思った言葉を残す。</p>
<p data-line="88" class="code-line">気になった会話を <code>mymemo.md</code> に貼り付ける。</p>
<p data-line="90" class="code-line">気づけば、Markdownは私にとってかなり身近なものになっていた。</p>
<p data-line="92" class="code-line">Markdownは、文章を書くための道具だった。</p>
<p data-line="94" class="code-line">人間に向けて、思考を残すための道具だった。</p>
<p data-line="96" class="code-line">一方で、JSONは少し違った。</p>
<p data-line="98" class="code-line">FRBでは、FFT測定ログをJSONで記録していた。</p>
<p data-line="100" class="code-line">でも、FFTモニターがあった。</p>
<p data-line="102" class="code-line">グラフがあった。</p>
<p data-line="104" class="code-line">周波数解析の表示画面があった。</p>
<p data-line="106" class="code-line">だから、JSONの中身を直接見る必要はあまりなかった。</p>
<p data-line="108" class="code-line">JSONはそこにある。</p>
<p data-line="110" class="code-line">でも、普段は見ない。</p>
<p data-line="112" class="code-line">そんな存在だった。</p>
<hr data-line="114" class="code-line">
<h2 id="ai%E5%8D%94%E5%83%8D%E3%81%AE%E6%A6%82%E5%BF%B5%E5%9B%B3%E3%82%92%E6%9B%B8%E3%81%84%E3%81%9F%E6%97%A5" data-line="116" class="code-line">
<a class="header-anchor-link" href="#ai%E5%8D%94%E5%83%8D%E3%81%AE%E6%A6%82%E5%BF%B5%E5%9B%B3%E3%82%92%E6%9B%B8%E3%81%84%E3%81%9F%E6%97%A5" aria-hidden="true"></a> AI協働の概念図を書いた日</h2>
<p data-line="118" class="code-line">2026年4月17日。</p>
<p data-line="120" class="code-line">私は、AI協働を行うための概念図を手書きで書いた。</p>
<p data-line="122" class="code-line">そのど真ん中に、Markdown と JSON を置いた。</p>
<p data-line="124" class="code-line">Markdown は分かる。</p>
<p data-line="126" class="code-line">毎日のように記事を書いていたからだ。</p>
<p data-line="128" class="code-line">でも、JSONはまだ人間フレンドリーには見えていなかった。</p>
<p data-line="130" class="code-line">便利なのは分かる。</p>
<p data-line="132" class="code-line">AIやプログラムにとって扱いやすいのも分かる。</p>
<p data-line="134" class="code-line">でも、人間が毎日眺めて楽しい見た目ではない。</p>
<p data-line="136" class="code-line">少なくとも、その時点の私にとってJSONは、まだ少し遠い存在だった。</p>
<p data-line="138" class="code-line">それなのに、私はAI協働の概念図の中心にJSONを書いてしまっていた。</p>
<p data-line="140" class="code-line">ChatGPTに言われたからである。</p>
<p data-line="142" class="code-line">いや、正確に言うと、</p>
<blockquote data-line="144" class="code-line">
<p data-line="144" class="code-line">たぶんここにJSONが必要なのだろう</p>
</blockquote>
<p data-line="146" class="code-line">と感じてしまったからである。</p>
<p data-line="148" class="code-line">この違和感が残った。</p>
<p data-line="150" class="code-line">JSONの可能性を知りたい。</p>
<p data-line="152" class="code-line">JSONに慣れ親しむ必要がある。</p>
<p data-line="154" class="code-line">そのためには、JSONを人間が触れる形にしないといけない。</p>
<p data-line="156" class="code-line">そこで思った。</p>
<p data-line="158" class="code-line">JSON Editor が必要だ。</p>
<hr data-line="160" class="code-line">
<h2 id="json-editor%E3%82%92%E4%BD%9C%E3%82%8D%E3%81%86%E3%81%A8%E3%81%97%E3%81%9F" data-line="162" class="code-line">
<a class="header-anchor-link" href="#json-editor%E3%82%92%E4%BD%9C%E3%82%8D%E3%81%86%E3%81%A8%E3%81%97%E3%81%9F" aria-hidden="true"></a> JSON Editorを作ろうとした</h2>
<p data-line="164" class="code-line">最初に考えていたことは、本当に単純だった。</p>
<p data-line="166" class="code-line">FFTログを管理したい。</p>
<p data-line="168" class="code-line">JSONを読み込みたい。</p>
<p data-line="170" class="code-line">画面で見たい。</p>
<p data-line="172" class="code-line">できれば編集したい。</p>
<p data-line="174" class="code-line">保存したい。</p>
<p data-line="176" class="code-line">それだけである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="178"><span class="line"><span>JSON</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>表示</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>編集</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>保存</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="188" class="code-line">そんな素朴なJSON Editorを作ろうとしていた。</p>
<p data-line="190" class="code-line">だからChatGPTに相談しようと思った。</p>
<p data-line="192" class="code-line">「JSON Editorって、どう作ったらいい？」</p>
<p data-line="194" class="code-line">そんな話を始めようとしていた。</p>
<p data-line="196" class="code-line">その時だった。</p>
<p data-line="198" class="code-line">ふぅーーーーっと、ある記憶が蘇ってきた。</p>
<hr data-line="200" class="code-line">
<h2 id="2017%E5%B9%B4%E9%A0%83%E3%81%AE%E8%A8%98%E6%86%B6" data-line="202" class="code-line">
<a class="header-anchor-link" href="#2017%E5%B9%B4%E9%A0%83%E3%81%AE%E8%A8%98%E6%86%B6" aria-hidden="true"></a> 2017年頃の記憶</h2>
<p data-line="204" class="code-line">2017年頃。</p>
<p data-line="206" class="code-line">私は休日だけを使って、ある仕組みをこつこつ作っていた。</p>
<p data-line="208" class="code-line">ノーコード系統のマルチマスタメンテ画面である。</p>
<p data-line="210" class="code-line">HTML。</p>
<p data-line="212" class="code-line">JavaScript。</p>
<p data-line="214" class="code-line">ASP.NET。</p>
<p data-line="216" class="code-line">SQL Server。</p>
<p data-line="218" class="code-line">当時はデータベース前提だった。</p>
<p data-line="220" class="code-line">テーブルがある。</p>
<p data-line="222" class="code-line">マスタがある。</p>
<p data-line="224" class="code-line">それを画面でメンテナンスする。</p>
<p data-line="226" class="code-line">よくある業務システムの、よくある管理画面である。</p>
<p data-line="228" class="code-line">ただし、その画面はできるだけ汎用的に作ろうとしていた。</p>
<p data-line="230" class="code-line">テーブルごとに画面を作るのではなく、定義をもとに画面を生成する。</p>
<p data-line="232" class="code-line">データベースから返ってくるデータはJSONだった。</p>
<p data-line="234" class="code-line">つまり、よく考えると私は昔すでに、</p>
<blockquote data-line="236" class="code-line">
<p data-line="236" class="code-line">JSONをインプットにして、汎用的なマスタメンテナンス画面を作る</p>
</blockquote>
<p data-line="238" class="code-line">ということをやっていたのである。</p>
<p data-line="240" class="code-line">しかも、休日を使って1年ぐらいかけていた。</p>
<p data-line="242" class="code-line">この記憶が、JSON Editorを作ろうとした瞬間に蘇ってきた。</p>
<p data-line="244" class="code-line">「あれ？」</p>
<p data-line="246" class="code-line">「俺、これ昔やってないか？」</p>
<p data-line="248" class="code-line">ここで話が少し変わった。</p>
<p data-line="250" class="code-line">JSON Editorを作る話ではなくなってきた。</p>
<hr data-line="252" class="code-line">
<h2 id="array-%E3%81%AF-grid%E3%80%81object-%E3%81%AF-form" data-line="254" class="code-line">
<a class="header-anchor-link" href="#array-%E3%81%AF-grid%E3%80%81object-%E3%81%AF-form" aria-hidden="true"></a> Array は Grid、Object は Form</h2>
<p data-line="256" class="code-line">ChatGPTと話しながら、JSONをどう表示するかを整理していった。</p>
<p data-line="258" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="260"><span class="line"><span>Array</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>Grid</span></span>
<span class="line"><span></span></span></code></pre></div><div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="266"><span class="line"><span>Object</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>Form</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="272" class="code-line">という考え方である。</p>
<p data-line="274" class="code-line">配列は一覧で見たい。</p>
<p data-line="276" class="code-line">オブジェクトは詳細フォームで見たい。</p>
<p data-line="278" class="code-line">さらに、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="280"><span class="line"><span>Child Array</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>Child Grid</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="286" class="code-line">という考え方も出てきた。</p>
<p data-line="288" class="code-line">親データがある。</p>
<p data-line="290" class="code-line">その中に子配列がある。</p>
<p data-line="292" class="code-line">なら、子配列はサブグリッドで見たい。</p>
<p data-line="294" class="code-line">ここまで来ると、もう単なるJSON Editorではない。</p>
<p data-line="296" class="code-line">データ構造に応じて、画面を自動的に変える仕組みになってくる。</p>
<p data-line="298" class="code-line">さらに、列名を変えたい。</p>
<p data-line="300" class="code-line">表示幅を変えたい。</p>
<p data-line="302" class="code-line">編集可能かどうかを指定したい。</p>
<p data-line="304" class="code-line">選択肢を持たせたい。</p>
<p data-line="306" class="code-line">検索対象にしたい。</p>
<p data-line="308" class="code-line">つまり、JSONデータとは別に、</p>
<blockquote data-line="310" class="code-line">
<p data-line="310" class="code-line">このJSONをどう見せるか</p>
</blockquote>
<p data-line="312" class="code-line">を定義したくなる。</p>
<p data-line="314" class="code-line">ここで、ViewDefが登場する。</p>
<hr data-line="316" class="code-line">
<h2 id="viewdef%E3%81%8C%E7%94%9F%E3%81%88%E3%81%9F" data-line="318" class="code-line">
<a class="header-anchor-link" href="#viewdef%E3%81%8C%E7%94%9F%E3%81%88%E3%81%9F" aria-hidden="true"></a> ViewDefが生えた</h2>
<p data-line="320" class="code-line">例えば、こんな定義である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="322"><span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "field"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"inputHz"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "caption"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"Input Hz"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "width"</span><span style="color:#E1E4E8">: </span><span style="color:#79B8FF">120</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "search"</span><span style="color:#E1E4E8">: </span><span style="color:#79B8FF">true</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="331" class="code-line">これは、データそのものではない。</p>
<p data-line="333" class="code-line">これは、データの見せ方である。</p>
<p data-line="335" class="code-line">どのフィールドを出すか。</p>
<p data-line="337" class="code-line">表示名をどうするか。</p>
<p data-line="339" class="code-line">幅をどうするか。</p>
<p data-line="341" class="code-line">検索対象にするか。</p>
<p data-line="343" class="code-line">つまり、画面がコードではなくデータになった。</p>
<p data-line="345" class="code-line">ここで私は気づいた。</p>
<p data-line="347" class="code-line">今回作っていたのは、JSON Editorではなかった。</p>
<blockquote data-line="349" class="code-line">
<p data-line="349" class="code-line">Viewをデータ化する仕組み</p>
</blockquote>
<p data-line="351" class="code-line">だったのである。</p>
<p data-line="353" class="code-line">これは、2017年頃に作っていたノーコード系のマスタメンテ画面と、本質的には同じだった。</p>
<p data-line="355" class="code-line">違うのは、土台である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="357"><span class="line"><span>昔</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>DBテーブル</span></span>
<span class="line"><span></span></span>
<span class="line"><span>今</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>JSON</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="367" class="code-line">昔はデータベースのテーブルを前提にしていた。</p>
<p data-line="369" class="code-line">今はJSONを前提にしている。</p>
<p data-line="371" class="code-line">しかも今回は、AIが横にいる。</p>
<p data-line="373" class="code-line">AIにViewDefを作ってもらえる。</p>
<p data-line="375" class="code-line">AIにデータ構造を説明してもらえる。</p>
<p data-line="377" class="code-line">AIに差分を読んでもらえる。</p>
<p data-line="379" class="code-line">この瞬間、少しだけ景色が変わった。</p>
<hr data-line="381" class="code-line">
<h2 id="no-code-json-studio" data-line="383" class="code-line">
<a class="header-anchor-link" href="#no-code-json-studio" aria-hidden="true"></a> No-Code JSON Studio</h2>
<p data-line="385" class="code-line">私はこれを、No-Code JSON Studio と呼ぶことにした。</p>
<p data-line="387" class="code-line">最初は少し大げさな名前かもしれないと思った。</p>
<p data-line="389" class="code-line">でも、今振り返ると、この名前を付けたことが大きかった。</p>
<p data-line="391" class="code-line">名前を付けると、ただの機能ではなくなる。</p>
<p data-line="393" class="code-line">JSON Editorではない。</p>
<p data-line="395" class="code-line">No-Code JSON Studioである。</p>
<p data-line="397" class="code-line">それは、</p>
<blockquote data-line="399" class="code-line">
<p data-line="399" class="code-line">JSONを編集するための道具</p>
</blockquote>
<p data-line="401" class="code-line">ではなく、</p>
<blockquote data-line="403" class="code-line">
<p data-line="403" class="code-line">JSONを人間が扱える体験に変換するための場所</p>
</blockquote>
<p data-line="405" class="code-line">になり始めた。</p>
<p data-line="407" class="code-line">そして、気づけば私はこのツールを「Studioくん」と呼び始めていた。</p>
<p data-line="409" class="code-line">なぜ「くん」なのか。</p>
<p data-line="411" class="code-line">分からない。</p>
<p data-line="413" class="code-line">たぶん、勝手に育ち始めたからである。</p>
<hr data-line="415" class="code-line">
<h2 id="studio%E3%81%8F%E3%82%93%E3%80%81%E7%88%86%E8%AA%95" data-line="417" class="code-line">
<a class="header-anchor-link" href="#studio%E3%81%8F%E3%82%93%E3%80%81%E7%88%86%E8%AA%95" aria-hidden="true"></a> Studioくん、爆誕</h2>
<p data-line="419" class="code-line">Studioくんは、最初はただのJSON Editorだった。</p>
<p data-line="421" class="code-line">でも、すぐに様子がおかしくなった。</p>
<p data-line="423" class="code-line">JSONを読み込む。</p>
<p data-line="425" class="code-line">表示する。</p>
<p data-line="427" class="code-line">編集する。</p>
<p data-line="429" class="code-line">保存する。</p>
<p data-line="431" class="code-line">ここまではいい。</p>
<p data-line="433" class="code-line">ところが、ViewDefを読み込むようになった。</p>
<p data-line="435" class="code-line">ViewDefを使って画面を変えるようになった。</p>
<p data-line="437" class="code-line">ViewDefそのものもJSONだから、ViewDefを編集する画面も作れるようになった。</p>
<p data-line="439" class="code-line">つまり、</p>
<blockquote data-line="441" class="code-line">
<p data-line="441" class="code-line">画面定義JSONを管理する画面</p>
</blockquote>
<p data-line="443" class="code-line">が生まれた。</p>
<p data-line="445" class="code-line">「……おん？」</p>
<p data-line="447" class="code-line">自分でも少し笑ってしまった。</p>
<p data-line="449" class="code-line">FFTログを管理するための画面を作っていたはずが、気づけば画面定義を管理する画面を作っていた。</p>
<p data-line="451" class="code-line">Viewをデータ化した結果、Viewを管理するViewまで生えてきた。</p>
<p data-line="453" class="code-line">もう、ただのJSON Editorではなかった。</p>
<p data-line="455" class="code-line">ここでStudioくんは爆誕した。</p>
<hr data-line="457" class="code-line">
<h2 id="data%E3%81%A8view%E3%82%92%E5%88%86%E3%81%91%E3%82%8B%E3%81%A8%E3%80%81ai%E3%81%8C%E6%80%A5%E3%81%AB%E5%BC%B7%E3%81%8F%E3%81%AA%E3%82%8B" data-line="459" class="code-line">
<a class="header-anchor-link" href="#data%E3%81%A8view%E3%82%92%E5%88%86%E3%81%91%E3%82%8B%E3%81%A8%E3%80%81ai%E3%81%8C%E6%80%A5%E3%81%AB%E5%BC%B7%E3%81%8F%E3%81%AA%E3%82%8B" aria-hidden="true"></a> DataとViewを分けると、AIが急に強くなる</h2>
<p data-line="461" class="code-line">ここで見えてきたことがある。</p>
<p data-line="463" class="code-line">AIが賢いから速いのではない。</p>
<p data-line="465" class="code-line">人間が構造を渡せるようになると速いのである。</p>
<p data-line="467" class="code-line">DataをJSONで持つ。</p>
<p data-line="469" class="code-line">ViewDefで見せ方を定義する。</p>
<p data-line="471" class="code-line">Actionで操作を分離する。</p>
<p data-line="473" class="code-line">Runtimeは薄く保つ。</p>
<p data-line="475" class="code-line">こうすると、AIに渡せる文脈が増える。</p>
<p data-line="477" class="code-line">「このデータをいい感じに見せて」ではなく、</p>
<p data-line="479" class="code-line">「このDataに対して、このViewDefを作って」</p>
<p data-line="481" class="code-line">と言えるようになる。</p>
<p data-line="483" class="code-line">「この画面を直して」ではなく、</p>
<p data-line="485" class="code-line">「このViewDefのこのフィールド定義を変えて」</p>
<p data-line="487" class="code-line">と言えるようになる。</p>
<p data-line="489" class="code-line">AIとの会話が、ふわっとしたお願いから、構造を持った依頼へ変わる。</p>
<p data-line="491" class="code-line">これは大きい。</p>
<p data-line="493" class="code-line">なぜなら、AIは空気を読むより、構造を読む方が得意だからだ。</p>
<hr data-line="495" class="code-line">
<h2 id="git-diff%E3%81%A8%E5%B7%AE%E5%88%86%E6%96%87%E5%8C%96" data-line="497" class="code-line">
<a class="header-anchor-link" href="#git-diff%E3%81%A8%E5%B7%AE%E5%88%86%E6%96%87%E5%8C%96" aria-hidden="true"></a> Git Diffと差分文化</h2>
<p data-line="499" class="code-line">さらに面白いことが起きた。</p>
<p data-line="501" class="code-line">JSONはGitで管理できる。</p>
<p data-line="503" class="code-line">つまり、差分が見える。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="505"><span class="line"><span>JSON</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>Git Diff</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>AI</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="513" class="code-line">この流れが作れる。</p>
<p data-line="515" class="code-line">今まで、Excel差分、CSV差分、DB差分、画面差分は、それぞれ別の世界だった。</p>
<p data-line="517" class="code-line">でもJSONに寄せると、差分の扱い方が揃ってくる。</p>
<p data-line="519" class="code-line">データフォーマットを超えて、差分を眺められるようになる。</p>
<p data-line="521" class="code-line">ここで、AI協働と差分文化が接続し始めた。</p>
<p data-line="523" class="code-line">AIに全部を読ませるのではない。</p>
<p data-line="525" class="code-line">差分を渡す。</p>
<p data-line="527" class="code-line">前回から何が変わったのか。</p>
<p data-line="529" class="code-line">何を守るべきなのか。</p>
<p data-line="531" class="code-line">どの制約に影響するのか。</p>
<p data-line="533" class="code-line">どの画面で確認できるのか。</p>
<p data-line="535" class="code-line">そういう形で文脈を渡す。</p>
<p data-line="537" class="code-line">これは、後にAI駆動開発研究日誌の中心テーマになっていく。</p>
<p data-line="539" class="code-line">ただし、この時点ではまだそこまで整理できていなかった。</p>
<p data-line="541" class="code-line">ただ、何かが見え始めていた。</p>
<hr data-line="543" class="code-line">
<h2 id="%E6%A8%AA%E9%81%93%E3%81%93%E3%81%9D%E3%81%8C%E3%80%81%E6%80%9D%E8%80%83%E6%8B%A1%E5%BC%B5" data-line="545" class="code-line">
<a class="header-anchor-link" href="#%E6%A8%AA%E9%81%93%E3%81%93%E3%81%9D%E3%81%8C%E3%80%81%E6%80%9D%E8%80%83%E6%8B%A1%E5%BC%B5" aria-hidden="true"></a> 横道こそが、思考拡張</h2>
<p data-line="547" class="code-line">面白いのは、私は最初からこんなことを考えていなかったことである。</p>
<p data-line="549" class="code-line">単にJSON Editorを作ろうとしていただけだった。</p>
<p data-line="551" class="code-line">しかし、ChatGPTと会話しながら作っているうちに、横道へ逸れた。</p>
<p data-line="553" class="code-line">JSON Editor。</p>
<p data-line="555" class="code-line">ViewDef。</p>
<p data-line="557" class="code-line">2017年のノーコード記憶。</p>
<p data-line="559" class="code-line">Git Diff。</p>
<p data-line="561" class="code-line">差分文化。</p>
<p data-line="563" class="code-line">AI協働。</p>
<p data-line="565" class="code-line">気づけば、全部がつながり始めていた。</p>
<p data-line="567" class="code-line">ここで、ひとつの言葉が生まれた。</p>
<blockquote data-line="569" class="code-line">
<p data-line="569" class="code-line">横道こそが、思考拡張</p>
</blockquote>
<p data-line="571" class="code-line">必要に迫られている時、人は最短経路を探す。</p>
<p data-line="573" class="code-line">でも、脳に余力がある時、人は横道を歩く。</p>
<p data-line="575" class="code-line">そして、思考拡張はその横道で起きる。</p>
<p data-line="577" class="code-line">Studioくんは、まさに横道から生まれた。</p>
<p data-line="579" class="code-line">JSON Editorを作るという本道を歩いていたはずなのに、横道に入った。</p>
<p data-line="581" class="code-line">その横道で、昔のノーコード記憶と、今のAI協働と、Gitによる差分文化がつながった。</p>
<hr data-line="583" class="code-line">
<h2 id="%E5%85%88%E3%81%AB%E7%90%86%E8%AB%96%E3%82%92%E6%9B%B8%E3%81%84%E3%81%A6%E3%81%97%E3%81%BE%E3%81%A3%E3%81%9F" data-line="585" class="code-line">
<a class="header-anchor-link" href="#%E5%85%88%E3%81%AB%E7%90%86%E8%AB%96%E3%82%92%E6%9B%B8%E3%81%84%E3%81%A6%E3%81%97%E3%81%BE%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 先に理論を書いてしまった</h2>
<p data-line="587" class="code-line">実は、この気づきについては、すでに別の記事として整理してしまっている。</p>
<p data-line="589" class="code-line">「私が考えるAI協働とは — Viewをデータ化した先に見えた世界」</p>
<p data-line="591" class="code-line">という記事である。</p>
<p data-line="593" class="code-line">その記事では、DataとViewの分離、JSON、Git Diff、AI協働、差分文化について、かなり理論寄りに書いた。</p>
<p data-line="595" class="code-line">ただ、今振り返ると、あの記事は少し早かったのかもしれない。</p>
<p data-line="597" class="code-line">理論として整理する前に、本当はこの爆誕物語が必要だった。</p>
<p data-line="599" class="code-line">なぜなら、Studioくんは理論から生まれたのではないからだ。</p>
<p data-line="601" class="code-line">Studioくんは、</p>
<blockquote data-line="603" class="code-line">
<p data-line="603" class="code-line">JSONに慣れたい</p>
</blockquote>
<p data-line="605" class="code-line">という素朴な欲求と、</p>
<blockquote data-line="607" class="code-line">
<p data-line="607" class="code-line">2017年頃に作っていたノーコード画面の記憶</p>
</blockquote>
<p data-line="609" class="code-line">と、</p>
<blockquote data-line="611" class="code-line">
<p data-line="611" class="code-line">ChatGPTと話しながら手を動かした勢い</p>
</blockquote>
<p data-line="613" class="code-line">から生まれた。</p>
<p data-line="615" class="code-line">つまり、Studioくんは設計書から生まれたのではない。</p>
<p data-line="617" class="code-line">会話から生まれた。</p>
<p data-line="619" class="code-line">違和感から生まれた。</p>
<p data-line="621" class="code-line">横道から生まれた。</p>
<hr data-line="623" class="code-line">
<h2 id="%E4%BB%8A%E6%97%A5%E3%81%AE%E4%BB%AE%E8%AA%AC" data-line="625" class="code-line">
<a class="header-anchor-link" href="#%E4%BB%8A%E6%97%A5%E3%81%AE%E4%BB%AE%E8%AA%AC" aria-hidden="true"></a> 今日の仮説</h2>
<p data-line="627" class="code-line">今日の仮説。</p>
<p data-line="629" class="code-line">AI駆動開発は、最初から理論として語るより、研究日誌として実況した方が面白い。</p>
<p data-line="631" class="code-line">なぜなら、AI駆動開発で本当に重要なのは、完成した答えではなく、</p>
<blockquote data-line="633" class="code-line">
<p data-line="633" class="code-line">人間とAIの文脈が育っていく過程</p>
</blockquote>
<p data-line="635" class="code-line">だからである。</p>
<p data-line="637" class="code-line">Studioくんは、ただのJSON Editorとして生まれた。</p>
<p data-line="639" class="code-line">しかし、ViewDefを食べ始めた。</p>
<p data-line="641" class="code-line">そのうちMarkdownを飲み込む。</p>
<p data-line="643" class="code-line">Diffを語り始める。</p>
<p data-line="645" class="code-line">AIと会話し始める。</p>
<p data-line="647" class="code-line">インシデント管理まで覚える。</p>
<p data-line="649" class="code-line">たぶん、本人はそんなつもりではなかった。</p>
<p data-line="651" class="code-line">でも、もう遅い。</p>
<p data-line="653" class="code-line">Studioくんには、AI駆動開発の未来を背負ってもらう。</p>
<hr data-line="655" class="code-line">
<h2 id="%E8%BF%BD%E4%BC%B8" data-line="657" class="code-line">
<a class="header-anchor-link" href="#%E8%BF%BD%E4%BC%B8" aria-hidden="true"></a> 追伸</h2>
<p data-line="659" class="code-line">ここまで、それっぽくAI駆動開発について語ってきた。</p>
<p data-line="661" class="code-line">JSON。</p>
<p data-line="663" class="code-line">ViewDef。</p>
<p data-line="665" class="code-line">Action。</p>
<p data-line="667" class="code-line">Runtime。</p>
<p data-line="669" class="code-line">差分文化。</p>
<p data-line="671" class="code-line">AI協働。</p>
<p data-line="673" class="code-line">なんだか、とても分かったような顔をしている。</p>
<p data-line="675" class="code-line">しかし、最後に大事なことを書いておく。</p>
<p data-line="677" class="code-line"><strong>なお、私はまだ、AI駆動開発なるものをちゃんとやったことがない。</strong></p>
<p data-line="679" class="code-line">がはははは。</p>
<p data-line="681" class="code-line">これからやるのである。</p>
<p data-line="683" class="code-line">だからこの日誌は、AI駆動開発の解説記事ではない。</p>
<p data-line="685" class="code-line">AI駆動開発という言葉に、自分の手で追いついていくための研究日誌である。</p>
<p data-line="687" class="code-line">明日もStudioくんで実験を続ける。</p>
<hr data-line="690" class="code-line">
<h2 id="%E6%AC%A1%E5%9B%9E%E3%81%B8%E7%B6%9A%E3%81%8F" data-line="692" class="code-line">
<a class="header-anchor-link" href="#%E6%AC%A1%E5%9B%9E%E3%81%B8%E7%B6%9A%E3%81%8F" aria-hidden="true"></a> 次回へ続く</h2>
<p data-line="694" class="code-line">次回はたぶん、</p>
<blockquote data-line="696" class="code-line">
<p data-line="696" class="code-line">Studioくん、画面定義まで食べ始める</p>
</blockquote>
<p data-line="698" class="code-line">の話になる。</p>
<p data-line="700" class="code-line">JSON Editorを作っていたはずなのに、なぜViewDefまでJSONになったのか。</p>
<p data-line="702" class="code-line">なぜ画面を作るための定義を、さらにStudioくん自身で編集し始めたのか。</p>
<p data-line="704" class="code-line">そして、なぜそこから、</p>
<blockquote data-line="706" class="code-line">
<p data-line="706" class="code-line">Data と View を分ける</p>
</blockquote>
<p data-line="708" class="code-line">というAI協働の中核へつながっていったのか。</p>
<p data-line="710" class="code-line">今日の仮説はここまで。</p>
<p data-line="712" class="code-line">明日もStudioくんで実験を続ける。</p>
<hr data-line="715" class="code-line">
<p data-line="716" class="code-line">■ Studioくん</p>
<p data-line="718" class="code-line"><a href="https://tamasub.github.io/FRB/tools/FRBStudio_App/wwwroot/?data=data/json/01_main/studio_work_incident_data_v0_00.json&amp;mode=readonly" target="_blank" rel="nofollow noopener noreferrer">こちらから現在開発中 Studioくん のインシデント管理している画面見れます！現在進行中！！</a></p>
<hr data-line="723" class="code-line">
<p data-line="725" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌 や 思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="727" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="730" class="code-line">
<li data-line="730" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-06-14 14:06:11 JST — 私が考えるAI協働とは — Viewをデータ化した先に見えた世界
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-collaboration-json-studio-and-diff-culture
- 更新日時: 2026-06-15 19:56:49 JST
- Tags: AI, Git, Markdown, JSON, nocode

<h1 id="%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" data-line="0" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" aria-hidden="true"></a> はじめに</h1>
<p data-line="2" class="code-line">私は最近、FFTログを管理するための JSON Editor を作り始めた。</p>
<p data-line="4" class="code-line">目的は単純だった。</p>
<blockquote data-line="6" class="code-line">
<p data-line="6" class="code-line">FFTログを見やすく管理したい。</p>
</blockquote>
<p data-line="8" class="code-line">ただ、それだけである。</p>
<p data-line="10" class="code-line">しかし、ChatGPTと会話しながら画面を作っていくうちに、思いもよらない場所へ辿り着いた。</p>
<p data-line="12" class="code-line">今回は、その話を書いてみたい。</p>
<h1 id="ai%E5%8D%94%E5%83%8D%E3%81%AE%E4%B8%AD%E5%BF%83%E3%81%AB%E3%81%82%E3%82%8B%E3%82%82%E3%81%AE" data-line="14" class="code-line">
<a class="header-anchor-link" href="#ai%E5%8D%94%E5%83%8D%E3%81%AE%E4%B8%AD%E5%BF%83%E3%81%AB%E3%81%82%E3%82%8B%E3%82%82%E3%81%AE" aria-hidden="true"></a> AI協働の中心にあるもの</h1>
<p data-line="16" class="code-line">私は最近、</p>
<ul data-line="18" class="code-line">
<li data-line="18" class="code-line">Markdown</li>
<li data-line="19" class="code-line">JSON</li>
<li data-line="20" class="code-line">Git</li>
</ul>
<p data-line="22" class="code-line">を非常に重要視している。</p>
<p data-line="24" class="code-line">理由は単純である。</p>
<p data-line="26" class="code-line">AIと協働するためには、</p>
<blockquote data-line="28" class="code-line">
<p data-line="28" class="code-line">Data と View を分離する</p>
</blockquote>
<p data-line="30" class="code-line">ことが極めて重要だからだ。</p>
<p data-line="32" class="code-line">Markdownは文書の Data である。</p>
<p data-line="34" class="code-line">JSONは構造化データの Data である。</p>
<p data-line="36" class="code-line">そして View は後からいくらでも生成できる。</p>
<h1 id="json-editor%E3%82%92%E4%BD%9C%E3%82%8D%E3%81%86%E3%81%A8%E3%81%97%E3%81%A6%E3%81%84%E3%81%9F" data-line="38" class="code-line">
<a class="header-anchor-link" href="#json-editor%E3%82%92%E4%BD%9C%E3%82%8D%E3%81%86%E3%81%A8%E3%81%97%E3%81%A6%E3%81%84%E3%81%9F" aria-hidden="true"></a> JSON Editorを作ろうとしていた</h1>
<p data-line="40" class="code-line">今回作ろうとしていたのは、</p>
<p data-line="42" class="code-line">FFTログを閲覧するためのJSON Editorだった。</p>
<p data-line="44" class="code-line">最初は単純な話だった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="46"><span class="line"><span>JSON</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>表示</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>編集</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>保存</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="56" class="code-line">しかし会話を続けるうちに、少しずつ違和感が生まれた。</p>
<p data-line="58" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="60"><span class="line"><span>Array</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Grid</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Object</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Form</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="70" class="code-line">という整理である。</p>
<p data-line="72" class="code-line">さらに、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="74"><span class="line"><span>Child Array</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Child Grid</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="80" class="code-line">という考え方も生まれた。</p>
<p data-line="82" class="code-line">すると突然、</p>
<p data-line="84" class="code-line">昔作ったノーコードシステムの記憶が蘇った。</p>
<h1 id="view%E3%82%92%E3%83%87%E3%83%BC%E3%82%BF%E5%8C%96%E3%81%97%E3%81%9F" data-line="86" class="code-line">
<a class="header-anchor-link" href="#view%E3%82%92%E3%83%87%E3%83%BC%E3%82%BF%E5%8C%96%E3%81%97%E3%81%9F" aria-hidden="true"></a> Viewをデータ化した</h1>
<p data-line="88" class="code-line">私は昔、</p>
<p data-line="90" class="code-line">テーブル定義から画面を自動生成する仕組みを作っていた。</p>
<p data-line="92" class="code-line">土日を使いながら、1年ほどかけて作った。</p>
<p data-line="94" class="code-line">今回やっていたことは、それと本質的に同じだった。</p>
<p data-line="96" class="code-line">違うのは、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="98"><span class="line"><span>昔</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>DBテーブル</span></span>
<span class="line"><span></span></span>
<span class="line"><span>今</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>JSON</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="108" class="code-line">である。</p>
<p data-line="110" class="code-line">そして気付いた。</p>
<p data-line="112" class="code-line">今回作っていたのは JSON Editor ではなく、</p>
<blockquote data-line="114" class="code-line">
<p data-line="114" class="code-line">Viewをデータ化する仕組み</p>
</blockquote>
<p data-line="116" class="code-line">だったのである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="118"><span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "field"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"inputHz"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "caption"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"Input Hz"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "width"</span><span style="color:#E1E4E8">: </span><span style="color:#79B8FF">120</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "search"</span><span style="color:#E1E4E8">: </span><span style="color:#79B8FF">true</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="127" class="code-line">画面がコードではなくデータになった。</p>
<h1 id="no-code-json-studio" data-line="129" class="code-line">
<a class="header-anchor-link" href="#no-code-json-studio" aria-hidden="true"></a> No-Code JSON Studio</h1>
<p data-line="131" class="code-line">ここで見えてきたのが、</p>
<p data-line="133" class="code-line">私が昔から抱えていた違和感だった。</p>
<p data-line="135" class="code-line">私は長年、</p>
<blockquote data-line="137" class="code-line">
<p data-line="137" class="code-line">なぜみんなノーコードへ行こうとしないのだろう</p>
</blockquote>
<p data-line="139" class="code-line">と思っていた。</p>
<p data-line="141" class="code-line">しかし今回気付いた。</p>
<p data-line="143" class="code-line">私が好きだったのはノーコードではなかった。</p>
<p data-line="145" class="code-line">本当にやりたかったのは、</p>
<blockquote data-line="147" class="code-line">
<p data-line="147" class="code-line">Viewのデータ化</p>
</blockquote>
<p data-line="149" class="code-line">だったのである。</p>
<p data-line="151" class="code-line">そしてJSONを使えば、</p>
<p data-line="153" class="code-line">システムを作らなくても管理画面を作れる。</p>
<p data-line="155" class="code-line">私はこれを勝手に</p>
<blockquote data-line="157" class="code-line">
<p data-line="157" class="code-line">No-Code JSON Studio</p>
</blockquote>
<p data-line="159" class="code-line">と呼ぶことにした。</p>
<h1 id="%E3%81%95%E3%82%89%E3%81%AB%E9%9D%A2%E7%99%BD%E3%81%84%E3%81%93%E3%81%A8%E3%81%8C%E8%B5%B7%E3%81%8D%E3%81%9F" data-line="161" class="code-line">
<a class="header-anchor-link" href="#%E3%81%95%E3%82%89%E3%81%AB%E9%9D%A2%E7%99%BD%E3%81%84%E3%81%93%E3%81%A8%E3%81%8C%E8%B5%B7%E3%81%8D%E3%81%9F" aria-hidden="true"></a> さらに面白いことが起きた</h1>
<p data-line="163" class="code-line">しかし今回の話はここで終わらなかった。</p>
<p data-line="165" class="code-line">JSON化されたデータは、</p>
<p data-line="167" class="code-line">Gitで管理できる。</p>
<p data-line="169" class="code-line">つまり、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="171"><span class="line"><span style="color:#B392F0">git</span><span style="color:#9ECBFF"> diff</span></span>
<span class="line"></span></code></pre></div><p data-line="175" class="code-line">だけで差分が見える。</p>
<p data-line="177" class="code-line">ここで私はあることに気付いた。</p>
<p data-line="179" class="code-line">今まで、</p>
<ul data-line="181" class="code-line">
<li data-line="181" class="code-line">Excel差分</li>
<li data-line="182" class="code-line">CSV差分</li>
<li data-line="183" class="code-line">DB差分</li>
</ul>
<p data-line="185" class="code-line">は別々の世界だった。</p>
<p data-line="187" class="code-line">しかしJSONに統一すると、</p>
<p data-line="189" class="code-line">全部同じになる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="191"><span class="line"><span>JSON</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Git Diff</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>AI</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="199" class="code-line">で扱える。</p>
<p data-line="201" class="code-line">つまり、</p>
<blockquote data-line="203" class="code-line">
<p data-line="203" class="code-line">データフォーマットという概念を超えて差分を扱える</p>
</blockquote>
<p data-line="205" class="code-line">ようになるのである。</p>
<h1 id="%E6%A8%AA%E9%81%93%E3%81%93%E3%81%9D%E3%81%8C%E3%80%81%E6%80%9D%E8%80%83%E6%8B%A1%E5%BC%B5" data-line="207" class="code-line">
<a class="header-anchor-link" href="#%E6%A8%AA%E9%81%93%E3%81%93%E3%81%9D%E3%81%8C%E3%80%81%E6%80%9D%E8%80%83%E6%8B%A1%E5%BC%B5" aria-hidden="true"></a> 横道こそが、思考拡張</h1>
<p data-line="209" class="code-line">面白いのは、</p>
<p data-line="211" class="code-line">私は最初からこんなことを考えていなかったことである。</p>
<p data-line="213" class="code-line">単にJSON Editorを作ろうとしていただけだった。</p>
<p data-line="215" class="code-line">しかし会話を続けるうちに、</p>
<ul data-line="217" class="code-line">
<li data-line="217" class="code-line">ノーコード</li>
<li data-line="218" class="code-line">GitDiff</li>
<li data-line="219" class="code-line">差分文化</li>
<li data-line="220" class="code-line">AI協働</li>
</ul>
<p data-line="222" class="code-line">が勝手に繋がり始めた。</p>
<p data-line="224" class="code-line">そこでChatGPTとの会話の中で、こんな言葉が生まれた。</p>
<blockquote data-line="226" class="code-line">
<p data-line="226" class="code-line">横道こそが、思考拡張</p>
</blockquote>
<p data-line="228" class="code-line">必要に迫られている時、人は最短経路を探す。</p>
<p data-line="230" class="code-line">しかし脳に余力がある時、人は横道を歩く。</p>
<p data-line="232" class="code-line">そして思考拡張は、その横道で起きる。</p>
<h1 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" data-line="234" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" aria-hidden="true"></a> おわりに</h1>
<p data-line="236" class="code-line">今回のJSON Editorは、必要だったから作ったわけではない。</p>
<p data-line="238" class="code-line">以前から必要性は分かっていた。</p>
<p data-line="240" class="code-line">ただ、</p>
<blockquote data-line="242" class="code-line">
<p data-line="242" class="code-line">今やったら楽しそう</p>
</blockquote>
<p data-line="244" class="code-line">と思ったから作った。</p>
<p data-line="246" class="code-line">今振り返ると、それが重要だった気がする。</p>
<p data-line="248" class="code-line">脳に余力があったからこそ、</p>
<p data-line="250" class="code-line">JSON Editorから、</p>
<p data-line="252" class="code-line">No-Code JSON Studioへ。</p>
<p data-line="254" class="code-line">さらに、</p>
<p data-line="256" class="code-line">データフォーマットという概念を超えた差分文化へ。</p>
<p data-line="258" class="code-line">そして思考拡張へ。</p>
<p data-line="260" class="code-line">繋がることができたのだと思う。</p>
<p data-line="262" class="code-line">少なくとも私にとっては、</p>
<p data-line="264" class="code-line">2026年6月13日は、</p>
<blockquote data-line="266" class="code-line">
<p data-line="266" class="code-line">Viewをデータ化した日</p>
</blockquote>
<p data-line="268" class="code-line">であり、</p>
<blockquote data-line="270" class="code-line">
<p data-line="270" class="code-line">データフォーマットを超えて差分を眺められる世界が見えた日</p>
</blockquote>
<p data-line="272" class="code-line">だった。</p>
<hr data-line="274" class="code-line">
<p data-line="276" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/81776b464169de9b8d44cd5a.png?sha=55a0301ae005a07e4985f9065e6c17cdcd898d9c" alt="alt text" class="md-img" loading="lazy"></p>
<p data-line="278" class="code-line">この瞬間、自分でも少し笑ってしまった。</p>
<p data-line="280" class="code-line">FFTログを管理するための画面を作っていたはずが、<br>
気付けば「画面定義JSONを管理する画面」を作っていた。</p>
<p data-line="283" class="code-line">つまり、Viewそのものがデータになっていたのである。</p>
<hr data-line="285" class="code-line">
<p data-line="287" class="code-line">■関連記事</p>
<ul data-line="289" class="code-line">
<li data-line="289" class="code-line">
<p data-line="289" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/e45f0039aaa7b1" target="_blank">思考拡張の5つのレベル——AIと共に、発見し続ける人になるために</a></p>
</li>
<li data-line="290" class="code-line">
<p data-line="290" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/fab815f72f9968" target="_blank">思考拡張の大前提——「AIとの対話は、人間との対話と同じである」</a></p>
</li>
<li data-line="291" class="code-line">
<p data-line="291" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/196760f899a922" target="_blank">思考拡張の設計理論（Draft）——違和感・体験・制約の三つの軸</a></p>
</li>
<li data-line="292" class="code-line">
<p data-line="292" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/aa2c08d08bafa9" target="_blank">思考拡張は、設計できる。 ～AIと話していたら、脳の使い方が変わってきた話～</a></p>
</li>
<li data-line="293" class="code-line">
<p data-line="293" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/8893402839db17" target="_blank">思考拡張の実践理論（Draft） ～AIと話していたら、脳の使い方が変わってきた話～</a></p>
</li>
<li data-line="294" class="code-line">
<p data-line="294" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/6c075a9d23b247" target="_blank">私が考えるAI駆動開発とは——差分・再現性・制約の三つの文化(Draft版)</a></p>
</li>
<li data-line="295" class="code-line">
<p data-line="295" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/35a14399295c8c" target="_blank">思考拡張・ＡＩ駆動開発の免罪符戦術～一度戦闘機に乗ったものは竹槍に戻れない！！～</a></p>
</li>
<li data-line="296" class="code-line">
<p data-line="296" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/8d12318725309e" target="_blank">思考拡張派生理論：設計未提示駆動開発〜設計を渡すな、違和感を渡せ〜</a></p>
</li>
<li data-line="297" class="code-line">
<p data-line="297" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/744060659c21f0" target="_blank">思考拡張派生理論：AIにレビューさせるのではなく、AIの仮説で人間の思考を再起動する</a></p>
</li>
<li data-line="298" class="code-line">
<p data-line="298" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/17da326e608795" target="_blank">思考拡張したければ、まず文脈を育てる —— 「AI差分物語」という小さな実験</a></p>
</li>
<li data-line="299" class="code-line">
<p data-line="299" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/3654a9bbcca652" target="_blank">最大構成からミニマム構成へ——思考は、削ったときに立ち上がる</a></p>
</li>
<li data-line="300" class="code-line">
<p data-line="300" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/84d81cb2c735f2" target="_blank">AI協働とは、優秀だけど忘れっぽいチームメンバーと働くことである</a></p>
</li>
<li data-line="302" class="code-line">
<p data-line="302" class="code-line"><a href="https://zenn.dev/articles/8023bd6f3ef039/edit" target="_blank">ChatGPTに「次これ」と言われ続けた90日間 〜気が付いたらQiitaとZennで100本を超えていた〜</a></p>
</li>
<li data-line="303" class="code-line">
<p data-line="303" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/ai-driven-development-trust-by-review-diff" target="_blank">私が考えるAI駆動開発とは——レビュー差分でAIとの信頼を観測する</a></p>
</li>
<li data-line="304" class="code-line">
<p data-line="304" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/ai-driven-development-ai-test-story" target="_blank">私が考えるAI駆動開発とは — AIテスト物語があるなら設計書は必要ですか？</a></p>
</li>
</ul>
<p data-line="308" class="code-line">この思考拡張の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="311" class="code-line">
<li data-line="311" class="code-line">
<p data-line="311" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></p>
</li>
<li data-line="313" class="code-line">
</ul>
<hr data-line="315" class="code-line">

