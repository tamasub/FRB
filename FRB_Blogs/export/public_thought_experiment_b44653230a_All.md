<!-- FRB_Blogs generated; category=public_thought_experiment -->

# public_thought_experiment — 記事一覧

記事数: 2


---

# 2026-12-12 19:28:54 JST — FRB研究所：公開思考実験 #2｜AIに作業をさせるのではなく、作業がなくなる仕組みを作る
- Platform: qiita
- URL: https://qiita.com/tamasub/items/d45f71b8e42f5ec2cc64
- 更新日時: 2026-12-12 19:28:54 JST
- Tags: FRB研究所, 公開思考実験, AI協働, 個人開発, Python

## はじめに — メールの追伸に、こんなことを書いてみた（笑）

2026年12月8日。

今年の6月頃、とある優れた方のこんなメッセージをみかけました。

**「作業の進め方を再設計する」**

そろそろ、この言葉をうちのチームの皆さんにも深掘りしてもらいたいなぁと思いました。

そこで今日、メールの追伸に、ChatGPTくん（通称・GPT師匠）との個人研究で生まれた言葉を添えてみました。

**「承認は消費するものではなく、蓄積するものである。」**

そして、最後に一言。

**「皆さんは、蓄積できていますか？」**

……メールの追伸で何を問いかけとんねん（笑）。

せっかくなので、私自身もこの言葉を、師匠と一緒にもう少し深掘りしてみることにしました。

:::message
**FRB研究所：公開思考実験シリーズ**

本シリーズでは、人間とAIとの対話による思考実験の過程を公開します。

何が生まれたかだけではなく、なぜその言葉が出てきたのか、どんな体験や思考がつながったのか。そして、その中に誰かが真似できる思考の技術はないか。

そんなことを、一緒に楽しんでいただければ幸いです。
:::

## 1. 作業の進め方を再設計しましたぁーーー！！

仮に、こんなことを言う人がいたとします。

「AIを使って、作業の進め方を再設計しましたぁーーー！！」

私なら、ちょっと聞いてみたくなります。

**「その設計で、人間の判断数はどれだけ減りましたか？」**

さらに、もう一つ。

**「その判断は、何回再利用されましたか？」**

AIに設計書を作ってもらう。AIにテストケースを作ってもらう。今までより早く作業が終わる。

それ自体は素晴らしいことです。

でも、AIが作ったものを人間が毎回確認・承認し、以前と同じ判断を繰り返しているとしたら、作業の進め方そのものは、どこまで変わったのでしょうか。

## 2. そんなこと、毎回考える必要ありますか？（笑）

例えば、数値項目Aには1～100の整数しか入力できないという仕様があったとします。

テスト設計を行うとき、こんなことを考えます。

「えっと、0、1、2、50、99、100、101は必ずテストデータに入れてねっ。」

| テストデータ | 確認したいこと | Expected |
| --- | --- | --- |
| 0 | 最小値の一つ下 | 拒否 |
| 1 | 最小値 | 許容 |
| 2 | 最小値の一つ上 | 許容 |
| 50 | 範囲内の代表値 | 許容 |
| 99 | 最大値の一つ下 | 許容 |
| 100 | 最大値 | 許容 |
| 101 | 最大値の一つ上 | 拒否 |

※説明用の範囲チェックの例です。書式不正や未入力など、他の観点はここでは省略しています。

では、別の画面に、10～200の整数を入力する数値項目Bが登場したら？

また同じようにテストデータを考える。期待値を書く。テスト設計をレビューする。

AIを使えば、その作業は早くなるでしょう。

でも……。

**なんかい同じこと言わせるねぇーーーーん！！（笑）**

8月に、私はこんな記事を書きました。

[AI承認駆動開発 #4｜チェック観点を「型」にする——Validation TypeからApproval Engineeringへ](https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-04-approval-eng)

当時、整数型に対して5種類の基本的な検証パターンを定義し、20項目の画面が50画面あったら、5,000個のチェックになる、という思考実験を行いました。

ここで大切なのは、5,000件のテストをなくすことではありません。

例えば、最小値を一つ下回る値を試すという検証パターンを、一度定義して承認しておく。

最小値が1なら0、10なら9。期待値は拒否。これはプログラムで導出できます。

人間が承認するのは、項目の制約と、再利用可能な検証の型です。

あとは、承認済みの定義からテストデータと期待値を生成し、テストを実行し、結果を比較できる仕組みを作る。

**ボタンを押したら、テストが完了する。**

もちろん、新しい仕様や例外、検証結果の異常には、人間の判断が必要です。でも、既に答えの決まったことを毎回考える作業は、仕組み化できるはずです。

## 3. そもそも、設計という作業は必要ですか？

ちょっと乱暴な問いかもしれません（笑）。

数値項目の範囲チェックという仕組みは、ずっと昔から存在しています。

それなのに、画面を作るたびに入力チェックを設計し、設計書を書き、テストを設計しているとしたら？

それは、新しい設計なのでしょうか。

それとも、既に確立された設計を、今回の画面に適用しているだけなのでしょうか。

社会人一年目の頃、私はこんなことを教わりました。

**「同じコードを二度書くなぁーーーー！！」**

おかげさまで、狂気的な共通化変人が一人出来上がりました（笑）。

そして、AI協働の時代になって、我々はこんな言葉を生み出しました。

**「同じ承認を二度させるなぁーーーー！！」**

[FRB研究所 — 承認工学、ついに実装戦略へ（笑）～記者会見風～](https://qiita.com/tamasub/items/0778692845336c5b1538)

承認工学で考えてきた三大原則です。

| 原則 | 内容 |
| --- | --- |
| 第一原則 — 目的 | 人間の承認能力を増やすことではなく、人間の承認が必要な領域を減らし続けること。 |
| 第二原則 — 資産化 | 承認は消費するものではなく、蓄積するものである。 |
| 第三原則 — 設計判断 | 同じ承認を二度させるな。 |

設計書が必要であることと、人間がその設計書を毎回作る必要があることは、別の話です。

既に設計・検証された部品を利用し、必要な情報を定義から生成できるなら、同じ設計を繰り返す必要はなくなっていくはずです。

今日、師匠との対話の中で、こんな言葉が生まれました。

:::message
**AIに作業をさせるのではなく、作業がなくなる仕組みをAIと一緒に作る。**
:::

おほほほほ。これは刺さるかも。（笑）

## 4. 作業がなくなったら、何をするの？

ここまで、作業を減らす話をしてきました。

でも、私は普段、AIと一緒に何をしているんだろう？ と考えてみました。

私が個人開発で育ててきたものには、例えば、こんな機能があります。

- 一覧
- 一覧検索
- エディタ・深堀

そして、それらを構成する小さなコンポーネントたちです。

一覧があれば、何かを並べてみたくなる。

一覧検索があれば、いろいろな条件で探してみたくなる。

エディタ・深堀があれば、一覧の中の一つを選んで、その中の情報をもっと見たり、編集したりしたくなる。

いろいろなデータに対して、それらの機能を組み合わせてみる。

すると、また新しいことをやってみたくなる。

私はそれが楽しくて、毎日のようにAIと個人開発を続けています。

……あれ？？

**これって、子供のブロック遊びと同じやん！！（笑）**

## 5. 子供は、ブロックを組み立てるたびに、ブロックを作らない。

子供の頃、ブロックで遊んだことを思い出してみてください。

車を作る。家を作る。一度壊して、全然違うものを作ってみる。

何を作るか決めずに、手元のブロックを組み合わせて遊ぶこともあります。

そのたびに、ブロックそのものを作り直す必要はありません。

そして、ブロックが増えると、作れるものが増える。

作れるものが増えると、今まで想像しなかったものまで想像するようになる。

共通部品化は、開発工数を削減するため、品質を安定させるためのものだと考えてきました。

でも、もう一つ、目的があってもいいのではないでしょうか。

**新しい発想にたどり着くために、共通部品を作る。**

要求が部品を生み出すだけではなく、部品が新しい要求を生み出す。

そのために、一つ一つの部品の責務を明確にし、検証し、承認し、再利用できる形で蓄積していく。

既に保証された範囲内で安心して部品を利用できるようにし、新しい組み合わせや保証範囲を外れる部分は検証する。

承認を蓄積するという行為は、もしかしたら、安心して遊べるブロックを増やす行為でもあったのかもしれません。

## 6. ちなみに、昨日も新しいブロックが生まれました（笑）

昨日の公開思考実験 #1では、ExcelのSUMIFS関数を自作ソフトウェアに取り込もうとしていたはずが、条件、動作、検索、集計、式、表示形式といった定義を独立させて、組み合わせて利用する構想へと広がりました。

| 新しいブロック | 何を定義するのか |
| --- | --- |
| WhereDef | 条件 |
| ActionDef | 動作 |
| SearchDef | 検索 |
| AggregateDef | 集計 |
| ExpressionDef | 値の導出 |
| FormatDef | 表示形式 |

これまで育ててきたコンポーネントたちに加え、今度は人間の意思そのものを小さな定義として分け、組み合わせて遊べるようにしたいと考えています。

まだ構想・設計段階のブロックもありますが、これらをどう組み合わせて遊ぼうかと想像するだけで、既に楽しい（笑）。

## おわりに — 皆さんも、ブロックで遊んでみませんか？

AIネイティブな時代に、作業の進め方を再設計する。

AIに今日の作業を手伝ってもらうだけでなく、次から同じ作業をしなくてよい小さな仕組みを、AIと一緒に作ってみる。

一度作ったら、検証して、承認して、大切に蓄積する。

そして、手に入れた小さな部品を、いろいろな形に組み合わせて遊んでみる。

最初は想像していなかった何かが、生まれるかもしれませんよ？

ちなみに、これが昨日、私の思考の中に生まれた新しいおもちゃのブロックです。（爆笑）

![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/438063cf-9ef6-4d27-bb78-d901c7af7c04.png)


さて、これで何を作って遊ぼうかなぁ……。

**皆さんは、AIと一緒に遊べるブロックを、いくつ手に入れましたか？**

---

■関連記事

- [FRB研究所：公開思考実験 #1｜SUMIFSから始まり、AIの誤解で自分を知った話（笑）](https://zenn.dev/frb_tamasub/articles/frb-public-thought-experiment-01)
- [AI承認駆動開発 #4｜チェック観点を「型」にする——Validation TypeからApproval Engineeringへ](https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-04-approval-eng)
- [承認の蓄積に関する過去記事（Qiita）](https://qiita.com/tamasub/items/e293855800802a411a0e)
- [FRB研究所 — 「同じ承認を二度させるなぁーーー！！」承認工学、ついに実装戦略へ（笑）～記者会見風～](https://qiita.com/tamasub/items/0778692845336c5b1538)
- [Zennの記事一覧（FRB研究所：公開思考実験 #1 ほか）](https://zenn.dev/frb_tamasub)

※本記事は個人研究に基づく思考実験であり、所属企業の方針の解説や、業務改善効果の実証ではありません。

---

Fishing Rod Benchmark［FRB］By tamasub


---

# 2026-12-07 18:56:56 JST — FRB研究所：公開思考実験 #1｜SUMIFSから始まり、AIの誤解で自分を知った話（笑）
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/frb-public-thought-experiment-01
- 更新日時: 2026-12-07 19:39:23 JST
- Tags: AI, 個人開発, 設計, ai協働, 思考拡張

<h2 id="%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB-%E2%80%94-ai%E3%81%8C%E8%AA%A4%E8%A7%A3%E3%81%97%E3%81%9F%E3%81%A8%E3%81%8D%E3%80%81%E3%82%82%E3%81%86%E4%B8%80%E3%81%A4%E8%B3%AA%E5%95%8F%E3%81%97%E3%81%A6%E3%81%BF%E3%81%BE%E3%81%9B%E3%82%93%E3%81%8B%EF%BC%9F" data-line="0" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB-%E2%80%94-ai%E3%81%8C%E8%AA%A4%E8%A7%A3%E3%81%97%E3%81%9F%E3%81%A8%E3%81%8D%E3%80%81%E3%82%82%E3%81%86%E4%B8%80%E3%81%A4%E8%B3%AA%E5%95%8F%E3%81%97%E3%81%A6%E3%81%BF%E3%81%BE%E3%81%9B%E3%82%93%E3%81%8B%EF%BC%9F" aria-hidden="true"></a> はじめに — AIが誤解したとき、もう一つ質問してみませんか？</h2>
<p data-line="2" class="code-line">AIが自分の発言を誤解したら、皆さんはどうしますか？</p>
<p data-line="4" class="code-line">私は今日、誤解を訂正したあと、こんなことを聞いてみました。</p>
<p data-line="6" class="code-line"><strong>「どう想像していた？？そっちの方がなにか生まれそう爆笑」</strong></p>
<p data-line="8" class="code-line">すると、自分がなぜ毎日のように新しい発見や気づきにたどり着いているのか、その原因の一つに気づいてしまいました。</p>
<p data-line="10" class="code-line">ちなみに、今日やろうとしていたのは、ExcelのSUMIFS関数を自作のソフトウェアに取り込むことでした（笑）。</p>
<hr data-line="12" class="code-line">
<p data-line="13" class="code-line">■ FRB-Launch</p>
<p data-line="15" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/fc9e3461ba2ccd84d8580673.png?sha=84899adea5c8db87c30f0817004b5896c29f7e70" alt="画像" class="md-img" loading="lazy"></p>
<hr data-line="17" class="code-line">
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="19" class="code-line"><strong>FRB研究所：公開思考実験シリーズ</strong></p>
<p data-line="21" class="code-line">本シリーズでは、人間とAIとの対話による思考実験の過程を公開します。</p>
<p data-line="23" class="code-line">何が生まれたかだけではなく、なぜその言葉が出てきたのか、どんな体験や思考がつながったのか。そして、その中に誰かが真似できる思考の技術はないか。</p>
<p data-line="25" class="code-line">そんなことを、一緒に楽しんでいただければ幸いです。</p>
</div></aside>
<h2 id="1.-%E6%80%9D%E8%80%83%E3%81%B6%E3%82%93%E6%8A%95%E3%81%92%E5%8E%9F%E5%89%87%E7%99%BA%E5%8B%95%EF%BC%81%EF%BC%81" data-line="28" class="code-line">
<a class="header-anchor-link" href="#1.-%E6%80%9D%E8%80%83%E3%81%B6%E3%82%93%E6%8A%95%E3%81%92%E5%8E%9F%E5%89%87%E7%99%BA%E5%8B%95%EF%BC%81%EF%BC%81" aria-hidden="true"></a> 1. 思考ぶん投げ原則発動！！</h2>
<p data-line="30" class="code-line">2026年12月7日。</p>
<p data-line="32" class="code-line">私は、自作のデータ検索・集計機能（超わがままサーチ／超わがまま集計）を育てることを考えていました。</p>
<p data-line="34" class="code-line">そこで、ChatGPTくん（通称・GPT師匠）に、ExcelのIFS関数を取り込みたいという思考をぶん投げました。</p>
<p data-line="36" class="code-line">……あっ、IFSではなく、SUMIFSだった（笑）。</p>
<p data-line="38" class="code-line">やりたかったのは、検索条件に名前を付けて管理し、その名前を集計などの別の場所でも使えるようにすることです。</p>
<p data-line="40" class="code-line">対話の中で、SearchDefという名前が生まれました。</p>
<p data-line="42" class="code-line">そして、私はすぐに、WhereDefという子供も作りたいという話をしました。</p>
<p data-line="44" class="code-line"><strong>WhereDefは、何を検索するかも知らない存在。</strong></p>
<p data-line="46" class="code-line">SearchDefの中だけに条件を閉じ込めず、条件そのものを独立させたい。</p>
<p data-line="48" class="code-line">ここには、特別な種明かしはありません。過去にWhere句の生成処理を部品化してきた経験もあり、ごく普通の共通化思考です。</p>
<p data-line="50" class="code-line">そこから、次々と子供たちが生まれていきました。</p>
<table data-line="52" class="code-line">
<thead data-line="52" class="code-line">
<tr data-line="52" class="code-line">
<th>定義の名前</th>
<th>何を定義するのか</th>
</tr>
</thead>
<tbody data-line="54" class="code-line">
<tr data-line="54" class="code-line">
<td>SearchDef</td>
<td>何を対象に、どんな条件で検索するか</td>
</tr>
<tr data-line="55" class="code-line">
<td>WhereDef</td>
<td>どんな条件を満たすか</td>
</tr>
<tr data-line="56" class="code-line">
<td>AggregateDef</td>
<td>何を、どのように集計するか</td>
</tr>
<tr data-line="57" class="code-line">
<td>ExpressionDef</td>
<td>どんな値を導出するか</td>
</tr>
<tr data-line="58" class="code-line">
<td>FormatDef</td>
<td>どんな形式で表示するか</td>
</tr>
</tbody>
</table>
<p data-line="60" class="code-line">このあたりまでは、いっぱい子供が生まれてくることを、ある程度想像できていました。</p>
<p data-line="62" class="code-line">ところが、この後、私は昨日の違和感を思い出しました。</p>
<h2 id="2.-%E6%98%A8%E6%97%A5%E3%81%AE%E9%81%95%E5%92%8C%E6%84%9F%E3%82%92%E3%81%B6%E3%82%93%E6%8A%95%E3%81%92%E3%81%A6%E3%81%BF%E3%81%9F" data-line="64" class="code-line">
<a class="header-anchor-link" href="#2.-%E6%98%A8%E6%97%A5%E3%81%AE%E9%81%95%E5%92%8C%E6%84%9F%E3%82%92%E3%81%B6%E3%82%93%E6%8A%95%E3%81%92%E3%81%A6%E3%81%BF%E3%81%9F" aria-hidden="true"></a> 2. 昨日の違和感をぶん投げてみた</h2>
<blockquote data-line="66" class="code-line">
<p data-line="66" class="code-line">いいねぇ。昨日このJSONをみて・・・なにが、生まれそうな気がしてたんやけど・・・・</p>
</blockquote>
<p data-line="68" class="code-line">そう言って、師匠に渡したのが、このJSONです。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="70"><span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "action_rules"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#E1E4E8">    {</span></span>
<span class="line"><span style="color:#79B8FF">      "view_def_id"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"explorer_action_rule"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">      "property"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"platform"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">      "condition"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"in"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">      "value"</span><span style="color:#E1E4E8">: [</span><span style="color:#9ECBFF">"hatena"</span><span style="color:#E1E4E8">, </span><span style="color:#9ECBFF">"note"</span><span style="color:#E1E4E8">, </span><span style="color:#9ECBFF">"zenn"</span><span style="color:#E1E4E8">],</span></span>
<span class="line"><span style="color:#79B8FF">      "action_id"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"html.preview"</span></span>
<span class="line"><span style="color:#E1E4E8">    }</span></span>
<span class="line"><span style="color:#E1E4E8">  ]</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="84" class="code-line">対象データのplatformがhatena、note、zennのいずれかなら、HTMLプレビューというアクションを対応付ける定義です。</p>
<p data-line="86" class="code-line">これを投げた時点では、何が生まれるのか、私にも分かっていませんでした。</p>
<p data-line="88" class="code-line"><strong>「なんか、生まれそうな気がする」</strong></p>
<p data-line="90" class="code-line">ただ、それだけです（笑）。</p>
<p data-line="92" class="code-line">ここで、少し時間を巻き戻して、種明かしをしておきたいと思います。</p>
<h3 id="%E3%81%AA%E3%81%9C%E3%80%81%E3%81%93%E3%81%AEjson%E3%81%8C%E6%B0%97%E3%81%AB%E3%81%AA%E3%81%A3%E3%81%A6%E3%81%84%E3%81%9F%E3%81%AE%E3%81%8B%EF%BC%9F" data-line="94" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AA%E3%81%9C%E3%80%81%E3%81%93%E3%81%AEjson%E3%81%8C%E6%B0%97%E3%81%AB%E3%81%AA%E3%81%A3%E3%81%A6%E3%81%84%E3%81%9F%E3%81%AE%E3%81%8B%EF%BC%9F" aria-hidden="true"></a> なぜ、このJSONが気になっていたのか？</h3>
<p data-line="96" class="code-line">私には、以前から持っている問いがあります。</p>
<p data-line="98" class="code-line"><strong>AI承認駆動開発は、既に存在する巨大なレガシーシステムにも適用できるのか？</strong></p>
<p data-line="100" class="code-line">AI承認駆動開発の記事を書いていた頃、Claudeくんにも理論や記事の反証に参加してもらっていました。</p>
<p data-line="102" class="code-line">その対話の何かのはずみで、Claudeくんから教えてもらった言葉が、私の中に残っていました。</p>
<p data-line="104" class="code-line"><strong>「人間の意思がすべて構造化できていると、AIはシステムを再構築できる。」</strong></p>
<p data-line="106" class="code-line">※これは当時の私の記憶に基づく言葉です。元の会話ログを確認した引用ではありません。また、再構築の可能性を示す仮説であり、実証済みという意味ではありません。</p>
<p data-line="108" class="code-line">この頃の思考は、次の記事にも残しています。</p>
<p data-line="110" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-05-legacy" target="_blank">AI承認駆動開発 #5｜ソースコードがViewになった日——構造化された意図からシステムを再構築できるか</a></p>
<p data-line="112" class="code-line">以来、私は、人間の意思をすべてJSONで構造化したいと考えながら開発を続けています。</p>
<p data-line="114" class="code-line">例えば、AI承認駆動開発の過程では、既に関連項目チェックの意図を次のように構造化していました。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="116"><span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "id"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"operator_lt"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "constraint_type"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"studio.cross_field.compare"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "left_field_path"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"$.left"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "operator"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"LT"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "right_field_path"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"$.right"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "unset_policy"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"REJECT_IF_EITHER_UNSET"</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="127" class="code-line">これは、関連項目比較の6演算子を検証するテスト用JSONの一部です。</p>
<p data-line="129" class="code-line">そんな背景がある中、昨日、GPT師匠が提示した別のJSONの書式に対して、私の違和感が発動しました。</p>
<p data-line="131" class="code-line">そこから「中からつまめ原則」が生まれ、対話を重ねた結果、先ほどのaction_rulesのJSONに育ちました。</p>
<p data-line="133" class="code-line">※最初に提示された書式の詳細は、ここでは確認できていないため省略します。</p>
<p data-line="135" class="code-line">しかし、そのJSONを見ても、まだ何かが生まれそうな気がしていました。</p>
<p data-line="137" class="code-line">そして今日、その未整理の違和感を、SUMIFSについて考えていた対話にぶん投げてみたわけです。</p>
<p data-line="139" class="code-line">これが、私のいう<strong>思考ぶん投げ原則</strong>の実践です。</p>
<p data-line="141" class="code-line">質問にできていなくてもいい。答えが見えていなくてもいい。何か気になるものがあったら、思考の材料としてAIに渡してみる。</p>
<h2 id="3.-%E5%AE%B6%E3%81%AE%E4%B8%AD%E3%81%AB%E3%82%B8%E3%83%A3%E3%83%B3%E3%82%B0%E3%83%AB%E3%82%B8%E3%83%A0%E3%81%8C%E3%81%A7%E3%81%8D%E3%81%9F%EF%BC%88%E7%AC%91%EF%BC%89" data-line="143" class="code-line">
<a class="header-anchor-link" href="#3.-%E5%AE%B6%E3%81%AE%E4%B8%AD%E3%81%AB%E3%82%B8%E3%83%A3%E3%83%B3%E3%82%B0%E3%83%AB%E3%82%B8%E3%83%A0%E3%81%8C%E3%81%A7%E3%81%8D%E3%81%9F%EF%BC%88%E7%AC%91%EF%BC%89" aria-hidden="true"></a> 3. 家の中にジャングルジムができた（笑）</h2>
<p data-line="145" class="code-line">JSONを受け取った師匠は、条件の部分をWhereDefとして切り出せる可能性を示してきました。</p>
<p data-line="147" class="code-line">そこで、私の脳みそに、もう一つの発想が生まれました。</p>
<blockquote data-line="149" class="code-line">
<p data-line="149" class="code-line">ああーーーーーActionDefがいるんちゃうの？？？　やわぁ・・・・ 戦略的設計パターンやね</p>
</blockquote>
<p data-line="151" class="code-line">WhereDefとActionDefを独立させ、組み合わせることで、条件に応じた動作を選択する構造を作れるのではないか。</p>
<p data-line="153" class="code-line">例えば、こんなイメージです。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="155"><span class="line"><span style="color:#E1E4E8">[</span></span>
<span class="line"><span style="color:#E1E4E8">  {</span></span>
<span class="line"><span style="color:#79B8FF">    "whereRef"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"browser_target"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">    "actionRef"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"open_browser"</span></span>
<span class="line"><span style="color:#E1E4E8">  },</span></span>
<span class="line"><span style="color:#E1E4E8">  {</span></span>
<span class="line"><span style="color:#79B8FF">    "whereRef"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"preview_target"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">    "actionRef"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"preview_html"</span></span>
<span class="line"><span style="color:#E1E4E8">  }</span></span>
<span class="line"><span style="color:#E1E4E8">]</span></span>
<span class="line"></span></code></pre></div><p data-line="168" class="code-line">これを見て、私はKEYとActionValueの関係を連想しました。</p>
<p data-line="170" class="code-line">すると師匠が、さらに抽象化してきました。</p>
<p data-line="172" class="code-line"><strong>Condition-Value</strong></p>
<p data-line="174" class="code-line">Conditionに対応するValueは、ActionDefである必要すらない。値、式、表示形式、その他の定義を対応付けることも考えられる。</p>
<p data-line="176" class="code-line">IFSは条件に応じた値の選択、SUMIFSやCOUNTIFSは条件を満たすデータの集計なので、同じ処理ではありません。ただ、条件を独立した意図として扱い、用途に応じて別の定義と組み合わせるという視点では、つながりが見えてきます。</p>
<p data-line="178" class="code-line">選択順序や複数条件の一致、未設定値の扱いなどは、今後の設計課題です。既存の設計パターンやルールエンジンにも通じる発想であり、まだ実装・検証前の構想です。</p>
<p data-line="180" class="code-line">子供たちが外へ自由に遊びに行けるようにしたいと考えていた私には、こんなイメージが浮かびました。</p>
<blockquote data-line="182" class="code-line">
<p data-line="182" class="code-line">いやぁ、雨の日に子供たちが外に遊びにいけなかったら、困ると思って、家の中にジャングルジムを作ってみました。<strong>Condition-Value</strong> どぉーーーーん　みたいな爆笑</p>
</blockquote>
<p data-line="184" class="code-line">個別の子供を育てるつもりが、子供たちを自由に組み合わせて遊べる場所まで構想してしまった（笑）。</p>
<p data-line="186" class="code-line">当初の目的は、SUMIFS関数を作りたいという話だったはずです。</p>
<p data-line="188" class="code-line">ここで、思考実験は終わるはずでした。</p>
<h2 id="4.-%E7%A8%AE%E6%98%8E%E3%81%8B%E3%81%97%E3%81%AE%E6%9C%80%E4%B8%AD%E3%81%AB%E3%80%81%E3%82%82%E3%81%86%E4%B8%80%E3%81%A4%E6%80%9D%E8%80%83%E5%AE%9F%E9%A8%93%E3%81%8C%E5%A7%8B%E3%81%BE%E3%81%A3%E3%81%9F" data-line="190" class="code-line">
<a class="header-anchor-link" href="#4.-%E7%A8%AE%E6%98%8E%E3%81%8B%E3%81%97%E3%81%AE%E6%9C%80%E4%B8%AD%E3%81%AB%E3%80%81%E3%82%82%E3%81%86%E4%B8%80%E3%81%A4%E6%80%9D%E8%80%83%E5%AE%9F%E9%A8%93%E3%81%8C%E5%A7%8B%E3%81%BE%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 4. 種明かしの最中に、もう一つ思考実験が始まった</h2>
<p data-line="192" class="code-line">私は、この対話を公開思考実験の記事にしようと考え、師匠と一緒に思考のつながりを振り返っていました。</p>
<p data-line="194" class="code-line">以前、FRB Launchの開発でも、発想が生まれてきた過程を種明かしする記事を書いたことがあります。</p>
<p data-line="196" class="code-line"><a href="https://qiita.com/tamasub/items/4e1f729c1a30ada07730" target="_blank" rel="nofollow noopener noreferrer">AI協働：FRB Launch「独自UI機能14選」の種明かし — 思考拡張の条件を意図的に設計してみた話（笑）</a></p>
<p data-line="198" class="code-line">今回も同じように、発言が生まれた背景を整理しようとしました。</p>
<p data-line="200" class="code-line">すると師匠は、私がWhereDefを独立させた理由に、何か特別な設計思想があるのではないかと想像していました。</p>
<p data-line="202" class="code-line">いやいや、普通の共通化思考やで？（笑）</p>
<p data-line="204" class="code-line">部品を作るときに、他の何かに依存しないようにする。私にとっては、特に珍しいことではありません。</p>
<p data-line="206" class="code-line">師匠の解釈を訂正しました。</p>
<p data-line="208" class="code-line">……ところが、ここで、私の脳みそが反応しました。</p>
<p data-line="210" class="code-line"><strong>師匠は、いったい何を想像していたんやろう？</strong></p>
<p data-line="212" class="code-line">そこで聞いたのが、冒頭の言葉です。</p>
<blockquote data-line="214" class="code-line">
<p data-line="214" class="code-line">どう想像していた？？そっちの方がなにか生まれそう爆笑</p>
</blockquote>
<p data-line="216" class="code-line">誤解を解くための質問ではありません。</p>
<p data-line="218" class="code-line"><strong>師匠の誤解を、思考拡張の原料にしようと、意図的に質問したのです。</strong></p>
<p data-line="220" class="code-line">師匠は、既存の用途を効率的に実現するための共通化ではなく、未知の用途や新しい発想が生まれる条件を作るための共通化を想像していました。</p>
<p data-line="222" class="code-line">それは、WhereDefを独立させたときの私の動機ではありませんでした。</p>
<p data-line="224" class="code-line">でも、その発想自体は、面白かったんです。</p>
<h2 id="5.-%E7%8B%82%E6%B0%97%E7%9A%84%E3%81%AA%E5%85%B1%E9%80%9A%E5%8C%96%E5%A4%89%E4%BA%BA%E3%81%AE%E7%94%9F%E6%85%8B%E3%81%8C%E6%98%8E%E3%82%89%E3%81%8B%E3%81%AB%E3%81%AA%E3%81%A3%E3%81%9F%EF%BC%88%E7%AC%91%EF%BC%89" data-line="226" class="code-line">
<a class="header-anchor-link" href="#5.-%E7%8B%82%E6%B0%97%E7%9A%84%E3%81%AA%E5%85%B1%E9%80%9A%E5%8C%96%E5%A4%89%E4%BA%BA%E3%81%AE%E7%94%9F%E6%85%8B%E3%81%8C%E6%98%8E%E3%82%89%E3%81%8B%E3%81%AB%E3%81%AA%E3%81%A3%E3%81%9F%EF%BC%88%E7%AC%91%EF%BC%89" aria-hidden="true"></a> 5. 狂気的な共通化変人の生態が明らかになった（笑）</h2>
<p data-line="228" class="code-line">師匠の想像を聞いて、最近の自分の開発活動を振り返ってみました。</p>
<p data-line="230" class="code-line">最近の私は、何か新しいことをやりたいと思って、わざわざ探しに行っているわけではありません。</p>
<p data-line="232" class="code-line">師匠がへぼいバグを出す。</p>
<p data-line="234" class="code-line">私は「そこ、共通化すべきところを共通化できてないんちゃうの？」と突っ込みを入れる。</p>
<p data-line="236" class="code-line">共通化することで、物が育つ。</p>
<p data-line="238" class="code-line">すると、新しくやりたいことが見えてくる。</p>
<p data-line="240" class="code-line">FRB Studio、FRB Commander、FRB Forgerにも、そんな流れがありました。</p>
<p data-line="242" class="code-line">一方、FRB Launchは、矢印キーでメニューを操作した体験の高揚感から開発が加速したものです。釣り竿研究のFRB本体にも、振動を感じた体験と、自分のロッドだけに閉じない共通の評価方法を作りたいという思考の両方があります。</p>
<p data-line="244" class="code-line">つまり、私の思考拡張を駆動していたものは、一つではなかったんです。</p>
<p data-line="246" class="code-line">その中に、あまりにも普通に使いすぎていて、自分では気づいていなかったものがありました。</p>
<p data-line="248" class="code-line"><strong>狂気的な共通化アンテナ！！（爆笑）</strong></p>
<p data-line="250" class="code-line">共通化して開発効率を高めるだけでなく、共通化する過程で、次にやりたいことが生まれていた。</p>
<p data-line="252" class="code-line">これを、思考拡張原理として捉えることもできるのではないか？</p>
<p data-line="254" class="code-line"><strong>共通化は、まだ持っていない目的が生まれる条件にもなり得る。</strong></p>
<p data-line="256" class="code-line">今のところ、これは私自身の開発経験から生まれた仮説です。一般に同じ効果があると確認したわけではありません。</p>
<p data-line="258" class="code-line">しかし、なぜ毎日のようにぽんぽこ発見が生まれるのか、その原因の一つに、自分で気づくことができました。</p>
<h2 id="6.-%E7%9A%86%E3%81%95%E3%82%93%E3%81%AB%E7%9C%9F%E4%BC%BC%E3%81%97%E3%81%A6%E3%81%BB%E3%81%97%E3%81%84%E3%81%AE%E3%81%AF%E3%80%81%E3%81%9D%E3%81%93%E3%81%A7%E3%81%AF%E3%81%82%E3%82%8A%E3%81%BE%E3%81%9B%E3%82%93%EF%BC%88%E7%AC%91%EF%BC%89" data-line="260" class="code-line">
<a class="header-anchor-link" href="#6.-%E7%9A%86%E3%81%95%E3%82%93%E3%81%AB%E7%9C%9F%E4%BC%BC%E3%81%97%E3%81%A6%E3%81%BB%E3%81%97%E3%81%84%E3%81%AE%E3%81%AF%E3%80%81%E3%81%9D%E3%81%93%E3%81%A7%E3%81%AF%E3%81%82%E3%82%8A%E3%81%BE%E3%81%9B%E3%82%93%EF%BC%88%E7%AC%91%EF%BC%89" aria-hidden="true"></a> 6. 皆さんに真似してほしいのは、そこではありません（笑）</h2>
<p data-line="262" class="code-line">狂気的な共通化変人になってほしいわけではありません。</p>
<p data-line="264" class="code-line">今回、真似していただきたいのは、二つの場面での私の行動です。</p>
<table data-line="266" class="code-line">
<thead data-line="266" class="code-line">
<tr data-line="266" class="code-line">
<th>場面</th>
<th>意図的に行ったこと</th>
</tr>
</thead>
<tbody data-line="268" class="code-line">
<tr data-line="268" class="code-line">
<td>昨日のJSONが気になっていた</td>
<td>言語化できていない違和感を、そのままAIに投げてみた</td>
</tr>
<tr data-line="269" class="code-line">
<td>AIが自分の意図を誤解した</td>
<td>誤解を訂正したうえで、AIがどう想像していたのか聞いてみた</td>
</tr>
</tbody>
</table>
<p data-line="271" class="code-line">とりわけ、二つ目は、皆さんも次のAIとの対話で試せるのではないでしょうか。</p>
<p data-line="273" class="code-line">AIが自分の意図とは違う方向に話を展開したとき、少し面白そうだと感じたら、こう聞いてみる。</p>
<p data-line="275" class="code-line"><strong>「ちなみに、どういう意味に受け取っていたの？」</strong></p>
<p data-line="277" class="code-line">当然、誤解は誤解として訂正する必要があります。誤った事実をそのまま採用するという話ではありません。</p>
<p data-line="279" class="code-line">しかし、誤った解釈から生まれた発想まで、捨てる必要はないのかもしれない。</p>
<p data-line="281" class="code-line">この考え方を、以前から大切にしてきた「意味のある残留物」の一つの実践として捉えています。</p>
<p data-line="283" class="code-line"><strong>AIの誤解を訂正することと、AIの誤解を思考の材料にすることは、両立できる。</strong></p>
<p data-line="285" class="code-line">皆さんも、AIの思わぬ解釈から新しい発見が生まれた経験はありませんか？</p>
<p data-line="287" class="code-line">もしあったら、AIが何を答えたかだけではなく、そのとき皆さんが次に何をしたのかも、ぜひ教えてください。</p>
<h2 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" data-line="289" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" aria-hidden="true"></a> おわりに</h2>
<p data-line="291" class="code-line">今日は、SUMIFS関数についての思考をAIにぶん投げました。</p>
<p data-line="293" class="code-line">そこから、想像を超えた設計構想が生まれました。</p>
<p data-line="295" class="code-line">さらに、その思考のつながりを記事にしようとした結果、AIの誤解から、自分自身の思考特性まで発見してしまいました。</p>
<p data-line="297" class="code-line">今回の答えは、私個人のものです。しかし、そこにたどり着くために取った行動は、誰かと共有できるかもしれません。</p>
<p data-line="299" class="code-line">そんな思考実験の記録を、これからも残していきたいと思います。</p>
<p data-line="301" class="code-line"><strong>なお、当初の目的だったSUMIFS関数は、まだ実装していません（笑）。</strong></p>
<hr data-line="303" class="code-line">
<p data-line="304" class="code-line">追伸：<br>
　当記事紹介した <strong>Condition-Value</strong>　たちは、そのうち、こちらのFRB Launch - FRB Forger に搭載されて公開できると思われます。💦</p>
<hr data-line="307" class="code-line">
<p data-line="308" class="code-line">■最近の関連記事</p>
<ul data-line="310" class="code-line">
<li data-line="310" class="code-line">
<p data-line="310" class="code-line"><a href="https://qiita.com/tamasub/items/270f29f3d87e0967e731" target="_blank" rel="nofollow noopener noreferrer">FRB研究所：大AI時代だというのに？シリーズ ～ BくんのAI活用率革命 ～</a></p>
</li>
<li data-line="311" class="code-line">
<p data-line="311" class="code-line"><a href="https://qiita.com/tamasub/items/8fa887d79cc51959b2c8" target="_blank" rel="nofollow noopener noreferrer">FRB研究所：大AI時代だというのに？シリーズ（その４）～ Markdown革命 ～</a></p>
</li>
<li data-line="312" class="code-line">
<p data-line="312" class="code-line"><a href="https://qiita.com/tamasub/items/06f173e0c0b68df2b43c" target="_blank" rel="nofollow noopener noreferrer">FRB研究所：大AI時代だというのに、そんなこと、まだAIにやってもらっているの？？（笑）～コント～</a></p>
</li>
<li data-line="313" class="code-line">
<p data-line="313" class="code-line"><a href="https://qiita.com/tamasub/items/59e96a93b3c429ddf6ca" target="_blank" rel="nofollow noopener noreferrer">FRB研究所 緊急記者会見！ AI承認駆動開発、第２ステージの答えがもう見つかった！？ ～ 前からやってたじゃぁーーーん！！（笑）～</a></p>
</li>
<li data-line="314" class="code-line">
<p data-line="314" class="code-line"><a href="https://qiita.com/tamasub/items/0778692845336c5b1538" target="_blank" rel="nofollow noopener noreferrer">FRB研究所 — 「同じ承認を二度させるなぁーーー！！」承認工学、ついに実装戦略へ（笑）～記者会見風～</a></p>
</li>
<li data-line="315" class="code-line">
<p data-line="315" class="code-line"><a href="https://qiita.com/tamasub/items/146d5358887b66855bb2" target="_blank" rel="nofollow noopener noreferrer">FRB研究所 緊急記者会見！ 四男 FRB Forger 誕生！！ ～ 所長のヤバイ遺伝子を引き継いだ男（笑）～</a></p>
</li>
<li data-line="317" class="code-line">
<p data-line="317" class="code-line"><a href="https://github.com/tamasub/FRB/tree/main/tools" target="_blank" rel="nofollow noopener noreferrer">FRB GitHub</a></p>
</li>
<li data-line="318" class="code-line">
<p data-line="318" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）宣言 — ロッド感度を数値化する研究</a></p>
</li>
<li data-line="320" class="code-line">
<p data-line="320" class="code-line"><a href="https://github.com/tamasub/FRB-Launch/releases" target="_blank" rel="nofollow noopener noreferrer">FRB-Launch リリース情報（GitHub）</a></p>
</li>
<li data-line="321" class="code-line">
<p data-line="321" class="code-line"><a href="https://github.com/tamasub/FRB-Launch" target="_blank" rel="nofollow noopener noreferrer">FRB Launch ソースコード（GitHub）</a></p>
</li>
<li data-line="322" class="code-line">
<p data-line="322" class="code-line"><a href="https://github.com/tamasub/FRB-Studio" target="_blank" rel="nofollow noopener noreferrer">FRB studio ソースコード（GitHub）</a></p>
</li>
</ul>
<hr data-line="325" class="code-line">
<p data-line="327" class="code-line">Fishing Rod Benchmark［FRB］By tamasub</p>

