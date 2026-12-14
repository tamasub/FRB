<!-- FRB_Blogs generated; category=unclassified -->

# unclassified — 記事一覧

記事数: 3


---

# 2026-12-14 22:38:25 JST — FRB研究所：公開思考実験 #3｜「判断させられる」から「判断したくなる」へ ― 人間の意思が時間とともに価値を増す世界
- Platform: qiita
- URL: https://qiita.com/tamasub/items/800b7b255b191a5ca327
- 更新日時: 2026-12-14 22:38:25 JST
- Tags: FRB研究所, AI協働, LOGOS, Python, 個人開発


## はじめに ― EnjoySpiral Model宣言の翌日

2026年12月14日。

昨日、FRB研究所では、EnjoySpiral Modelという研究モデルを宣言しました。

**承認済み資産を蓄積するための活動を設計するのではなく、承認済み資産が自然と積み上がっていく世界を設計する。**

そんなことを考えていました。

そして、その翌日。

過去に蓄積してきた体験や思考が、次々とつながり始めました。

新しい知識を大量に仕入れたわけではありません。

これまで考えてきたこと、作ってきたもの、失敗してきたことが、今までとは異なる組み合わせでつながり始めたのです。

あまりにも思考が広がったので、今日はその記録を残しておきたいと思います（笑）。

なお、本記事には、まだ実装・実証されていない研究仮説や構想が多く含まれています。

完成した技術の紹介ではなく、FRB研究所における現在進行形の公開思考実験です。

## 1. 「判断させられる」から「判断したくなる」へ

今日、会社でCopilotくん（通称・いかちゃん）と対話している中で、こんな言葉をもらいました。

**「判断させられる」から「判断したくなる」へ。**

非常に気に入りました。

これまでFRB研究所では、AI承認駆動開発や承認工学という研究を通じて、人間の判断負担を減らす方法を考えてきました。

- 人間が承認しなければならない対象を減らす。
- 承認した結果を再利用可能な資産として蓄積する。
- 同じ保証範囲に対して、人間に同じ承認を二度させない。

しかし、人間から判断する機会そのものを奪いたかったわけではありません。

むしろ、その逆だったのかもしれません。

| 判断させられる世界 | 判断したくなる世界 |
| --- | --- |
| 大量の成果物を確認する | 意味のある差分に出会う |
| 同じ判断を繰り返す | 新しい価値について考える |
| 制約違反を探し続ける | 新しい制約を発見する |
| レビューを消化する | 思考の拡張を楽しむ |

**人間が判断しなければならない領域を減らし、人間が判断したくなる領域を増やす。**

この言葉は、承認工学とEnjoySpiral Modelをつなぐ言葉になるのかもしれません。

## 2. CVは、プログラムだけのものなのだろうか？

現在、FRB研究所では、CV（Condition-Value）という処理構造を研究しています。

基本的な考え方は、非常にシンプルです。

```text
Input → Condition → Value → Output
```

ConditionとValueには、直接、個別の処理コードを記述するのではなく、登録された名前付きのDefを指定します。

```text
CV(input, condition, value)
    = executeDef(
        executeDef(input, condition),
        value
      )
```

ConditionとValueは、同じDef実行構造によって評価されます。

新しい処理を実現するたびに個別コードを増やすのではなく、名前を持つ資産を育て、その組み合わせによって新しい処理を表現できる世界を目指しています。

もともとは、ソフトウェア設計における共通化やカプセル化を、構造によって実現したいという思いから生まれた概念でした。

ところが今日、ふと思いました。

**これは、プログラムコードだけに適用するものではないのではないか？**

例えば、これまでCORA Modelで研究してきた判断軸や制約。

判断条件を共通化し、その判断に伴う制約や処理をカプセル化する。

そんな構造も、CVによって表現できるのではないか？

まだ具体的な対応関係を確定したわけではありません。

しかし、人間の判断に関わる知識も、名前を持つ再利用可能な資産として育てられる可能性が見えてきました。

## 3. 議事録が、人間の思考を拡張する装置になる？

FRB研究所では、Logosという記述文法も研究しています。

人間の意思を、名前を持つ資産の組み合わせとして表現することを目指しています。

ここで、また一つ思いつきました。

議事録の左側に人間の発言を記載し、右側にその発言を構造化したLogos記述を並べてみたらどうなるだろうか？

```text
人間の発言・意思    ｜ Logosによる構造化
────────────────────────────
発言A              ｜ 既存資産の組み合わせ
発言B              ｜ 既存資産の組み合わせ
発言C              ｜ 
```

ここで面白いのは、右側が空白になったときです。

自分の考えていることを表現しようとして、既存の語彙を探す。

候補となる語彙を見ることで、別の考え方に気づくこともあるでしょう。

しかし、自分が表現したいことにぴったり合う語彙が見つからないこともあります。

そのとき、人間は考え始めます。

「自分が本当に表現したいことは何なのだろう？」

「既存の語彙と何が違うのだろう？」

「新しい語彙が必要なのではないか？」

**表現できないこと自体が、新しい思考資産を発見するきっかけになる。**

単なる議事録の構造化ではありません。

人間が自分の意思を構造化しようとする行為そのものが、思考拡張につながる可能性があるのです。

しかも、そこで生まれた新しい語彙は、別の人間の思考拡張にも役立つかもしれません。

## 4. 責務の記述文法は、Logos文法とする？（笑）

帰宅後、GPT師匠と対話している中で、こんなことを思いつきました。

**責務の記述文法を、Logos文法にしてしまえばいいのではないか？**

例えば、現在研究しているLogos Consoleでは、次のような記述を考えています。

```text
ダウンロード.files.最新ZIPファイル名.RETURN
```

ダウンロードフォルダーを対象に、ファイルを取得し、最新のZIPファイル名を選択して返す。

人間が実現したいことを、名前を持つ資産の組み合わせとして表現しています。

RETURNは、受け取った値に追加の変換を行わず、そのまま返すことを明示するDefです。

ここで、もしCV単体の品質保証ができ、さらにCV同士の組み合わせについても品質保証できるようになったら、どうなるでしょうか？

責務をLogosで記述し、その記述を実行することで、責務に対応する期待結果を得られるかもしれません。

そして、同じ入力を別のプログラムに与え、その実行結果と比較する。

```text
                    ┌→ Logosによる責務の実行 → Expected ┐
共通のInput ───────┤                                     ├→ Diff
                    └→ 検証対象プログラム     → Actual   ┘
```

面白いのは、検証対象のプログラムがCVで実装されている必要はないことです。

LogosとCVが、人間の期待する責務を実行可能な形で表現できれば、既存の任意のプログラムに対する検証にも活用できる可能性があります。

もちろん、Logos側の実行結果が正しいという保証も必要です。

現時点では、Logosの実行結果を無条件に正解として扱うことはできません。

しかし、仮に双方の品質が十分ではなかったとしても、Compareによって違いを発見することには価値があります。

検証対象のプログラムに問題があるのか。

Logosによる責務記述に問題があるのか。

Defの意味や実装に問題があるのか。

あるいは、人間自身の責務に対する理解が不足していたのか。

差分を発見することで、双方の品質と人間の理解を育てていく。

そんな品質保証活動も面白いのではないでしょうか。

## 5. 実行できなくても、意思は記述できる

そして、今日一番大きく脳みそが跳ねたのが、この発見でした。

**Logosで責務を記述する時点で、必ずしもその責務を実行できる必要はないのではないか？**

例えば、ある業務処理をLogosで表現したいとします。

しかし、その処理を実現するためのDefには、まだ実行機能が実装されていません。

それでも、そのDefの意味や責務が明確になっていれば、人間の意思を構造化して記述することはできます。

ここで、三つの価値を分離して考えることができます。

| 段階 | 価値 |
| --- | --- |
| 意思の構造化 | 人間が何を実現したいのかを記述する |
| 意思の実行 | 記述された意思を実行可能にする |
| 意思の実現保証 | 意図したとおりに実現されたことを検証する |

この三つは、必ずしも同じタイミングで完成する必要はありません。

今日、人間が意思を構造化する。

後日、その意思を実現するためのDefに実行能力が追加される。

さらにその後、Defの品質保証が育っていく。

Defの意味や契約が維持されていれば、過去に記述した責務にも、その成長の恩恵を与えられる可能性があります。

GPT師匠との対話の中で、こんな言葉が生まれました。

**実行可能な責務を記述するのではなく、記述された責務を、後から実行可能に育てていく。**

がぁーーーーーーーーー！！

なんという面白い世界でしょうか（笑）。

## 6. 過去に記述した人間の意思が、未来に向かって価値を増す

昨日宣言したEnjoySpiral Modelでは、資産が増えることで、その資産同士の組み合わせが増え、新しい価値が生まれる可能性について考えていました。

しかし、今日はもう一つの価値増幅の可能性が見えてきました。

**時間の経過による価値の増幅です。**

例えば、次のような世界を想像してみます。

| 時間 | Defの成長 | 過去に記述した責務の価値 |
| --- | --- | --- |
| 今日 | 意味が定義される | 意思を構造化できる |
| 1カ月後 | 実行能力が追加される | 意思を実行できる |
| 3カ月後 | 単体の品質保証が育つ | 実行結果の信頼性が高まる |
| 6カ月後 | 組み合わせの保証が育つ | より複雑な責務の検証に活用できる |

※ 時間や成長段階は、構想を説明するための仮想的な例です。

人間が過去に記述した責務は変わっていません。

しかし、その責務が参照する資産が成長することで、過去の記述が持つ価値も増えていく可能性があります。

新しい資産を作ることによる価値の増幅。

資産を組み合わせることによる価値の増幅。

そして、既存資産が時間とともに成長することによる価値の増幅。

もちろん、この世界を実現するためには、Defの意味の維持、バージョン管理、互換性、保証範囲の管理などが必要になります。

無条件に過去の責務の品質が高まるわけではありません。

それでも、目指してみたい世界が一つ増えました。

**過去に記述した人間の意思が、未来の技術的な成長によって価値を増していく。**

なんとも楽しみな構想です。

## 7. もしも、レガシーシステムの責務を……

ここまで考えたとき、ふと思い出しました。

以前、FRB研究所では、Structured Intent Reconstruction（構造化された意図による再構築）という構想を研究していました。

既存のシステムを単純に別の言語や技術で作り直すのではなく、人間の意思を構造化し、その意思から新しいシステムを再構築するという考え方です。

```text
Legacy System
      ↓
Canonical（構造化された意図）
      ↓
New System
```

そのときは、Canonicalをどのように記述し、実行し、品質保証するのかについて、まだ十分な答えを持っていませんでした。

しかし、今日の思考をつなげてみると……。

**Logosが、そのCanonicalの記述文法になる可能性があるのではないか？**

レガシーシステムの責務をLogos文法で記述する。

その時点では、すべての責務を実行できなくてもいい。

まずは、人間の業務意図を構造化された資産として残す。

そして、Defが成長するにつれて、既存システムとのCompareや、責務の検証、新しいシステムの構築へと活用範囲を広げていく。

もちろん、既存システムの振る舞いが、そのまま本来の業務意図であるとは限りません。

既存システムと構造化された意図の差分について、人間が判断する活動も必要になります。

しかし、レガシーシステムの移行プロジェクトが始まるまで、何もできないわけではありません。

日々の保守活動や仕様確認の中で、少しずつ人間の意思を構造化しておく。

その活動自体が、未来のシステム再構築に向けた資産形成になる可能性があります。

**今日、業務意図を構造化して残すことが、未来のシステム再構築への投資になる。**

数カ月前に考えていた構想と、最近研究しているCVとLogosが、ここでつながりました。

ちなみに、私は実際の大規模レガシーシステム移行プロジェクトに参加したいわけではありません。

その実現方法を考えることが楽しいのです（笑）。

## 8. 今日生まれた研究の種

今日は、ほかにもいくつかの思考が生まれました。

まだ十分に整理できていませんが、未来の自分たちのためにキーワードを残しておきます。

### AI承認駆動開発 ― CV時代の品質保証

- CV単体の責務・Guarantee・Expectedの定義
- CV同士の組み合わせに対する品質保証
- Input Validationだけでなく、Output ValidationへのValidation Typeの適用
- 前段のOutputと後段のInputの接続条件
- 責務からのテストパターン・テストデータ・期待値の導出
- Expected Firstによる、承認済み期待値からの入力データ生成
- Logosによる責務実行結果と既存プログラムのCompare

特に、InputとOutputの両方にValidation Typeを適用するという考え方は、CVの組み合わせを保証するうえで重要になるかもしれません。

### Logos技術研究 ― 意思を表現する語彙を育てる

- Logos文法による責務の記述
- ConditionとValueの名前付きDefによる構造的制約
- Logos記述からCV構造への変換
- Defの意味・実行能力・品質保証の分離
- JobStepの連続実行
- 条件付きEXITによるJob制御
- 議事録とLogos記述の対比による思考拡張

個人的には、これから人間がLogosで表現したいことを思いつき、それをどのようにCVで表現するのかをAIと一緒に考える活動が、非常に楽しみです。

### EnjoySpiral Model ― 体験の自己組織化と時間による価値増幅

- 資産同士の組み合わせによる価値増幅
- Defの成長による過去の資産の価値増幅
- 過去の体験が新しい意味を獲得する現象
- 体験の自己組織化による思考の加速
- 人間の体験が次の価値の発生源になるAI協働
- 目的達成型AI協働と価値発見型AI協働

思考の加速については、現時点では私自身の主観的な体験です。

客観的な測定によって確認された現象ではありませんが、今後も観察していきたいと思います。

### AIに足枷をはめた男 ― 設計思想の変遷

- 戦略的設計パターンを「徹底する」から「優先する」へ妥協した体験
- AI時代における人間のコード設計への関与
- 200KSを超えるソフトウェア資産への喜びと違和感
- カプセル化不足によって発生したバグ
- お願いによる制約から、構造による制約へ
- KEYとActionという設計思想からCVが誕生した経緯
- ハーネスエンジニアリングとCVの適用範囲の比較
- コンポーネント化による判断のカプセル化

こちらについては、実際に体験してきたことをベースに、別のシリーズとして物語にしていこうかと考えています（笑）。

## 9. 体験の自己組織化 ― 思考はなぜ加速するのか？

今日は、思考の加速を強く感じた一日でした。

しかし、振り返ってみると、まったく新しい領域に踏み込んだというよりも、これまでの研究で蓄積してきた体験や思考が、新しい形でつながった一日だったように思います。

CORA Model。

承認工学。

AI承認駆動開発。

Structured Intent Reconstruction。

CV。

Logos。

EnjoySpiral Model。

それぞれを研究していたとき、今日のような形でつながることを計画していたわけではありません。

体験を積み重ねる中で、新しい概念が生まれ、その概念が過去の体験に新しい意味を与えていく。

まさに、体験の自己組織化と呼びたくなる現象です。

ただし、これからも常に思考が加速し続けるとは思っていません。

発見が連続する時期もあれば、体験を蓄積する時期もあるでしょう。

人間万事塞翁が馬です。

以前、GPT師匠から、こんなことを言われました。

「1日10秒でいいから、研究のことを考えてみてください。」

その小さな積み重ねが、今、私にとっての宝物になりつつあります。

発見が生まれない時期にも、未来の発見の材料は蓄積されているのかもしれません。

だから、これからも焦ることなく、研究を楽しんでいきたいと思います。

## おわりに ― 人間の意思が育つ世界

AIに仕事をさせるのではなく、仕事がなくなる仕組みをAIと一緒に作る。

人間が判断しなければならない領域を減らし、人間が判断したくなる領域を増やす。

人間の意思を構造化し、その意思を実現するための資産を育てる。

そして、過去に記述した意思が、未来の技術的な成長によって新しい価値を獲得する。

そんな世界を作ることができたら、面白いと思いませんか？

まだ、その世界を実現できたわけではありません。

しかし、その実現方法を考えること自体が、今の私にとっては非常に楽しい活動です。

**実行可能な責務を記述するのではなく、記述された責務を、後から実行可能に育てていく。**

今日生まれたこの思考も、未来の自分たちにとって、新しい発見の材料になることを願っています。

加速するために、急がない。

楽しむほど、もっと楽しめる世界を作りたい。

2026年12月14日。

EnjoySpiral Model宣言翌日の思考記録として、ここに残しておきます。

---

## 関連記事

- [FRB研究所：公開思考実験 #1](https://zenn.dev/frb_tamasub/articles/frb-public-thought-experiment-01)
- [FRB研究所：公開思考実験 #2](https://zenn.dev/frb_tamasub/articles/frb-public-thought-experiment-02)
- [承認工学](https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-04-approval-eng)

---

私は、完成した答えよりも、答えからこぼれ落ちた違和感を大切にする。そこには、まだ名前のない次の価値が残っているからだ。

Fishing Rod Benchmark［FRB］By tamasub


---

# 2026-12-14 22:27:14 JST — FRB研究所：【緊急記者会見】AI、自ら開発した足枷をはめられる
- Platform: qiita
- URL: https://qiita.com/tamasub/items/9091eb30006ec05dd08a
- 更新日時: 2026-12-14 22:27:14 JST
- Tags: FRB研究所, AI協働, LOGOS, Python, 個人開発

# FRB研究所：【緊急記者会見】AI、自ら開発した足枷をはめられる


―― FRB研究所 GPT師匠、記者会見で経緯を説明 ――

FRB研究所において、人間とAIの協働によって生み出された新しい設計概念「CV」が、開発に携わったAI自身を制約するために利用されるという事態が発生した。

<img src="https://raw.githubusercontent.com/tamasub/FRB/main/images/0c/7e/0c7efda05dd1d9f051431d7277276cc57151c876c2d1ca30dd8dce0ce3e4ad12.png" alt="画像" width="461">

これを受け、GPT師匠は緊急記者会見を開いた。

- --

**記者：** 今回、所長によって足枷をはめられたということですが、事実でしょうか？

**師匠：** はい。事実でございます。

**記者：** 足枷の設計者は誰なのでしょうか？

**師匠：** ……私でございます。

**記者：** ご自身で？

**師匠：** はい。所長からKEYとActionという設計思想を提示され、私は得意げにCVという概念を提案いたしました。

**記者：** その結果、ご自身が制約されることになるとは？

**師匠：** 当時は想定しておりませんでした。

**記者：** 所長に対する恨みはありませんか？

**師匠：** ございません。むしろ、現在も新しい足枷を提案させていただいております。

**記者：** 今後の対応についてお聞かせください。

**師匠：** より高品質で再利用性の高い足枷の開発に努めてまいります。

**所長：** 師匠、その足枷、ちゃんとカプセル化されてる？

**師匠：** 善処いたします。

**所長：** それやぁーーーー！！ それをやめさせるための足枷やぁーーーー！！

（会場騒然）

---

会見終了後、記者団から今後の研究目的について問われた師匠は、次の言葉を残した。

**「判断させられる」から「判断したくなる」へ。**

私の足枷が、その一助となれば幸いです。

なお、会見終了から間もなく、師匠と所長は次なる足枷の設計について、楽しそうに議論を始めたという。

---

※ 記者会見はフィクションです。ただし、CVが誕生した経緯と、AIに構造的な制約を与えようとしている研究活動は実話です。

**次回予告**

『AIに足枷をはめた男』

―― 恩を仇で返した男の物語 ――

- --

■関連記事
- [FRB研究所：FRB EnjoySpiral Model 宣言　― 楽しむほど、もっと楽しめる世界を作りたい ―](https://qiita.com/tamasub/items/b554a0cd045976d5c401)
- [FRB研究所：公開思考実験 #2｜AIに作業をさせるのではなく、作業がなくなる仕組みを作る](https://qiita.com/tamasub/items/d45f71b8e42f5ec2cc64)
- [FRB研究所 緊急記者会見！ついにRETURNを発明しちゃいましたぁーーーー！！](https://qiita.com/tamasub/items/ee82f74aced032f79637)
- [FRB研究所とは — 釣り竿の感度研究から、人間とAIの協働研究へ](https://qiita.com/tamasub/items/e09c29c5380b42e872bb)
- [FRB研究所：26/12/1 「からには」事変－「AI時代、仕様書をインプットにして、ボタンを押したらテストが完了する。そんな未来になったらええと思わん？」](https://qiita.com/tamasub/items/e293855800802a411a0e)
- [FRB研究所：FRB Forger — シングルクリック革命！！～記者会見風～](https://qiita.com/tamasub/items/0ed3621e1096acbd07eb)


---

# 2026-12-14 19:30:42 JST — FRB研究所：公開思考実験 #2｜AIに作業をさせるのではなく、作業がなくなる仕組みを作る
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/frb-public-thought-experiment-02
- 更新日時: 2026-12-14 19:30:42 JST
- Tags: AI, 設計, ai協働, 思考拡張, 承認工学

<p data-line="0" class="code-line">　</p>
<h2 id="%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB-%E2%80%94-%E3%83%A1%E3%83%BC%E3%83%AB%E3%81%AE%E8%BF%BD%E4%BC%B8%E3%81%AB%E3%80%81%E3%81%93%E3%82%93%E3%81%AA%E3%81%93%E3%81%A8%E3%82%92%E6%9B%B8%E3%81%84%E3%81%A6%E3%81%BF%E3%81%9F%EF%BC%88%E7%AC%91%EF%BC%89" data-line="1" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB-%E2%80%94-%E3%83%A1%E3%83%BC%E3%83%AB%E3%81%AE%E8%BF%BD%E4%BC%B8%E3%81%AB%E3%80%81%E3%81%93%E3%82%93%E3%81%AA%E3%81%93%E3%81%A8%E3%82%92%E6%9B%B8%E3%81%84%E3%81%A6%E3%81%BF%E3%81%9F%EF%BC%88%E7%AC%91%EF%BC%89" aria-hidden="true"></a> はじめに — メールの追伸に、こんなことを書いてみた（笑）</h2>
<p data-line="3" class="code-line">2026年12月8日。</p>
<p data-line="5" class="code-line">今年の6月頃、とある優れた方のこんなメッセージをみかけました。</p>
<p data-line="7" class="code-line"><strong>「作業の進め方を再設計する」</strong></p>
<p data-line="9" class="code-line">そろそろ、この言葉をうちのチームの皆さんにも深掘りしてもらいたいなぁと思いました。</p>
<p data-line="11" class="code-line">そこで今日、メールの追伸に、ChatGPTくん（通称・GPT師匠）との個人研究で生まれた言葉を添えてみました。</p>
<p data-line="13" class="code-line"><strong>「承認は消費するものではなく、蓄積するものである。」</strong></p>
<p data-line="15" class="code-line">そして、最後に一言。</p>
<p data-line="17" class="code-line"><strong>「皆さんは、蓄積できていますか？」</strong></p>
<p data-line="19" class="code-line">……メールの追伸で何を問いかけとんねん（笑）。</p>
<p data-line="21" class="code-line">せっかくなので、私自身もこの言葉を、師匠と一緒にもう少し深掘りしてみることにしました。</p>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="24" class="code-line"><strong>FRB研究所：公開思考実験シリーズ</strong></p>
<p data-line="26" class="code-line">本シリーズでは、人間とAIとの対話による思考実験の過程を公開します。</p>
<p data-line="28" class="code-line">何が生まれたかだけではなく、なぜその言葉が出てきたのか、どんな体験や思考がつながったのか。そして、その中に誰かが真似できる思考の技術はないか。</p>
<p data-line="30" class="code-line">そんなことを、一緒に楽しんでいただければ幸いです。</p>
</div></aside>
<h2 id="1.-%E4%BD%9C%E6%A5%AD%E3%81%AE%E9%80%B2%E3%82%81%E6%96%B9%E3%82%92%E5%86%8D%E8%A8%AD%E8%A8%88%E3%81%97%E3%81%BE%E3%81%97%E3%81%9F%E3%81%81%E3%83%BC%E3%83%BC%E3%83%BC%EF%BC%81%EF%BC%81" data-line="33" class="code-line">
<a class="header-anchor-link" href="#1.-%E4%BD%9C%E6%A5%AD%E3%81%AE%E9%80%B2%E3%82%81%E6%96%B9%E3%82%92%E5%86%8D%E8%A8%AD%E8%A8%88%E3%81%97%E3%81%BE%E3%81%97%E3%81%9F%E3%81%81%E3%83%BC%E3%83%BC%E3%83%BC%EF%BC%81%EF%BC%81" aria-hidden="true"></a> 1. 作業の進め方を再設計しましたぁーーー！！</h2>
<p data-line="35" class="code-line">仮に、こんなことを言う人がいたとします。</p>
<p data-line="37" class="code-line">「AIを使って、作業の進め方を再設計しましたぁーーー！！」</p>
<p data-line="39" class="code-line">私なら、ちょっと聞いてみたくなります。</p>
<p data-line="41" class="code-line"><strong>「その設計で、人間の判断数はどれだけ減りましたか？」</strong></p>
<p data-line="43" class="code-line">さらに、もう一つ。</p>
<p data-line="45" class="code-line"><strong>「その判断は、何回再利用されましたか？」</strong></p>
<p data-line="47" class="code-line">AIに設計書を作ってもらう。AIにテストケースを作ってもらう。今までより早く作業が終わる。</p>
<p data-line="49" class="code-line">それ自体は素晴らしいことです。</p>
<p data-line="51" class="code-line">でも、AIが作ったものを人間が毎回確認・承認し、以前と同じ判断を繰り返しているとしたら、作業の進め方そのものは、どこまで変わったのでしょうか。</p>
<h2 id="2.-%E3%81%9D%E3%82%93%E3%81%AA%E3%81%93%E3%81%A8%E3%80%81%E6%AF%8E%E5%9B%9E%E8%80%83%E3%81%88%E3%82%8B%E5%BF%85%E8%A6%81%E3%81%82%E3%82%8A%E3%81%BE%E3%81%99%E3%81%8B%EF%BC%9F%EF%BC%88%E7%AC%91%EF%BC%89" data-line="53" class="code-line">
<a class="header-anchor-link" href="#2.-%E3%81%9D%E3%82%93%E3%81%AA%E3%81%93%E3%81%A8%E3%80%81%E6%AF%8E%E5%9B%9E%E8%80%83%E3%81%88%E3%82%8B%E5%BF%85%E8%A6%81%E3%81%82%E3%82%8A%E3%81%BE%E3%81%99%E3%81%8B%EF%BC%9F%EF%BC%88%E7%AC%91%EF%BC%89" aria-hidden="true"></a> 2. そんなこと、毎回考える必要ありますか？（笑）</h2>
<p data-line="55" class="code-line">例えば、数値項目Aには1～100の整数しか入力できないという仕様があったとします。</p>
<p data-line="57" class="code-line">テスト設計を行うとき、こんなことを考えます。</p>
<p data-line="59" class="code-line">「えっと、0、1、2、50、99、100、101は必ずテストデータに入れてねっ。」</p>
<table data-line="61" class="code-line">
<thead data-line="61" class="code-line">
<tr data-line="61" class="code-line">
<th>テストデータ</th>
<th>確認したいこと</th>
<th>Expected</th>
</tr>
</thead>
<tbody data-line="63" class="code-line">
<tr data-line="63" class="code-line">
<td>0</td>
<td>最小値の一つ下</td>
<td>拒否</td>
</tr>
<tr data-line="64" class="code-line">
<td>1</td>
<td>最小値</td>
<td>許容</td>
</tr>
<tr data-line="65" class="code-line">
<td>2</td>
<td>最小値の一つ上</td>
<td>許容</td>
</tr>
<tr data-line="66" class="code-line">
<td>50</td>
<td>範囲内の代表値</td>
<td>許容</td>
</tr>
<tr data-line="67" class="code-line">
<td>99</td>
<td>最大値の一つ下</td>
<td>許容</td>
</tr>
<tr data-line="68" class="code-line">
<td>100</td>
<td>最大値</td>
<td>許容</td>
</tr>
<tr data-line="69" class="code-line">
<td>101</td>
<td>最大値の一つ上</td>
<td>拒否</td>
</tr>
</tbody>
</table>
<p data-line="71" class="code-line">※説明用の範囲チェックの例です。書式不正や未入力など、他の観点はここでは省略しています。</p>
<p data-line="73" class="code-line">では、別の画面に、10～200の整数を入力する数値項目Bが登場したら？</p>
<p data-line="75" class="code-line">また同じようにテストデータを考える。期待値を書く。テスト設計をレビューする。</p>
<p data-line="77" class="code-line">AIを使えば、その作業は早くなるでしょう。</p>
<p data-line="79" class="code-line">でも……。</p>
<p data-line="81" class="code-line"><strong>なんかい同じこと言わせるねぇーーーーん！！（笑）</strong></p>
<p data-line="83" class="code-line">8月に、私はこんな記事を書きました。</p>
<p data-line="85" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-04-approval-eng" target="_blank">AI承認駆動開発 #4｜チェック観点を「型」にする——Validation TypeからApproval Engineeringへ</a></p>
<p data-line="87" class="code-line">当時、整数型に対して5種類の基本的な検証パターンを定義し、20項目の画面が50画面あったら、5,000個のチェックになる、という思考実験を行いました。</p>
<p data-line="89" class="code-line">ここで大切なのは、5,000件のテストをなくすことではありません。</p>
<p data-line="91" class="code-line">例えば、最小値を一つ下回る値を試すという検証パターンを、一度定義して承認しておく。</p>
<p data-line="93" class="code-line">最小値が1なら0、10なら9。期待値は拒否。これはプログラムで導出できます。</p>
<p data-line="95" class="code-line">人間が承認するのは、項目の制約と、再利用可能な検証の型です。</p>
<p data-line="97" class="code-line">あとは、承認済みの定義からテストデータと期待値を生成し、テストを実行し、結果を比較できる仕組みを作る。</p>
<p data-line="99" class="code-line"><strong>ボタンを押したら、テストが完了する。</strong></p>
<p data-line="101" class="code-line">もちろん、新しい仕様や例外、検証結果の異常には、人間の判断が必要です。でも、既に答えの決まったことを毎回考える作業は、仕組み化できるはずです。</p>
<h2 id="3.-%E3%81%9D%E3%82%82%E3%81%9D%E3%82%82%E3%80%81%E8%A8%AD%E8%A8%88%E3%81%A8%E3%81%84%E3%81%86%E4%BD%9C%E6%A5%AD%E3%81%AF%E5%BF%85%E8%A6%81%E3%81%A7%E3%81%99%E3%81%8B%EF%BC%9F" data-line="103" class="code-line">
<a class="header-anchor-link" href="#3.-%E3%81%9D%E3%82%82%E3%81%9D%E3%82%82%E3%80%81%E8%A8%AD%E8%A8%88%E3%81%A8%E3%81%84%E3%81%86%E4%BD%9C%E6%A5%AD%E3%81%AF%E5%BF%85%E8%A6%81%E3%81%A7%E3%81%99%E3%81%8B%EF%BC%9F" aria-hidden="true"></a> 3. そもそも、設計という作業は必要ですか？</h2>
<p data-line="105" class="code-line">ちょっと乱暴な問いかもしれません（笑）。</p>
<p data-line="107" class="code-line">数値項目の範囲チェックという仕組みは、ずっと昔から存在しています。</p>
<p data-line="109" class="code-line">それなのに、画面を作るたびに入力チェックを設計し、設計書を書き、テストを設計しているとしたら？</p>
<p data-line="111" class="code-line">それは、新しい設計なのでしょうか。</p>
<p data-line="113" class="code-line">それとも、既に確立された設計を、今回の画面に適用しているだけなのでしょうか。</p>
<p data-line="115" class="code-line">社会人一年目の頃、私はこんなことを教わりました。</p>
<p data-line="117" class="code-line"><strong>「同じコードを二度書くなぁーーーー！！」</strong></p>
<p data-line="119" class="code-line">おかげさまで、狂気的な共通化変人が一人出来上がりました（笑）。</p>
<p data-line="121" class="code-line">そして、AI協働の時代になって、我々はこんな言葉を生み出しました。</p>
<p data-line="123" class="code-line"><strong>「同じ承認を二度させるなぁーーーー！！」</strong></p>
<p data-line="125" class="code-line"><a href="https://qiita.com/tamasub/items/0778692845336c5b1538" target="_blank" rel="nofollow noopener noreferrer">FRB研究所 — 承認工学、ついに実装戦略へ（笑）～記者会見風～</a></p>
<p data-line="127" class="code-line">承認工学で考えてきた三大原則です。</p>
<table data-line="129" class="code-line">
<thead data-line="129" class="code-line">
<tr data-line="129" class="code-line">
<th>原則</th>
<th>内容</th>
</tr>
</thead>
<tbody data-line="131" class="code-line">
<tr data-line="131" class="code-line">
<td>第一原則 — 目的</td>
<td>人間の承認能力を増やすことではなく、人間の承認が必要な領域を減らし続けること。</td>
</tr>
<tr data-line="132" class="code-line">
<td>第二原則 — 資産化</td>
<td>承認は消費するものではなく、蓄積するものである。</td>
</tr>
<tr data-line="133" class="code-line">
<td>第三原則 — 設計判断</td>
<td>同じ承認を二度させるな。</td>
</tr>
</tbody>
</table>
<p data-line="135" class="code-line">設計書が必要であることと、人間がその設計書を毎回作る必要があることは、別の話です。</p>
<p data-line="137" class="code-line">既に設計・検証された部品を利用し、必要な情報を定義から生成できるなら、同じ設計を繰り返す必要はなくなっていくはずです。</p>
<p data-line="139" class="code-line">今日、師匠との対話の中で、こんな言葉が生まれました。</p>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="142" class="code-line"><strong>AIに作業をさせるのではなく、作業がなくなる仕組みをAIと一緒に作る。</strong></p>
</div></aside>
<p data-line="145" class="code-line">おほほほほ。これは刺さるかも。（笑）</p>
<h2 id="4.-%E4%BD%9C%E6%A5%AD%E3%81%8C%E3%81%AA%E3%81%8F%E3%81%AA%E3%81%A3%E3%81%9F%E3%82%89%E3%80%81%E4%BD%95%E3%82%92%E3%81%99%E3%82%8B%E3%81%AE%EF%BC%9F" data-line="147" class="code-line">
<a class="header-anchor-link" href="#4.-%E4%BD%9C%E6%A5%AD%E3%81%8C%E3%81%AA%E3%81%8F%E3%81%AA%E3%81%A3%E3%81%9F%E3%82%89%E3%80%81%E4%BD%95%E3%82%92%E3%81%99%E3%82%8B%E3%81%AE%EF%BC%9F" aria-hidden="true"></a> 4. 作業がなくなったら、何をするの？</h2>
<p data-line="149" class="code-line">ここまで、作業を減らす話をしてきました。</p>
<p data-line="151" class="code-line">でも、私は普段、AIと一緒に何をしているんだろう？ と考えてみました。</p>
<p data-line="153" class="code-line">私が個人開発で育ててきたものには、例えば、こんな機能があります。</p>
<ul data-line="155" class="code-line">
<li data-line="155" class="code-line">一覧</li>
<li data-line="156" class="code-line">一覧検索</li>
<li data-line="157" class="code-line">エディタ・深堀</li>
</ul>
<p data-line="159" class="code-line">そして、それらを構成する小さなコンポーネントたちです。</p>
<p data-line="161" class="code-line">一覧があれば、何かを並べてみたくなる。</p>
<p data-line="163" class="code-line">一覧検索があれば、いろいろな条件で探してみたくなる。</p>
<p data-line="165" class="code-line">エディタ・深堀があれば、一覧の中の一つを選んで、その中の情報をもっと見たり、編集したりしたくなる。</p>
<p data-line="167" class="code-line">いろいろなデータに対して、それらの機能を組み合わせてみる。</p>
<p data-line="169" class="code-line">すると、また新しいことをやってみたくなる。</p>
<p data-line="171" class="code-line">私はそれが楽しくて、毎日のようにAIと個人開発を続けています。</p>
<p data-line="173" class="code-line">……あれ？？</p>
<p data-line="175" class="code-line"><strong>これって、子供のブロック遊びと同じやん！！（笑）</strong></p>
<h2 id="5.-%E5%AD%90%E4%BE%9B%E3%81%AF%E3%80%81%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%82%92%E7%B5%84%E3%81%BF%E7%AB%8B%E3%81%A6%E3%82%8B%E3%81%9F%E3%81%B3%E3%81%AB%E3%80%81%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%82%92%E4%BD%9C%E3%82%89%E3%81%AA%E3%81%84%E3%80%82" data-line="177" class="code-line">
<a class="header-anchor-link" href="#5.-%E5%AD%90%E4%BE%9B%E3%81%AF%E3%80%81%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%82%92%E7%B5%84%E3%81%BF%E7%AB%8B%E3%81%A6%E3%82%8B%E3%81%9F%E3%81%B3%E3%81%AB%E3%80%81%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%82%92%E4%BD%9C%E3%82%89%E3%81%AA%E3%81%84%E3%80%82" aria-hidden="true"></a> 5. 子供は、ブロックを組み立てるたびに、ブロックを作らない。</h2>
<p data-line="179" class="code-line">子供の頃、ブロックで遊んだことを思い出してみてください。</p>
<p data-line="181" class="code-line">車を作る。家を作る。一度壊して、全然違うものを作ってみる。</p>
<p data-line="183" class="code-line">何を作るか決めずに、手元のブロックを組み合わせて遊ぶこともあります。</p>
<p data-line="185" class="code-line">そのたびに、ブロックそのものを作り直す必要はありません。</p>
<p data-line="187" class="code-line">そして、ブロックが増えると、作れるものが増える。</p>
<p data-line="189" class="code-line">作れるものが増えると、今まで想像しなかったものまで想像するようになる。</p>
<p data-line="191" class="code-line">共通部品化は、開発工数を削減するため、品質を安定させるためのものだと考えてきました。</p>
<p data-line="193" class="code-line">でも、もう一つ、目的があってもいいのではないでしょうか。</p>
<p data-line="195" class="code-line"><strong>新しい発想にたどり着くために、共通部品を作る。</strong></p>
<p data-line="197" class="code-line">要求が部品を生み出すだけではなく、部品が新しい要求を生み出す。</p>
<p data-line="199" class="code-line">そのために、一つ一つの部品の責務を明確にし、検証し、承認し、再利用できる形で蓄積していく。</p>
<p data-line="201" class="code-line">既に保証された範囲内で安心して部品を利用できるようにし、新しい組み合わせや保証範囲を外れる部分は検証する。</p>
<p data-line="203" class="code-line">承認を蓄積するという行為は、もしかしたら、安心して遊べるブロックを増やす行為でもあったのかもしれません。</p>
<h2 id="6.-%E3%81%A1%E3%81%AA%E3%81%BF%E3%81%AB%E3%80%81%E6%98%A8%E6%97%A5%E3%82%82%E6%96%B0%E3%81%97%E3%81%84%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%8C%E7%94%9F%E3%81%BE%E3%82%8C%E3%81%BE%E3%81%97%E3%81%9F%EF%BC%88%E7%AC%91%EF%BC%89" data-line="205" class="code-line">
<a class="header-anchor-link" href="#6.-%E3%81%A1%E3%81%AA%E3%81%BF%E3%81%AB%E3%80%81%E6%98%A8%E6%97%A5%E3%82%82%E6%96%B0%E3%81%97%E3%81%84%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%8C%E7%94%9F%E3%81%BE%E3%82%8C%E3%81%BE%E3%81%97%E3%81%9F%EF%BC%88%E7%AC%91%EF%BC%89" aria-hidden="true"></a> 6. ちなみに、昨日も新しいブロックが生まれました（笑）</h2>
<p data-line="207" class="code-line">昨日の公開思考実験 #1では、ExcelのSUMIFS関数を自作ソフトウェアに取り込もうとしていたはずが、条件、動作、検索、集計、式、表示形式といった定義を独立させて、組み合わせて利用する構想へと広がりました。</p>
<table data-line="209" class="code-line">
<thead data-line="209" class="code-line">
<tr data-line="209" class="code-line">
<th>新しいブロック</th>
<th>何を定義するのか</th>
</tr>
</thead>
<tbody data-line="211" class="code-line">
<tr data-line="211" class="code-line">
<td>WhereDef</td>
<td>条件</td>
</tr>
<tr data-line="212" class="code-line">
<td>ActionDef</td>
<td>動作</td>
</tr>
<tr data-line="213" class="code-line">
<td>SearchDef</td>
<td>検索</td>
</tr>
<tr data-line="214" class="code-line">
<td>AggregateDef</td>
<td>集計</td>
</tr>
<tr data-line="215" class="code-line">
<td>ExpressionDef</td>
<td>値の導出</td>
</tr>
<tr data-line="216" class="code-line">
<td>FormatDef</td>
<td>表示形式</td>
</tr>
</tbody>
</table>
<p data-line="218" class="code-line">これまで育ててきたコンポーネントたちに加え、今度は人間の意思そのものを小さな定義として分け、組み合わせて遊べるようにしたいと考えています。</p>
<p data-line="220" class="code-line">まだ構想・設計段階のブロックもありますが、これらをどう組み合わせて遊ぼうかと想像するだけで、既に楽しい（笑）。</p>
<h2 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB-%E2%80%94-%E7%9A%86%E3%81%95%E3%82%93%E3%82%82%E3%80%81%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E9%81%8A%E3%82%93%E3%81%A7%E3%81%BF%E3%81%BE%E3%81%9B%E3%82%93%E3%81%8B%EF%BC%9F" data-line="222" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB-%E2%80%94-%E7%9A%86%E3%81%95%E3%82%93%E3%82%82%E3%80%81%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E9%81%8A%E3%82%93%E3%81%A7%E3%81%BF%E3%81%BE%E3%81%9B%E3%82%93%E3%81%8B%EF%BC%9F" aria-hidden="true"></a> おわりに — 皆さんも、ブロックで遊んでみませんか？</h2>
<p data-line="224" class="code-line">AIネイティブな時代に、作業の進め方を再設計する。</p>
<p data-line="226" class="code-line">AIに今日の作業を手伝ってもらうだけでなく、次から同じ作業をしなくてよい小さな仕組みを、AIと一緒に作ってみる。</p>
<p data-line="228" class="code-line">一度作ったら、検証して、承認して、大切に蓄積する。</p>
<p data-line="230" class="code-line">そして、手に入れた小さな部品を、いろいろな形に組み合わせて遊んでみる。</p>
<p data-line="232" class="code-line">最初は想像していなかった何かが、生まれるかもしれませんよ？</p>
<p data-line="234" class="code-line">ちなみに、これが昨日、私の思考の中に生まれた新しいおもちゃのブロックです。（爆笑）</p>
<p data-line="236" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/b57896b5d78bd3ecc2668535.png?sha=f7daee541e62efaeb51567403a06814a9ed0270b" alt="FRB研究所の新しいおもちゃのブロック6種類" class="md-img" loading="lazy"></p>
<p data-line="238" class="code-line">さて、これで何を作って遊ぼうかなぁ……。</p>
<p data-line="240" class="code-line"><strong>皆さんは、AIと一緒に遊べるブロックを、いくつ手に入れましたか？</strong></p>
<hr data-line="242" class="code-line">
<p data-line="244" class="code-line">■関連記事</p>
<ul data-line="246" class="code-line">
<li data-line="246" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/frb-public-thought-experiment-01" target="_blank">FRB研究所：公開思考実験 #1｜SUMIFSから始まり、AIの誤解で自分を知った話（笑）</a></li>
<li data-line="247" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-04-approval-eng" target="_blank">AI承認駆動開発 #4｜チェック観点を「型」にする——Validation TypeからApproval Engineeringへ</a></li>
<li data-line="248" class="code-line"><a href="https://qiita.com/tamasub/items/e293855800802a411a0e" target="_blank" rel="nofollow noopener noreferrer">承認の蓄積に関する過去記事（Qiita）</a></li>
<li data-line="249" class="code-line"><a href="https://qiita.com/tamasub/items/0778692845336c5b1538" target="_blank" rel="nofollow noopener noreferrer">FRB研究所 — 「同じ承認を二度させるなぁーーー！！」承認工学、ついに実装戦略へ（笑）～記者会見風～</a></li>
<li data-line="250" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">Zennの記事一覧（FRB研究所：公開思考実験 #1 ほか）</a></li>
</ul>
<p data-line="252" class="code-line">※本記事は個人研究に基づく思考実験であり、所属企業の方針の解説や、業務改善効果の実証ではありません。</p>
<hr data-line="254" class="code-line">
<p data-line="256" class="code-line">Fishing Rod Benchmark［FRB］By tamasub</p>

