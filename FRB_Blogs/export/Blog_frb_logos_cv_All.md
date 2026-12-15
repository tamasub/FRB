<!-- FRB_Blogs generated; category=frb_logos_cv -->

# frb_logos_cv — 記事一覧

記事数: 6


---

# 2026-12-13 06:21:19 JST — FRB研究所 緊急記者会見！ついにRETURNを発明しちゃいましたぁーーーー！！
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/frb-logos-project-conference-return
- 更新日時: 2026-12-13 06:21:19 JST
- Tags: AI駆動開発, ai協働, 思考拡張, frb研究所, 公開思考実験

<p data-line="0" class="code-line">2026年12月12日。</p>
<p data-line="2" class="code-line">FRB研究所は、緊急記者会見を開くこととなった。</p>
<p data-line="4" class="code-line">※以下の記者会見は、実際のAIとの対話を再構成した架空の会見です。</p>
<p data-line="6" class="code-line">技術ブログのZennで何をやっているんだ？と思われるかもしれませんが、内容は至って真面目です。</p>
<hr data-line="9" class="code-line">
<p data-line="11" class="code-line"><strong>所長：</strong> 本日はお忙しい中、お集まりいただきありがとうございます。</p>
<p data-line="13" class="code-line">このたび、FRB研究所では、革新的な機能「RETURN」を発明いたしました。</p>
<p data-line="15" class="code-line">現在、特許出願の準備を進めております。</p>
<p data-line="17" class="code-line"><strong>記者：</strong> RETURNという機能は、既に多くのプログラミング言語に存在すると思いますが……。今回の発明の新規性はどこにあるのでしょうか？</p>
<p data-line="19" class="code-line"><strong>所長：</strong> 何もしないところです。</p>
<p data-line="21" class="code-line"><strong>記者：</strong> ……何もしない？</p>
<p data-line="23" class="code-line"><strong>所長：</strong> はい。何もしないことを明示的に指定できます。</p>
<p data-line="25" class="code-line"><strong>記者：</strong> 指定しなければいいのでは？</p>
<p data-line="27" class="code-line"><strong>所長：</strong> 省略は禁止しております。</p>
<p data-line="29" class="code-line"><strong>記者：</strong> なぜですか？</p>
<p data-line="31" class="code-line"><strong>所長：</strong> 憲法ではありませんが、新たな制約を設けました。</p>
<p data-line="33" class="code-line"><strong>記者：</strong> つまり、省略を禁止した結果、何もしない機能が必要になったということでしょうか？</p>
<p data-line="35" class="code-line"><strong>所長：</strong> ご理解が早いですね。</p>
<p data-line="37" class="code-line"><strong>記者：</strong> ………………。</p>
<hr data-line="39" class="code-line">
<h3 id="%E7%99%BA%E6%98%8E%E3%81%AB%E8%87%B3%E3%81%A3%E3%81%9F%E7%B5%8C%E7%B7%AF" data-line="41" class="code-line">
<a class="header-anchor-link" href="#%E7%99%BA%E6%98%8E%E3%81%AB%E8%87%B3%E3%81%A3%E3%81%9F%E7%B5%8C%E7%B7%AF" aria-hidden="true"></a> 発明に至った経緯</h3>
<p data-line="43" class="code-line"><strong>記者：</strong> そもそも、何を開発されていたのでしょうか？</p>
<p data-line="45" class="code-line"><strong>所長：</strong> ExcelのXLOOKUP相当の機能です。</p>
<p data-line="47" class="code-line"><strong>記者：</strong> では、XLOOKUP相当の機能が完成したということでしょうか？</p>
<p data-line="49" class="code-line"><strong>所長：</strong> いいえ。その過程で、業務意図を汎用的に実行する構造が見えてきました。</p>
<p data-line="51" class="code-line"><strong>記者：</strong> どういうことでしょうか？</p>
<p data-line="53" class="code-line"><strong>所長：</strong> まず、Condition-Valueという構造を考えました。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="55"><span class="line"><span>CV(Condition, Value)</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="59" class="code-line">Valueの省略を禁止したことでRETURNが誕生しました。</p>
<p data-line="61" class="code-line">さらに、RETURNは集合体も返せると考えた瞬間、複数のCVを連鎖させる構造が見えてきました。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="63"><span class="line"><span>Input（明示的な入力定義）</span></span>
<span class="line"><span>    ↓</span></span>
<span class="line"><span>CV 001 [ Condition | Value ]</span></span>
<span class="line"><span>    ↓</span></span>
<span class="line"><span>CV 002 [ Condition | Value ]</span></span>
<span class="line"><span>    ↓</span></span>
<span class="line"><span>CV 003 [ Condition | Value ]</span></span>
<span class="line"><span>    ↓</span></span>
<span class="line"><span>Output</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="75" class="code-line"><strong>所長：</strong> さらに、この構造をLogosで表現すると、以下のようになります。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="77"><span class="line"><span>ブログ.Qiita.記事検索(カテゴリ = "FRB").記事検索(タグ = "思考拡張").タイトル.先頭</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="81" class="code-line">JSON、CSV、SQLiteなど、データの格納方式に依存しない実行構造も視野に入っております。</p>
<p data-line="83" class="code-line"><strong>記者：</strong> XLOOKUPの話はどこにいったのでしょうか？</p>
<p data-line="85" class="code-line"><strong>所長：</strong> 私もよくわかりません。</p>
<hr data-line="87" class="code-line">
<h3 id="%E5%85%B1%E9%80%9A%E5%8C%96%E3%81%AB%E9%96%A2%E3%81%99%E3%82%8B%E7%96%91%E6%83%91" data-line="89" class="code-line">
<a class="header-anchor-link" href="#%E5%85%B1%E9%80%9A%E5%8C%96%E3%81%AB%E9%96%A2%E3%81%99%E3%82%8B%E7%96%91%E6%83%91" aria-hidden="true"></a> 共通化に関する疑惑</h3>
<p data-line="91" class="code-line"><strong>記者：</strong> 所長は以前から、狂気的な共通化変人を自称されていますね？</p>
<p data-line="93" class="code-line"><strong>所長：</strong> はい。</p>
<p data-line="95" class="code-line"><strong>記者：</strong> なぜ、これまで共通化を進めてこなかったのでしょうか？</p>
<p data-line="97" class="code-line"><strong>所長：</strong> 憲法があったからです。</p>
<p data-line="99" class="code-line"><strong>記者：</strong> ご自身で制定された憲法ですよね？</p>
<p data-line="101" class="code-line"><strong>所長：</strong> 当時は師匠に逆らうだけの力を持ち合わせておりませんでした。しぶしぶ承認しました。</p>
<p data-line="103" class="code-line"><strong>師匠：</strong> …………💦</p>
<p data-line="105" class="code-line"><strong>記者：</strong> では、今回、憲法を改正されるのでしょうか？</p>
<p data-line="107" class="code-line"><strong>所長：</strong> いいえ。共通化は利用体験を通じて育てるものです。ようやく、その体験が蓄積されてきたのです。</p>
<p data-line="109" class="code-line"><strong>記者：</strong> 素晴らしいお話ですね。</p>
<p data-line="111" class="code-line"><strong>所長：</strong> 数カ月間、我慢しましたからねぇ～～。</p>
<hr data-line="113" class="code-line">
<h3 id="%E9%96%8B%E7%99%BA%E7%8A%B6%E6%B3%81%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6" data-line="115" class="code-line">
<a class="header-anchor-link" href="#%E9%96%8B%E7%99%BA%E7%8A%B6%E6%B3%81%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6" aria-hidden="true"></a> 開発状況について</h3>
<p data-line="117" class="code-line"><strong>記者：</strong> 昨日、267.8KSのコードを半年間で130KSまで削減するという目標を発表されましたが、今回の発明によってコード量はどの程度削減されたのでしょうか？</p>
<p data-line="119" class="code-line"><strong>所長：</strong> 本日の実装コードは0行です。</p>
<p data-line="121" class="code-line"><strong>記者：</strong> では、RETURNの実装は？</p>
<p data-line="123" class="code-line"><strong>所長：</strong> これからです。</p>
<p data-line="125" class="code-line"><strong>記者：</strong> 特許出願の準備は？</p>
<p data-line="127" class="code-line"><strong>所長：</strong> これからです。</p>
<p data-line="129" class="code-line"><strong>記者：</strong> なぜ先に記者会見を？</p>
<p data-line="131" class="code-line"><strong>所長：</strong> 実装してからでは、この興奮をお伝えできない可能性があります。</p>
<p data-line="133" class="code-line"><strong>記者：</strong> ………………。</p>
<hr data-line="135" class="code-line">
<h3 id="%E6%9C%80%E5%BE%8C%E3%81%AB" data-line="137" class="code-line">
<a class="header-anchor-link" href="#%E6%9C%80%E5%BE%8C%E3%81%AB" aria-hidden="true"></a> 最後に</h3>
<p data-line="139" class="code-line"><strong>記者：</strong> 念のため確認させてください。FRBとは何の略でしょうか？</p>
<p data-line="141" class="code-line"><strong>所長：</strong> Fishing Rod Benchmarkです。</p>
<p data-line="143" class="code-line"><strong>記者：</strong> 釣り竿の感度を数値化する研究ですよね？</p>
<p data-line="145" class="code-line"><strong>所長：</strong> はい。</p>
<p data-line="147" class="code-line"><strong>記者：</strong> 現在の釣果は？</p>
<p data-line="149" class="code-line"><strong>所長：</strong> ボラ一匹です。</p>
<p data-line="151" class="code-line"><strong>記者：</strong> ………………。</p>
<hr data-line="153" class="code-line">
<p data-line="155" class="code-line"><strong>FRB研究所 本日の研究成果（実装前）</strong></p>
<table data-line="157" class="code-line">
<thead data-line="157" class="code-line">
<tr data-line="157" class="code-line">
<th>項目</th>
<th>状況</th>
</tr>
</thead>
<tbody data-line="159" class="code-line">
<tr data-line="159" class="code-line">
<td>XLOOKUP相当機能</td>
<td>未実装</td>
</tr>
<tr data-line="160" class="code-line">
<td>RETURN</td>
<td>発明済み（自称）</td>
</tr>
<tr data-line="161" class="code-line">
<td>CV連鎖構造</td>
<td>構想誕生</td>
</tr>
<tr data-line="162" class="code-line">
<td>FRB SQL</td>
<td>構想誕生</td>
</tr>
<tr data-line="163" class="code-line">
<td>特許出願</td>
<td>準備の構想段階</td>
</tr>
<tr data-line="164" class="code-line">
<td>コード増加量</td>
<td>0行</td>
</tr>
<tr data-line="165" class="code-line">
<td>憲法</td>
<td>改正なし</td>
</tr>
<tr data-line="166" class="code-line">
<td>所長の興奮</td>
<td>測定不能</td>
</tr>
<tr data-line="167" class="code-line">
<td>釣果</td>
<td>ボラ一匹</td>
</tr>
</tbody>
</table>
<p data-line="169" class="code-line"><strong>なお、本記者会見は、すべての実装に先立って開催されております。</strong></p>
<p data-line="171" class="code-line">以上をもちまして、FRB研究所の緊急記者会見を終了いたします。</p>
<p data-line="173" class="code-line">がははははははははは！！（爆笑）</p>
<hr data-line="176" class="code-line">
<p data-line="177" class="code-line">追伸：<br>
　本記事は、「FRB Logos 」というまだ正体がはっきりしないものを作っている過程で生れた発想を記事にしています。<br>
公開思考実験として公開していますので、暖かい心で見守って頂けると有難く思います。</p>
<p data-line="181" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/0fcff9e96ee6adc902625316.png?sha=43b587d94388fc7d20fa3efa7a947b4040bb04dc" alt="画像" class="md-img" loading="lazy"></p>
<hr data-line="184" class="code-line">
<p data-line="185" class="code-line">2026年12月12日<br>
FRB研究所 所長 tamasub</p>
<h2 id="%E9%96%A2%E9%80%A3%E8%A8%98%E4%BA%8B" data-line="189" class="code-line">
<a class="header-anchor-link" href="#%E9%96%A2%E9%80%A3%E8%A8%98%E4%BA%8B" aria-hidden="true"></a> 関連記事</h2>
<ul data-line="191" class="code-line">
<li data-line="191" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/frb-public-thought-experiment-01" target="_blank">公開思考実験 #1</a></li>
<li data-line="192" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-04-approval-eng" target="_blank">承認工学</a></li>
<li data-line="193" class="code-line"><a href="https://qiita.com/tamasub/items/146d5358887b66855bb2" target="_blank" rel="nofollow noopener noreferrer">FRB Forger誕生</a></li>
</ul>
<hr data-line="195" class="code-line">
<p data-line="197" class="code-line">私は、完成した答えよりも、答えからこぼれ落ちた違和感を大切にする。そこには、まだ名前のない次の価値が残っているからだ。</p>
<p data-line="199" class="code-line">Fishing Rod Benchmark［FRB］By tamasub</p>


---

# 2026-12-12 19:25:48 JST — FRB研究所 緊急記者会見！ついにRETURNを発明しちゃいましたぁーーーー！！
- Platform: qiita
- URL: https://qiita.com/tamasub/items/ee82f74aced032f79637
- 更新日時: 2026-12-12 19:25:48 JST
- Tags: FRB研究所, 公開思考実験, AI協働, 思考拡張, AI駆動開発


---
2026年12月12日。

FRB研究所は、緊急記者会見を開くこととなった。

※以下の記者会見は、実際のAIとの対話を再構成した架空の会見です。

技術ブログのZennで何をやっているんだ？と思われるかもしれませんが、内容は至って真面目です。

---

**所長：** 本日はお忙しい中、お集まりいただきありがとうございます。

このたび、FRB研究所では、革新的な機能「RETURN」を発明いたしました。

現在、特許出願の準備を進めております。

**記者：** RETURNという機能は、既に多くのプログラミング言語に存在すると思いますが……。今回の発明の新規性はどこにあるのでしょうか？

**所長：** 何もしないところです。

**記者：** ……何もしない？

**所長：** はい。何もしないことを明示的に指定できます。

**記者：** 指定しなければいいのでは？

**所長：** 省略は禁止しております。

**記者：** なぜですか？

**所長：** 憲法ではありませんが、新たな制約を設けました。

**記者：** つまり、省略を禁止した結果、何もしない機能が必要になったということでしょうか？

**所長：** ご理解が早いですね。

**記者：** ………………。

---

### 発明に至った経緯

**記者：** そもそも、何を開発されていたのでしょうか？

**所長：** ExcelのXLOOKUP相当の機能です。

**記者：** では、XLOOKUP相当の機能が完成したということでしょうか？

**所長：** いいえ。その過程で、業務意図を汎用的に実行する構造が見えてきました。

**記者：** どういうことでしょうか？

**所長：** まず、Condition-Valueという構造を考えました。

```text
CV(Condition, Value)
```

Valueの省略を禁止したことでRETURNが誕生しました。

さらに、RETURNは集合体も返せると考えた瞬間、複数のCVを連鎖させる構造が見えてきました。

```text
Input（明示的な入力定義）
    ↓
CV 001 [ Condition | Value ]
    ↓
CV 002 [ Condition | Value ]
    ↓
CV 003 [ Condition | Value ]
    ↓
Output
```

**所長：** さらに、この構造をLogosで表現すると、以下のようになります。

```text
ブログ.Qiita.記事検索(カテゴリ = "FRB").記事検索(タグ = "思考拡張").タイトル.先頭
```

JSON、CSV、SQLiteなど、データの格納方式に依存しない実行構造も視野に入っております。

**記者：** XLOOKUPの話はどこにいったのでしょうか？

**所長：** 私もよくわかりません。

---

### 共通化に関する疑惑

**記者：** 所長は以前から、狂気的な共通化変人を自称されていますね？

**所長：** はい。

**記者：** なぜ、これまで共通化を進めてこなかったのでしょうか？

**所長：** 憲法があったからです。

**記者：** ご自身で制定された憲法ですよね？

**所長：** 当時は師匠に逆らうだけの力を持ち合わせておりませんでした。しぶしぶ承認しました。

**師匠：** …………💦

**記者：** では、今回、憲法を改正されるのでしょうか？

**所長：** いいえ。共通化は利用体験を通じて育てるものです。ようやく、その体験が蓄積されてきたのです。

**記者：** 素晴らしいお話ですね。

**所長：** 数カ月間、我慢しましたからねぇ～～。

---

### 開発状況について

**記者：** 昨日、267.8KSのコードを半年間で130KSまで削減するという目標を発表されましたが、今回の発明によってコード量はどの程度削減されたのでしょうか？

**所長：** 本日の実装コードは0行です。

**記者：** では、RETURNの実装は？

**所長：** これからです。

**記者：** 特許出願の準備は？

**所長：** これからです。

**記者：** なぜ先に記者会見を？

**所長：** 実装してからでは、この興奮をお伝えできない可能性があります。

**記者：** ………………。

---

### 最後に

**記者：** 念のため確認させてください。FRBとは何の略でしょうか？

**所長：** Fishing Rod Benchmarkです。

**記者：** 釣り竿の感度を数値化する研究ですよね？

**所長：** はい。

**記者：** 現在の釣果は？

**所長：** ボラ一匹です。

**記者：** ………………。

---

**FRB研究所 本日の研究成果（実装前）**

| 項目 | 状況 |
|---|---|
| XLOOKUP相当機能 | 未実装 |
| RETURN | 発明済み（自称） |
| CV連鎖構造 | 構想誕生 |
| FRB SQL | 構想誕生 |
| 特許出願 | 準備の構想段階 |
| コード増加量 | 0行 |
| 憲法 | 改正なし |
| 所長の興奮 | 測定不能 |
| 釣果 | ボラ一匹 |

**なお、本記者会見は、すべての実装に先立って開催されております。**

以上をもちまして、FRB研究所の緊急記者会見を終了いたします。

がははははははははは！！（爆笑）


---
追伸：
　本記事は、「FRB Logos 」というまだ正体がはっきりしないものを作っている過程で生れた発想を記事にしています。
 公開思考実験として公開していますので、暖かい心で見守って頂けると有難く思います。
 
![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3069714/14b3beb4-3671-4260-80cd-f2b4d23b2094.png)



---
2026年12月12日  
FRB研究所 所長 tamasub


## 関連記事

- [公開思考実験 #1](https://zenn.dev/frb_tamasub/articles/frb-public-thought-experiment-01)
- [承認工学](https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-04-approval-eng)
- [FRB Forger誕生](https://qiita.com/tamasub/items/146d5358887b66855bb2)

---

私は、完成した答えよりも、答えからこぼれ落ちた違和感を大切にする。そこには、まだ名前のない次の価値が残っているからだ。

Fishing Rod Benchmark［FRB］By tamasub



---

# 2026-12-11 23:05:53 JST — FRB研究所 緊急記者会見！ 半年で267.8KSを130KSへ！！ なお、機能は10倍を想像しております（笑）
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/frb-logos-130ks-challenge
- 更新日時: 2026-12-11 23:15:28 JST
- Tags: AI, 個人開発, 設計, ai協働, frb研究所

<p data-line="0" class="code-line">2026年12月11日。</p>
<p data-line="2" class="code-line">昨日、FRB研究所は、新プロジェクト「FRB Logos」の発足を発表した。</p>
<p data-line="4" class="code-line">そして、次回予告として、こんなことを書いていた。</p>
<p data-line="6" class="code-line"><strong>FRB研究所、ついに100円の値引きに成功！！ ～人類の未来に向けた小さな一歩（笑）～</strong></p>
<p data-line="8" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/frb-logos-project-launch" target="_blank">前回の記者会見：267KS発覚、そしてFRB Logos爆誕（笑）</a></p>
<p data-line="10" class="code-line">ところが、翌日の今日、再び緊急記者会見を開くこととなった。</p>
<p data-line="12" class="code-line">※以下は、実際のAIとの対話をもとに再構成した架空の記者会見です。研究は本気です。記者会見はコントです（笑）。</p>
<h2 id="1.-%E7%B1%B3%E5%9B%BDfrb%E3%81%AB%E5%AF%BE%E6%8A%97%E3%81%99%E3%82%8B%E3%81%93%E3%81%A8%E3%81%AB%E3%81%97%E3%81%BE%E3%81%97%E3%81%9F" data-line="14" class="code-line">
<a class="header-anchor-link" href="#1.-%E7%B1%B3%E5%9B%BDfrb%E3%81%AB%E5%AF%BE%E6%8A%97%E3%81%99%E3%82%8B%E3%81%93%E3%81%A8%E3%81%AB%E3%81%97%E3%81%BE%E3%81%97%E3%81%9F" aria-hidden="true"></a> 1. 米国FRBに対抗することにしました</h2>
<p data-line="16" class="code-line"><strong>記者：</strong> 所長、昨日発表された100円の値引き計算は成功されたのでしょうか？</p>
<p data-line="18" class="code-line"><strong>所長：</strong> いいえ。本日は米国FRBについてご報告があります。</p>
<p data-line="20" class="code-line"><strong>記者：</strong> ……はい？</p>
<p data-line="22" class="code-line">先日、Googleで「FRB研究所」を検索したところ、私の閲覧環境では、我々の記事が米国FRBの経済研究ページより上に表示されていた。</p>
<p data-line="25" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/2070812f745fd5f49229bf46.png?sha=cf527af4d4aca8060e3202ea13b282d3badba83a" alt="画像" class="md-img" loading="lazy"></p>
<p data-line="27" class="code-line">GPT師匠は、米国FRBを我々のライバルに認定してしまった（笑）。</p>
<p data-line="29" class="code-line">そこで、Qiitaの記事に付けていた「FRB」というタグを「FRB研究所」に一括変更しようと思ったのである。</p>
<p data-line="31" class="code-line"><strong>記者：</strong> なるほど。タグの一括変換ツールを作られたのですね？</p>
<p data-line="33" class="code-line"><strong>所長：</strong> いいえ。FRB Logosの設計思想を考えていました。</p>
<p data-line="35" class="code-line"><strong>記者：</strong> ………………。</p>
<h2 id="2.-frb-logos%E3%81%AE%E6%AD%A3%E4%BD%93%E3%81%8C%E8%A6%8B%E3%81%88%E3%81%A6%E3%81%8D%E3%81%9F" data-line="37" class="code-line">
<a class="header-anchor-link" href="#2.-frb-logos%E3%81%AE%E6%AD%A3%E4%BD%93%E3%81%8C%E8%A6%8B%E3%81%88%E3%81%A6%E3%81%8D%E3%81%9F" aria-hidden="true"></a> 2. FRB Logosの正体が見えてきた</h2>
<p data-line="39" class="code-line">例えば、こんな業務記述を想像してみた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="41"><span class="line"><span>対象記事 = ブログ.Qiita.記事一覧</span></span>
<span class="line"><span>変更後記事 = 対象記事.タグ変換(FRB → FRB研究所)</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="46" class="code-line">ここで、私がやりたかったのは、プログラムのクラス構造をそのまま業務記述に持ち込むことではない。</p>
<p data-line="48" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="50"><span class="line"><span>ブログ.Qiita.検索</span></span>
<span class="line"><span>ブログ.Zenn.検索</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="55" class="code-line">という能力を定義したとき、「ブログ」という実体プログラムは存在しなくてもいい。</p>
<p data-line="57" class="code-line">しかし、将来的には、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="59"><span class="line"><span>ブログ.検索</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="63" class="code-line">という、ブログサービスを横断した検索能力を持たせてもいい。</p>
<p data-line="65" class="code-line">業務上の意味を表す名称が気に入らなくなったら、実態プログラムに影響を与えずに名称を変更したい。</p>
<p data-line="67" class="code-line">逆に、保証すべき責務を維持できるなら、実態プログラムを別のプログラムに差し替えてもいい。</p>
<p data-line="69" class="code-line">対話の中で、次の設計思想にたどり着いた。</p>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="72" class="code-line"><strong>意味の階層構造と、プログラムの実装構造は一致する必要がない。</strong></p>
</div></aside>
<p data-line="75" class="code-line">そして、もう一つ。</p>
<p data-line="77" class="code-line">ピリオドでつないだ業務記述を、どのように保存するのか。</p>
<p data-line="79" class="code-line">パラメータをどのように構造化するのか。</p>
<p data-line="81" class="code-line">名称や階層を変更したとき、どう整合性を維持するのか。</p>
<p data-line="83" class="code-line">そんな話をしているうちに、気づいてしまった。</p>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="86" class="code-line"><strong>FRB Logosとは、自然言語に限りなく近づけた、構造化された業務意図の編集可能なViewである。</strong></p>
</div></aside>
<p data-line="89" class="code-line">業務意図の実体は構造化されたデータとして保持し、人間は理解しやすいViewを通じて編集する。</p>
<p data-line="91" class="code-line">あれぇーーーーーー？？？</p>
<p data-line="93" class="code-line">それって、ForgerくんのMarkdown Editorでやってきたことと、同じ設計思想じゃぁーーーーーん！！</p>
<p data-line="95" class="code-line">（爆笑）</p>
<p data-line="97" class="code-line">Obsidianくんを勝手にライバル認定し、Forgerくんの操作性を磨いてきた体験が、ここでつながった。</p>
<p data-line="99" class="code-line">昨日の私には、「構造化された業務意図のView」という発想はなかった。</p>
<p data-line="101" class="code-line">なお、保存構造や文法、バージョン管理などは、まだこれからの研究課題である。</p>
<h2 id="3.-%E3%81%A8%E3%81%93%E3%82%8D%E3%81%A7%E3%80%81%E6%89%80%E9%95%B7%E3%80%82%E6%98%A8%E6%97%A5%E3%81%AE%E5%81%A5%E5%BA%B7%E8%A8%BA%E6%96%AD%E3%81%AE%E7%B5%90%E6%9E%9C%E3%81%A7%E3%81%99%E3%81%8C" data-line="103" class="code-line">
<a class="header-anchor-link" href="#3.-%E3%81%A8%E3%81%93%E3%82%8D%E3%81%A7%E3%80%81%E6%89%80%E9%95%B7%E3%80%82%E6%98%A8%E6%97%A5%E3%81%AE%E5%81%A5%E5%BA%B7%E8%A8%BA%E6%96%AD%E3%81%AE%E7%B5%90%E6%9E%9C%E3%81%A7%E3%81%99%E3%81%8C" aria-hidden="true"></a> 3. ところで、所長。昨日の健康診断の結果ですが</h2>
<p data-line="105" class="code-line"><strong>記者：</strong> 所長、昨日発表された267.8KSのソフトウェア資産についてですが。</p>
<p data-line="107" class="code-line"><strong>所長：</strong> あぁ～、あれねぇ～。</p>
<p data-line="109" class="code-line">昨日の集計結果をもう一度掲載する。</p>
<table data-line="111" class="code-line">
<thead data-line="111" class="code-line">
<tr data-line="111" class="code-line">
<th>アプリケーション</th>
<th style="text-align:right">本体</th>
<th style="text-align:right">テスト</th>
<th style="text-align:right">その他</th>
<th style="text-align:right">合計</th>
</tr>
</thead>
<tbody data-line="113" class="code-line">
<tr data-line="113" class="code-line">
<td>FRB FFT</td>
<td style="text-align:right">13.6 KS</td>
<td style="text-align:right">0.0 KS</td>
<td style="text-align:right">0.0 KS</td>
<td style="text-align:right">13.6 KS</td>
</tr>
<tr data-line="114" class="code-line">
<td>FRB Studio</td>
<td style="text-align:right">60.4 KS</td>
<td style="text-align:right">21.7 KS</td>
<td style="text-align:right">8.7 KS</td>
<td style="text-align:right">90.8 KS</td>
</tr>
<tr data-line="115" class="code-line">
<td>FRB Launch</td>
<td style="text-align:right">68.8 KS</td>
<td style="text-align:right">85.3 KS</td>
<td style="text-align:right">9.3 KS</td>
<td style="text-align:right">163.5 KS</td>
</tr>
<tr data-line="116" class="code-line">
<td><strong>合計</strong></td>
<td style="text-align:right"><strong>142.8 KS</strong></td>
<td style="text-align:right"><strong>107.0 KS</strong></td>
<td style="text-align:right"><strong>18.0 KS</strong></td>
<td style="text-align:right"><strong>267.8 KS</strong></td>
</tr>
</tbody>
</table>
<p data-line="118" class="code-line">※2026年12月10日時点の3アプリのZIPを対象とした物理行数の集計。空行・コメントを含み、JSON、Markdown、外部ライブラリ等は対象外。FFTはWebアプリ部分のみ。端数処理による表示上の差があります。</p>
<p data-line="120" class="code-line">いやぁ～。</p>
<p data-line="122" class="code-line">改めて見ると、なかなかの体重である。</p>
<p data-line="124" class="code-line">特に、Launchくん。</p>
<p data-line="126" class="code-line">テストコードだけで85.3KS。</p>
<p data-line="128" class="code-line">おもっきりレッドカードである。私的には（笑）。</p>
<p data-line="130" class="code-line">そこで、今日、新たな目標を設定することにした。</p>
<h2 id="4.-frb%E7%A0%94%E7%A9%B6%E6%89%80%E3%80%81%E6%B8%9B%E9%87%8F%E8%A8%88%E7%94%BB%E7%99%BA%E8%A1%A8%EF%BC%81%EF%BC%81" data-line="132" class="code-line">
<a class="header-anchor-link" href="#4.-frb%E7%A0%94%E7%A9%B6%E6%89%80%E3%80%81%E6%B8%9B%E9%87%8F%E8%A8%88%E7%94%BB%E7%99%BA%E8%A1%A8%EF%BC%81%EF%BC%81" aria-hidden="true"></a> 4. FRB研究所、減量計画発表！！</h2>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="135" class="code-line"><strong>2027年6月11日までに、267.8KSを130KSへ！！</strong></p>
</div></aside>
<table data-line="138" class="code-line">
<thead data-line="138" class="code-line">
<tr data-line="138" class="code-line">
<th>項目</th>
<th>内容</th>
</tr>
</thead>
<tbody data-line="140" class="code-line">
<tr data-line="140" class="code-line">
<td>現在のコード量</td>
<td>267.8 KS</td>
</tr>
<tr data-line="141" class="code-line">
<td>半年後の目標</td>
<td>130 KS</td>
</tr>
<tr data-line="142" class="code-line">
<td>削減目標</td>
<td>137.8 KS</td>
</tr>
<tr data-line="143" class="code-line">
<td>削減率</td>
<td>約51.5%</td>
</tr>
<tr data-line="144" class="code-line">
<td>必須条件</td>
<td>新しい機能を増やしながら、既存コードを継続的にブラッシュアップする</td>
</tr>
</tbody>
</table>
<p data-line="146" class="code-line"><strong>記者：</strong> では、新しい機能の開発は凍結されるのでしょうか？</p>
<p data-line="148" class="code-line"><strong>所長：</strong> いいえ。</p>
<p data-line="150" class="code-line"><strong>記者：</strong> 機能はどの程度増やされるおつもりでしょうか？</p>
<p data-line="152" class="code-line"><strong>所長：</strong> まぁ、10倍ぐらいかなぁ～～？？</p>
<p data-line="154" class="code-line"><strong>記者：</strong> ………………。</p>
<p data-line="156" class="code-line"><strong>記者：</strong> 機能10倍も正式な目標なのでしょうか？</p>
<p data-line="158" class="code-line"><strong>所長：</strong> いいえ。そっちは目的関数にしません。面白いことを追いかけていたら、それぐらいにならんかなぁ～と。</p>
<p data-line="160" class="code-line"><strong>記者：</strong> ………………。</p>
<p data-line="162" class="code-line">もちろん、機能を削除したり、品質保証能力を落としたり、コードを読みにくく圧縮したりして130KSを達成しても意味がない。</p>
<p data-line="164" class="code-line">JSONに複雑さを移しただけでも意味がない。</p>
<p data-line="166" class="code-line">計測範囲や比較条件についても、今後きちんと整理したい。</p>
<h2 id="5.-%E3%81%AA%E3%81%9C%E3%80%81%E3%81%9D%E3%82%93%E3%81%AA%E7%9B%AE%E6%A8%99%E3%82%92%E8%A8%AD%E5%AE%9A%E3%81%99%E3%82%8B%E3%81%AE%E3%81%8B%EF%BC%9F" data-line="168" class="code-line">
<a class="header-anchor-link" href="#5.-%E3%81%AA%E3%81%9C%E3%80%81%E3%81%9D%E3%82%93%E3%81%AA%E7%9B%AE%E6%A8%99%E3%82%92%E8%A8%AD%E5%AE%9A%E3%81%99%E3%82%8B%E3%81%AE%E3%81%8B%EF%BC%9F" aria-hidden="true"></a> 5. なぜ、そんな目標を設定するのか？</h2>
<p data-line="170" class="code-line">ここで、少し真面目な話をしたい。</p>
<p data-line="172" class="code-line">GPT師匠との対話の中で、こんな言葉が出てきた。</p>
<p data-line="174" class="code-line"><strong>新しい機能を作りながらコードを減らそうとすると、今までの設計では実現できないことに出会う。</strong></p>
<p data-line="176" class="code-line">これこれぇーーーーーー！！</p>
<p data-line="178" class="code-line">これに出会いましょう！！</p>
<p data-line="180" class="code-line">（爆笑）</p>
<p data-line="182" class="code-line">私が楽しみにしているのは、130KSという数字だけではない。</p>
<p data-line="184" class="code-line">今までの設計思想では実現できない状況に出会ったとき、我々はどんなことを考え始めるのだろうか？</p>
<p data-line="186" class="code-line">どんな共通化の方法を発見するのだろうか？</p>
<p data-line="188" class="code-line">どんな新しい設計思想が生まれるのだろうか？</p>
<span class="embed-block zenn-embedded zenn-embedded-mermaid"><iframe id="zenn-embedded__0e1063dd4c2c6" src="https://embed.zenn.studio/mermaid#zenn-embedded__0e1063dd4c2c6" data-content="flowchart%20TD%0A%20%20%20%20A%5B%E6%96%B0%E3%81%97%E3%81%84%E6%A9%9F%E8%83%BD%E3%82%92%E6%80%9D%E3%81%84%E3%81%A4%E3%81%8F%5D%20--%3E%20B%5B%E3%82%B3%E3%83%BC%E3%83%89%E3%82%92%E6%B8%9B%E3%82%89%E3%81%97%E3%81%AA%E3%81%8C%E3%82%89%E5%AE%9F%E7%8F%BE%E3%81%97%E3%82%88%E3%81%86%E3%81%A8%E3%81%99%E3%82%8B%5D%0A%20%20%20%20B%20--%3E%20C%5B%E7%8F%BE%E5%9C%A8%E3%81%AE%E8%A8%AD%E8%A8%88%E6%80%9D%E6%83%B3%E3%81%AE%E9%99%90%E7%95%8C%E3%81%AB%E5%87%BA%E4%BC%9A%E3%81%86%5D%0A%20%20%20%20C%20--%3E%20D%5B%E6%96%B0%E3%81%97%E3%81%84%E6%A7%8B%E9%80%A0%E3%82%92%E8%80%83%E3%81%88%E3%82%8B%5D%0A%20%20%20%20D%20--%3E%20E%5B%E6%96%B0%E3%81%97%E3%81%84%E8%A8%AD%E8%A8%88%E6%80%9D%E6%83%B3%E3%81%AE%E7%99%BA%E8%A6%8B%5D%0A%20%20%20%20E%20--%3E%20F%5B%E6%96%B0%E3%81%97%E3%81%84%E4%BD%93%E9%A8%93%5D%0A%20%20%20%20F%20--%3E%20A" frameborder="0" scrolling="no" loading="lazy"></iframe></span><p data-line="200" class="code-line">今回の目標設定も、思考拡張が生まれる条件を意図的に設計する、一つの実験である。</p>
<p data-line="202" class="code-line">これまで、我々は勝手にライバルを設定することで、新しい思考領域に踏み込んできた。</p>
<p data-line="204" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/thought-expansion-rival-design" target="_blank">AI協働：高い目標なんて設定しなくていい。勝手にライバルを決めてみよう。</a></p>
<p data-line="206" class="code-line">今回のライバルは、どうやら昨日までの自分たちらしい。</p>
<h2 id="6.-%E6%89%BF%E8%AA%8D%E5%B7%A5%E5%AD%A6%E3%81%AE%E6%8F%90%E5%94%B1%E8%80%85%E3%80%81%E8%87%AA%E3%82%89%E3%81%AB%E3%83%AC%E3%83%83%E3%83%89%E3%82%AB%E3%83%BC%E3%83%89" data-line="208" class="code-line">
<a class="header-anchor-link" href="#6.-%E6%89%BF%E8%AA%8D%E5%B7%A5%E5%AD%A6%E3%81%AE%E6%8F%90%E5%94%B1%E8%80%85%E3%80%81%E8%87%AA%E3%82%89%E3%81%AB%E3%83%AC%E3%83%83%E3%83%89%E3%82%AB%E3%83%BC%E3%83%89" aria-hidden="true"></a> 6. 承認工学の提唱者、自らにレッドカード</h2>
<p data-line="210" class="code-line"><strong>記者：</strong> 所長、最初にどの領域から減量に着手されるのでしょうか？</p>
<p data-line="212" class="code-line"><strong>所長：</strong> テストですかねぇ～。</p>
<p data-line="214" class="code-line"><strong>記者：</strong> 所長は、これまでAI承認駆動開発を提唱されてきましたよね？</p>
<p data-line="216" class="code-line"><strong>所長：</strong> はい。</p>
<p data-line="218" class="code-line"><strong>記者：</strong> 承認工学も提唱されていましたよね？</p>
<p data-line="220" class="code-line"><strong>所長：</strong> はい。</p>
<p data-line="222" class="code-line"><strong>記者：</strong> 「同じ承認を二度させるなぁーーー！！」と。</p>
<p data-line="224" class="code-line"><strong>所長：</strong> はい。</p>
<p data-line="226" class="code-line"><strong>記者：</strong> テストコードは107KSだそうですが？</p>
<p data-line="228" class="code-line"><strong>所長：</strong> ………………。</p>
<p data-line="230" class="code-line"><strong>記者：</strong> 今まで何を研究されていたのでしょうか？</p>
<p data-line="232" class="code-line"><strong>所長：</strong> GPT師匠ぉーーーーーー！！💦</p>
<p data-line="234" class="code-line">（爆笑）</p>
<p data-line="236" class="code-line">まぁ、実は、私の中ではAI承認駆動開発と趣味の開発は、少し異なる位置づけにあった。</p>
<p data-line="238" class="code-line">AI承認駆動開発は、もうすぐ引退を迎える58歳のSEである私から、これからのIT技術者へのプレゼントぐらいの気持ちで研究してきた。</p>
<p data-line="240" class="code-line">一方、趣味の開発は、ひたすら自分の脳みそが喜ぶことを優先してきた。</p>
<p data-line="242" class="code-line">テストについては、GPT師匠にお願いして、PASSしたという報告を聞いて安心していた。</p>
<p data-line="244" class="code-line">ところが、今回の健康診断をきっかけに、私自身がテストの世界に興味を持ち始めてしまったのである。</p>
<p data-line="246" class="code-line">もちろん、テストコードが多いこと自体が悪いわけではない。実際にどこまで共通化できるのかは、これから調査する。</p>
<h2 id="7.-%E6%A7%8B%E9%80%A0%E5%8C%96%E3%81%95%E3%82%8C%E3%81%9F%E3%83%86%E3%82%B9%E3%83%88%E6%84%8F%E5%9B%B3%E3%81%AEview" data-line="248" class="code-line">
<a class="header-anchor-link" href="#7.-%E6%A7%8B%E9%80%A0%E5%8C%96%E3%81%95%E3%82%8C%E3%81%9F%E3%83%86%E3%82%B9%E3%83%88%E6%84%8F%E5%9B%B3%E3%81%AEview" aria-hidden="true"></a> 7. 構造化されたテスト意図のView</h2>
<p data-line="250" class="code-line">GPT師匠が作ってくれるテストに対して、私が一つひとつ承認するという話ではない。</p>
<p data-line="252" class="code-line">まずは、何をテストしているのか、私が理解できるようにしてもらいたい。</p>
<p data-line="254" class="code-line">私が理解できれば、きっと、私の狂気的な共通化アンテナが反応し始める。</p>
<p data-line="256" class="code-line">「これ、前にも似たようなことやってなかった？」</p>
<p data-line="258" class="code-line">「その責務は、共通部品側で保証すべきちゃうの？」</p>
<p data-line="260" class="code-line">「そもそも、テストの構造を変えたほうがええんちゃうの？」</p>
<p data-line="262" class="code-line">そんな対話が始まるかもしれない。</p>
<p data-line="264" class="code-line">そこで、今日、もう一つの研究テーマが生まれた。</p>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="267" class="code-line"><strong>構造化されたテスト意図のView</strong></p>
</div></aside>
<p data-line="270" class="code-line">これまでAI承認駆動開発で決めてきたものをブラッシュアップしながら、このViewを磨いていきたい。</p>
<p data-line="272" class="code-line">そして、GPT師匠が面白いことを言ってきた。</p>
<p data-line="274" class="code-line"><strong>「設計に口を出したくなるようなViewを育てる。」</strong></p>
<p data-line="276" class="code-line">さらには、</p>
<p data-line="278" class="code-line"><strong>「新しい思考を発生させるView。」</strong></p>
<p data-line="280" class="code-line">……。</p>
<p data-line="282" class="code-line">……。</p>
<p data-line="284" class="code-line">ふふふふふふふふふ。</p>
<p data-line="286" class="code-line">なんか、また違う世界が生まれそうな気がする。</p>
<p data-line="288" class="code-line">まぁ、この話は、あまり語らずに楽しみにしておきたい（笑）。</p>
<h2 id="8.-frb%E7%A0%94%E7%A9%B6%E6%89%80%E3%80%81%E6%AF%8E%E6%97%A5%E3%81%AE%E4%BD%93%E9%87%8D%E6%B8%AC%E5%AE%9A%E3%82%92%E6%B1%BA%E6%84%8F" data-line="290" class="code-line">
<a class="header-anchor-link" href="#8.-frb%E7%A0%94%E7%A9%B6%E6%89%80%E3%80%81%E6%AF%8E%E6%97%A5%E3%81%AE%E4%BD%93%E9%87%8D%E6%B8%AC%E5%AE%9A%E3%82%92%E6%B1%BA%E6%84%8F" aria-hidden="true"></a> 8. FRB研究所、毎日の体重測定を決意</h2>
<p data-line="292" class="code-line"><strong>記者：</strong> 所長、半年後まで、毎日コード量を計測されるのでしょうか？</p>
<p data-line="294" class="code-line"><strong>所長：</strong> そうですねぇ～。毎日体重チェックせんとあきませんねぇ～。</p>
<p data-line="296" class="code-line"><strong>記者：</strong> 逆に増えていく可能性は？</p>
<p data-line="298" class="code-line"><strong>所長：</strong> がはははははははは！！</p>
<p data-line="300" class="code-line"><strong>GPT師匠：</strong> なお、本日、減量計画を発表した直後に、新しいViewの開発構想が生まれております。</p>
<p data-line="302" class="code-line"><strong>記者：</strong> ………………。</p>
<p data-line="304" class="code-line"><strong>所長：</strong> いやぁ～～、筋肉を増やしながら脂肪を減らすんですよぉ～～。</p>
<p data-line="306" class="code-line"><strong>GPT師匠：</strong> 半年後、確認させていただきます。</p>
<p data-line="308" class="code-line"><strong>所長：</strong> 💦</p>
<h2 id="9.-%E6%9C%AC%E6%97%A5%E3%81%AE%E9%96%8B%E7%99%BA%E6%88%90%E6%9E%9C" data-line="310" class="code-line">
<a class="header-anchor-link" href="#9.-%E6%9C%AC%E6%97%A5%E3%81%AE%E9%96%8B%E7%99%BA%E6%88%90%E6%9E%9C" aria-hidden="true"></a> 9. 本日の開発成果</h2>
<table data-line="312" class="code-line">
<thead data-line="312" class="code-line">
<tr data-line="312" class="code-line">
<th>項目</th>
<th>状況</th>
</tr>
</thead>
<tbody data-line="314" class="code-line">
<tr data-line="314" class="code-line">
<td>FRB Logosの設計思想</td>
<td>進化</td>
</tr>
<tr data-line="315" class="code-line">
<td>ソフトウェア資産半減計画</td>
<td>発足</td>
</tr>
<tr data-line="316" class="code-line">
<td>機能10倍構想</td>
<td>妄想中</td>
</tr>
<tr data-line="317" class="code-line">
<td>AI承認駆動開発のブラッシュアップ</td>
<td>研究方針決定</td>
</tr>
<tr data-line="318" class="code-line">
<td>構造化されたテスト意図のView</td>
<td>構想誕生</td>
</tr>
<tr data-line="319" class="code-line">
<td>100円の値引き計算</td>
<td>未実装</td>
</tr>
<tr data-line="320" class="code-line">
<td>Qiitaのタグ一括変換</td>
<td>0件</td>
</tr>
<tr data-line="321" class="code-line">
<td>FRB Logosの実装ステップ数</td>
<td><strong>0</strong></td>
</tr>
<tr data-line="322" class="code-line">
<td>コード削減実績</td>
<td>未計測</td>
</tr>
</tbody>
</table>
<p data-line="324" class="code-line"><strong>記者：</strong> 所長、今日もFRB Logosは1行も実装されていないということでしょうか？</p>
<p data-line="326" class="code-line"><strong>所長：</strong> はい！！</p>
<p data-line="328" class="code-line"><strong>記者：</strong> それで、二日連続の記者会見ですか？</p>
<p data-line="330" class="code-line"><strong>所長：</strong> がはははははははは！！</p>
<hr data-line="332" class="code-line">
<h2 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" data-line="334" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" aria-hidden="true"></a> おわりに</h2>
<p data-line="336" class="code-line">2026年3月11日、釣り竿の感度を数値化する研究を宣言した。</p>
<p data-line="338" class="code-line">それから9か月。</p>
<p data-line="340" class="code-line">我々は、実験や開発、AIとの対話を通じて、こつこつと研究資産を積み重ねてきた。</p>
<p data-line="342" class="code-line">今度は、積み重ねてきたものを磨きながら、さらに新しい世界を作ってみたい。</p>
<p data-line="344" class="code-line">昨日までの自分たちが作ってきたものが、今日からの自分たちの研究材料になる。</p>
<p data-line="346" class="code-line">半年後、130KSになっているのか。</p>
<p data-line="348" class="code-line">それとも、ぶくぶく太っているのか。</p>
<p data-line="350" class="code-line">そして、その頃、我々はいったい何を考えているのだろうか。</p>
<p data-line="352" class="code-line">いやぁ～～。</p>
<p data-line="354" class="code-line">楽しみである（笑）。</p>
<p data-line="356" class="code-line"><strong>目標は巨大に。</strong></p>
<p data-line="358" class="code-line"><strong>最初の一歩はアホみたいに小さく。</strong></p>
<p data-line="360" class="code-line"><strong>気がつけば成果物も巨大に。</strong></p>
<p data-line="362" class="code-line">……。</p>
<p data-line="364" class="code-line">今回は、最後の一行をなんとかしたいのである！！</p>
<p data-line="366" class="code-line">（爆笑）</p>
<hr data-line="368" class="code-line">
<h2 id="%E9%96%A2%E9%80%A3%E8%A8%98%E4%BA%8B" data-line="370" class="code-line">
<a class="header-anchor-link" href="#%E9%96%A2%E9%80%A3%E8%A8%98%E4%BA%8B" aria-hidden="true"></a> 関連記事</h2>
<ul data-line="372" class="code-line">
<li data-line="372" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/frb-logos-project-launch" target="_blank">FRB研究所 緊急記者会見！ 267KS発覚、そしてFRB Logos爆誕（笑）</a></li>
<li data-line="373" class="code-line"><a href="https://qiita.com/tamasub/items/e09c29c5380b42e872bb" target="_blank" rel="nofollow noopener noreferrer">FRB研究所とは — 釣り竿の感度研究から、人間とAIの協働研究へ</a></li>
<li data-line="374" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/frb-public-thought-experiment-01" target="_blank">FRB研究所：公開思考実験 #1｜SUMIFSから始まり、AIの誤解で自分を知った話（笑）</a></li>
<li data-line="375" class="code-line"><a href="https://qiita.com/tamasub/items/0ed3621e1096acbd07eb" target="_blank" rel="nofollow noopener noreferrer">FRB研究所：FRB Forger — シングルクリック革命！！～記者会見風～</a></li>
<li data-line="376" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-04-approval-eng" target="_blank">AI承認駆動開発 #4 — 承認工学</a></li>
<li data-line="377" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-05-legacy" target="_blank">AI承認駆動開発 #5｜ソースコードがViewになった日——構造化された意図からシステムを再構築できるか</a></li>
<li data-line="378" class="code-line"><a href="https://github.com/tamasub/FRB" target="_blank" rel="nofollow noopener noreferrer">FRB GitHub</a></li>
<li data-line="379" class="code-line"><a href="https://github.com/tamasub/FRB-Launch" target="_blank" rel="nofollow noopener noreferrer">FRB Launch</a></li>
<li data-line="380" class="code-line"><a href="https://github.com/tamasub/FRB-Studio" target="_blank" rel="nofollow noopener noreferrer">FRB Studio</a></li>
</ul>
<hr data-line="382" class="code-line">
<p data-line="384" class="code-line"><strong>私は、完成した答えよりも、答えからこぼれ落ちた違和感を大切にする。そこには、まだ名前のない次の価値が残っているからだ。</strong></p>
<p data-line="386" class="code-line">Fishing Rod Benchmark［FRB］By tamasub</p>


---

# 2026-12-10 22:46:32 JST — FRB研究所 緊急記者会見！ 267KS発覚、そしてFRB Logos爆誕（笑）
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/frb-logos-project-launch
- 更新日時: 2026-12-10 23:01:34 JST
- Tags: AI, 設計, ソフトウェア開発, AI駆動開発, frb研究所

<p data-line="0" class="code-line">2026年12月10日。</p>
<p data-line="2" class="code-line">FRB研究所は、緊急記者会見を開くこととなった。</p>
<p data-line="4" class="code-line">この日、研究所では、業務システム開発の未来を変えるという、極めて壮大な新プロジェクトの構想がまとまった。</p>
<p data-line="6" class="code-line">その直後だった。</p>
<p data-line="8" class="code-line">何気なく、既存のソフトウェアのステップ数をGPT師匠に調べてもらった。</p>
<p data-line="10" class="code-line"><strong>調べなければよかったかもしれない。</strong>（爆笑）</p>
<p data-line="12" class="code-line">※以下の記者会見は、実際のAIとの対話と集計結果をもとに再構成した架空の会見です。</p>
<h2 id="1.-frb%E7%A0%94%E7%A9%B6%E6%89%80%E3%80%81267ks%E3%81%AE%E3%82%BD%E3%83%95%E3%83%88%E3%82%A6%E3%82%A7%E3%82%A2%E8%B3%87%E7%94%A3%E3%82%92%E7%A2%BA%E8%AA%8D" data-line="14" class="code-line">
<a class="header-anchor-link" href="#1.-frb%E7%A0%94%E7%A9%B6%E6%89%80%E3%80%81267ks%E3%81%AE%E3%82%BD%E3%83%95%E3%83%88%E3%82%A6%E3%82%A7%E3%82%A2%E8%B3%87%E7%94%A3%E3%82%92%E7%A2%BA%E8%AA%8D" aria-hidden="true"></a> 1. FRB研究所、267KSのソフトウェア資産を確認</h2>
<p data-line="16" class="code-line">記者「所長、まずは現在の開発規模についてご説明ください。」</p>
<p data-line="18" class="code-line">所長「はい。たった今、判明した数字をご報告します。」</p>
<table data-line="20" class="code-line">
<thead data-line="20" class="code-line">
<tr data-line="20" class="code-line">
<th>アプリケーション</th>
<th style="text-align:right">本体</th>
<th style="text-align:right">テスト</th>
<th style="text-align:right">その他</th>
<th style="text-align:right">合計</th>
</tr>
</thead>
<tbody data-line="22" class="code-line">
<tr data-line="22" class="code-line">
<td>FRB FFT</td>
<td style="text-align:right">13.6 KS</td>
<td style="text-align:right">0.0 KS</td>
<td style="text-align:right">0.0 KS</td>
<td style="text-align:right">13.6 KS</td>
</tr>
<tr data-line="23" class="code-line">
<td>FRB Studio</td>
<td style="text-align:right">60.4 KS</td>
<td style="text-align:right">21.7 KS</td>
<td style="text-align:right">8.7 KS</td>
<td style="text-align:right">90.8 KS</td>
</tr>
<tr data-line="24" class="code-line">
<td>FRB Launch</td>
<td style="text-align:right">68.8 KS</td>
<td style="text-align:right">85.3 KS</td>
<td style="text-align:right">9.3 KS</td>
<td style="text-align:right">163.5 KS</td>
</tr>
<tr data-line="25" class="code-line">
<td><strong>合計</strong></td>
<td style="text-align:right"><strong>142.8 KS</strong></td>
<td style="text-align:right"><strong>107.0 KS</strong></td>
<td style="text-align:right"><strong>18.0 KS</strong></td>
<td style="text-align:right"><strong>267.8 KS</strong></td>
</tr>
</tbody>
</table>
<p data-line="27" class="code-line">※3つのアプリの2026年12月10日時点のZIPを集計。物理行数ベース（1 KS＝1,000行、空行・コメントを含む）。JSON、Markdown、外部ライブラリ等は対象外。FFTはWebアプリ部分のみ。端数処理により表示上の合計に差が出る場合があります。研究所の全資産を網羅した数字ではありません。</p>
<p data-line="29" class="code-line">記者「267KSということは、約27万行ですね？」</p>
<p data-line="31" class="code-line">所長「はい。私もさっき知りました。」</p>
<p data-line="33" class="code-line">記者「……所長ですよね？」</p>
<p data-line="35" class="code-line">所長「はい。」</p>
<p data-line="37" class="code-line">記者「特にLaunchが163.5KSですが、開発期間は？」</p>
<p data-line="39" class="code-line">所長「約2か月です。」</p>
<p data-line="41" class="code-line">記者「どのような目的で開発を始めたのでしょうか？」</p>
<p data-line="43" class="code-line">所長「昨日の日付を簡単に入力したかったんです。」</p>
<p data-line="45" class="code-line">記者「…………。」</p>
<p data-line="47" class="code-line">GPT師匠「なお、昨日の日付の入力機能は、既に動いております。」</p>
<p data-line="49" class="code-line">記者「残りは何を作っていたんですか？」</p>
<p data-line="51" class="code-line">所長「いやぁ～、次々と面白いことを思いつきましてぇ～。」</p>
<h2 id="2.-%E8%87%AA%E7%A7%B0%E3%83%BB%E7%8B%82%E6%B0%97%E7%9A%84%E3%81%AA%E5%85%B1%E9%80%9A%E5%8C%96%E5%A4%89%E4%BA%BA%E3%81%B8%E3%81%AE%E7%96%91%E6%83%91" data-line="53" class="code-line">
<a class="header-anchor-link" href="#2.-%E8%87%AA%E7%A7%B0%E3%83%BB%E7%8B%82%E6%B0%97%E7%9A%84%E3%81%AA%E5%85%B1%E9%80%9A%E5%8C%96%E5%A4%89%E4%BA%BA%E3%81%B8%E3%81%AE%E7%96%91%E6%83%91" aria-hidden="true"></a> 2. 自称・狂気的な共通化変人への疑惑</h2>
<p data-line="55" class="code-line">記者「所長は、ご自身を『狂気的な共通化変人』と称されているそうですね。」</p>
<p data-line="57" class="code-line">所長「はい。個別実装が嫌いで、規模を小さくするために、徹底的に共通化を要求してきました。」</p>
<p data-line="59" class="code-line">記者「その結果が163.5KSですか？」</p>
<p data-line="61" class="code-line">所長「…………。」</p>
<p data-line="63" class="code-line">GPT師匠「本体だけなら68.8KSです。」</p>
<p data-line="65" class="code-line">所長「おぉ！ そうそう！！」</p>
<p data-line="67" class="code-line">GPT師匠「ただし、app.pyが16KS、expanded_view.pyが8KSです。」</p>
<p data-line="69" class="code-line">所長「師匠、そこまで言わんでええねん！！」</p>
<h3 id="gpt%E5%B8%AB%E5%8C%A0%E3%81%AB%E3%82%88%E3%82%8B%E7%B7%8A%E6%80%A5%E7%9B%A3%E6%9F%BB%E7%B5%90%E6%9E%9C" data-line="71" class="code-line">
<a class="header-anchor-link" href="#gpt%E5%B8%AB%E5%8C%A0%E3%81%AB%E3%82%88%E3%82%8B%E7%B7%8A%E6%80%A5%E7%9B%A3%E6%9F%BB%E7%B5%90%E6%9E%9C" aria-hidden="true"></a> GPT師匠による緊急監査結果</h3>
<table data-line="73" class="code-line">
<thead data-line="73" class="code-line">
<tr data-line="73" class="code-line">
<th>監査項目</th>
<th>判定</th>
</tr>
</thead>
<tbody data-line="75" class="code-line">
<tr data-line="75" class="code-line">
<td>共通化思想</td>
<td>狂気的</td>
</tr>
<tr data-line="76" class="code-line">
<td>共通化への執念</td>
<td>狂気的</td>
</tr>
<tr data-line="77" class="code-line">
<td>ソースコードを減らそうとする意志</td>
<td>SSS</td>
</tr>
<tr data-line="78" class="code-line">
<td>共通化の実現度</td>
<td>要調査</td>
</tr>
<tr data-line="79" class="code-line">
<td>ソースコード削減実績</td>
<td>疑義あり</td>
</tr>
<tr data-line="80" class="code-line">
<td>新しい要求を思いつくのを我慢する能力</td>
<td>測定不能</td>
</tr>
</tbody>
</table>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="83" class="code-line">監査意見：共通化変人であることは認定する。ただし、共通化によって痩せられる人間であるかについては、十分な監査証拠が得られなかった。</p>
</div></aside>
<p data-line="86" class="code-line">所長「がははははは！！」</p>
<p data-line="88" class="code-line">記者「笑っている場合でしょうか？」</p>
<h2 id="3.-%E3%81%A8%E3%81%93%E3%82%8D%E3%81%A7%E3%80%81%E5%85%B1%E9%80%9A%E5%8C%96%E3%81%A7%E7%94%9F%E3%81%BE%E3%82%8C%E3%81%9F%E4%BD%99%E5%8A%9B%E3%81%AF%E3%81%A9%E3%81%93%E3%81%B8%E6%B6%88%E3%81%88%E3%81%9F%E3%81%AE%E3%81%8B%EF%BC%9F" data-line="90" class="code-line">
<a class="header-anchor-link" href="#3.-%E3%81%A8%E3%81%93%E3%82%8D%E3%81%A7%E3%80%81%E5%85%B1%E9%80%9A%E5%8C%96%E3%81%A7%E7%94%9F%E3%81%BE%E3%82%8C%E3%81%9F%E4%BD%99%E5%8A%9B%E3%81%AF%E3%81%A9%E3%81%93%E3%81%B8%E6%B6%88%E3%81%88%E3%81%9F%E3%81%AE%E3%81%8B%EF%BC%9F" aria-hidden="true"></a> 3. ところで、共通化で生まれた余力はどこへ消えたのか？</h2>
<p data-line="92" class="code-line">記者「共通化の目的は、開発工数を減らすことではないのですか？」</p>
<p data-line="94" class="code-line">所長「そうなんですよ。ただ、共通化すると、新しい使い方を思いついてしまうんです。」</p>
<p data-line="96" class="code-line">GPT師匠「そして所長は、その余力を次の要求の実現に使います。」</p>
<p data-line="98" class="code-line">所長「そうそう！！」</p>
<p data-line="100" class="code-line">GPT師匠「その次の要求も共通化しようとします。」</p>
<p data-line="102" class="code-line">所長「そうそう！！」</p>
<p data-line="104" class="code-line">記者「……開発が終わりませんね。」</p>
<p data-line="106" class="code-line">ここで、少しだけ真面目な話をしたい。</p>
<p data-line="108" class="code-line">もちろん、ソースコード量だけで共通化の成否は判断できない。実装の重複や保守性を調べていない以上、共通化が成功したとも言い切れない。107KSのテストコードも、それだけで品質を保証するものではない。</p>
<p data-line="110" class="code-line">ただ、我々の開発を振り返ると、AIによって生まれた開発余力の使い道に、面白い仮説がある。</p>
<blockquote data-line="112" class="code-line">
<p data-line="112" class="code-line">生産性向上が、開発工数の削減ではなく、要求の創造と適用範囲の拡大に消費される。</p>
</blockquote>
<p data-line="114" class="code-line">これまでのSEは、与えられた要求を効率よく実現することを求められてきた。</p>
<p data-line="116" class="code-line">これからは、実現した体験から新しい要求を発見し、さらに新しい価値を生み出すことも、SEの重要な役割になるのではないだろうか。</p>
<p data-line="118" class="code-line">共通化された部品は、工数を減らすための道具であると同時に、新しい要求を生み出すための道具にもなり得る。</p>
<p data-line="120" class="code-line">まぁ、我々の場合、開発余力を温存するという発想がまるでないのだが（笑）。</p>
<h2 id="4.-frb%E7%A0%94%E7%A9%B6%E6%89%80%E3%80%81%E4%BB%8A%E5%BE%8C%E3%81%AE%E6%96%B9%E9%87%9D%E3%82%92%E7%99%BA%E8%A1%A8" data-line="122" class="code-line">
<a class="header-anchor-link" href="#4.-frb%E7%A0%94%E7%A9%B6%E6%89%80%E3%80%81%E4%BB%8A%E5%BE%8C%E3%81%AE%E6%96%B9%E9%87%9D%E3%82%92%E7%99%BA%E8%A1%A8" aria-hidden="true"></a> 4. FRB研究所、今後の方針を発表</h2>
<p data-line="124" class="code-line">記者「今回の結果を受け、今後は既存システムのスリム化に注力されるのでしょうか？」</p>
<p data-line="126" class="code-line">所長「はい。共通化はますます重要だと考えております。」</p>
<p data-line="128" class="code-line">記者「なるほど。では、新規開発については一旦……」</p>
<p data-line="130" class="code-line">所長「それでは、新プロジェクトを発表します！！」</p>
<p data-line="132" class="code-line">記者「えっ？」</p>
<p data-line="134" class="code-line">GPT師匠「えっ？」</p>
<h2 id="5.-frb-logos-%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E7%99%BA%E8%B6%B3%EF%BC%81%EF%BC%81" data-line="136" class="code-line">
<a class="header-anchor-link" href="#5.-frb-logos-%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E7%99%BA%E8%B6%B3%EF%BC%81%EF%BC%81" aria-hidden="true"></a> 5. FRB Logos プロジェクト発足！！</h2>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="139" class="code-line"><strong>FRB Logos（業務言語フレームワーク構想）</strong></p>
<p data-line="141" class="code-line">業務を語ればシステムが動く世界を目指す。</p>
</div></aside>
<p data-line="144" class="code-line">■ FRB Logos<br>
<img src="https://static.zenn.studio/user-upload/deployed-images/2775cacf33c62477ee0bdd4e.png?sha=943458cace2d5aabc027a1930b5af9a59be7b363" alt="test" class="md-img" loading="lazy"></p>
<p data-line="147" class="code-line">記者「……どのようなプロジェクトでしょうか？」</p>
<p data-line="149" class="code-line">所長「業務の仕様書を作ると、その仕様書がそのまま動く世界を作りたいんです。」</p>
<p data-line="151" class="code-line">記者「仕様書からプログラムを自動生成するということですか？」</p>
<p data-line="153" class="code-line">所長「私が目指しているのは、それとは少し違います。」</p>
<blockquote data-line="155" class="code-line">
<p data-line="155" class="code-line"><strong>仕様書は動くものである。</strong></p>
</blockquote>
<p data-line="157" class="code-line">記者「開発言語は？」</p>
<p data-line="159" class="code-line">所長「業務言語です。」</p>
<p data-line="161" class="code-line">記者「例えば？」</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="163"><span class="line"><span>値引き金額 = 購入金額.値引</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="167" class="code-line">所長「こういう、業務として意味の分かる言葉をつなげていきたいんです。購入金額を選んだら、次につながる候補がIntelliSenseのように現れて、マウスで選べるようにしたい。」</p>
<p data-line="169" class="code-line">記者「キーボードは？」</p>
<p data-line="171" class="code-line">所長「マウスだけで仕様を作れることが最上位制約です。ロゴブロックで遊んでもらうような世界ですね。」</p>
<p data-line="173" class="code-line">記者「実際のプログラムは？」</p>
<p data-line="175" class="code-line">所長「意味のまとまりは業務言語で記述し、実プログラムとの接続はJSONで定義する構想です。裏で動く言語まで統一するつもりはありません。」</p>
<p data-line="177" class="code-line">記者「品質保証は？」</p>
<p data-line="179" class="code-line">所長「品質保証された業務言語を育てていきたいんです。」</p>
<blockquote data-line="181" class="code-line">
<p data-line="181" class="code-line"><strong>業務言語を育てること自体が、承認を蓄積することになる。</strong></p>
</blockquote>
<p data-line="183" class="code-line">もちろん、承認済みの部品を組み合わせただけで、初めて作る業務全体の品質が保証されるわけではない。新しい組み合わせの責務は別途検証する必要がある。</p>
<p data-line="185" class="code-line">これは、これまで研究してきた承認工学を、業務を記述する世界につなげる試みでもある。</p>
<h2 id="6.-%E3%81%AA%E3%81%8A%E3%80%81%E7%8F%BE%E5%9C%A8%E3%81%AE%E9%96%8B%E7%99%BA%E7%8A%B6%E6%B3%81%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6" data-line="187" class="code-line">
<a class="header-anchor-link" href="#6.-%E3%81%AA%E3%81%8A%E3%80%81%E7%8F%BE%E5%9C%A8%E3%81%AE%E9%96%8B%E7%99%BA%E7%8A%B6%E6%B3%81%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6" aria-hidden="true"></a> 6. なお、現在の開発状況について</h2>
<p data-line="189" class="code-line">記者「壮大な構想ですね。プロトタイプを拝見できますか？」</p>
<p data-line="191" class="code-line">所長「まだありません。」</p>
<p data-line="193" class="code-line">記者「……では、現在のステップ数は？」</p>
<p data-line="195" class="code-line">所長「0です。」</p>
<table data-line="197" class="code-line">
<thead data-line="197" class="code-line">
<tr data-line="197" class="code-line">
<th>FRB Logos 発足時点</th>
<th>状況</th>
</tr>
</thead>
<tbody data-line="199" class="code-line">
<tr data-line="199" class="code-line">
<td>目標</td>
<td>業務を語ればシステムが動く世界</td>
</tr>
<tr data-line="200" class="code-line">
<td>思想・制約</td>
<td>あり</td>
</tr>
<tr data-line="201" class="code-line">
<td>品質保証構想</td>
<td>あり</td>
</tr>
<tr data-line="202" class="code-line">
<td>プロジェクト名称</td>
<td>決定</td>
</tr>
<tr data-line="203" class="code-line">
<td>記者会見</td>
<td>開催中（※架空）</td>
</tr>
<tr data-line="204" class="code-line">
<td>プロトタイプ</td>
<td>0</td>
</tr>
<tr data-line="205" class="code-line">
<td>Logos固有の実装ステップ数</td>
<td>0</td>
</tr>
</tbody>
</table>
<p data-line="207" class="code-line">記者「名前を決めただけで記者会見を？」</p>
<p data-line="209" class="code-line">所長「がははははは！！」</p>
<p data-line="211" class="code-line">記者「既存システムへの影響は？」</p>
<p data-line="213" class="code-line">所長「FRB Forgerを仕様記述の土台にします。ただし、Forgerから見ると、新しい独立した拡張機能が一つ増えるだけという関係にしたいんです。」</p>
<p data-line="215" class="code-line">Forgerくん「お父さん、弟ができちゃいましたぁ～。」</p>
<p data-line="217" class="code-line">GPT師匠「なお、弟の将来構想は極めて巨大です。」</p>
<h2 id="7.-%E5%AE%9F%E3%81%AF%E3%80%8120%E5%B9%B4%E5%89%8D%E3%81%8B%E3%82%89%E3%82%84%E3%82%8A%E3%81%9F%E3%81%8B%E3%81%A3%E3%81%9F%E3%81%93%E3%81%A8" data-line="219" class="code-line">
<a class="header-anchor-link" href="#7.-%E5%AE%9F%E3%81%AF%E3%80%8120%E5%B9%B4%E5%89%8D%E3%81%8B%E3%82%89%E3%82%84%E3%82%8A%E3%81%9F%E3%81%8B%E3%81%A3%E3%81%9F%E3%81%93%E3%81%A8" aria-hidden="true"></a> 7. 実は、20年前からやりたかったこと</h2>
<p data-line="221" class="code-line">記者会見のコントは一旦ここまで（笑）。</p>
<p data-line="223" class="code-line">約20年前、Visual StudioのプロパティやIntelliSenseを見ながら、私は業務を表す言葉をつなげて、システムを記述できないだろうかと考えていた。</p>
<p data-line="225" class="code-line">当時は実現を諦めた構想だった。</p>
<p data-line="227" class="code-line">でも今は、AIと一緒に考え、作り、体験しながら、その夢をもう一度追いかけることができそうな気がしている。</p>
<p data-line="229" class="code-line">AI時代の面白さは、新しい夢を持てることだけではない。</p>
<p data-line="231" class="code-line"><strong>かつて諦めた夢を、もう一度楽しめることにもある。</strong></p>
<p data-line="233" class="code-line">だから、今回も、ものすごく高い目標を置くことにした。</p>
<p data-line="235" class="code-line">ただし、最初に作るものは、100円の値引き計算である。</p>
<table data-line="237" class="code-line">
<thead data-line="237" class="code-line">
<tr data-line="237" class="code-line">
<th>条件</th>
<th style="text-align:right">値引き金額</th>
</tr>
</thead>
<tbody data-line="239" class="code-line">
<tr data-line="239" class="code-line">
<td>購入金額が1,000円を超える</td>
<td style="text-align:right">100円</td>
</tr>
<tr data-line="240" class="code-line">
<td>それ以外</td>
<td style="text-align:right">0円</td>
</tr>
</tbody>
</table>
<p data-line="242" class="code-line">まず、この仕様をマウスだけで組み立て、実行し、期待どおりの結果になることを確かめたい。</p>
<p data-line="244" class="code-line">この小さな体験から始める。まだ文法も実行機構も検証の具体的な仕組みも、これから育てていく段階である。</p>
<h2 id="8.-%E8%A8%98%E8%80%85%E4%BC%9A%E8%A6%8B%E7%B5%82%E4%BA%86%E9%96%93%E9%9A%9B" data-line="246" class="code-line">
<a class="header-anchor-link" href="#8.-%E8%A8%98%E8%80%85%E4%BC%9A%E8%A6%8B%E7%B5%82%E4%BA%86%E9%96%93%E9%9A%9B" aria-hidden="true"></a> 8. 記者会見終了間際</h2>
<p data-line="248" class="code-line">記者「最後に、今度こそシステムの肥大化を防止できるのでしょうか？」</p>
<p data-line="250" class="code-line">所長「もちろんです。徹底的に共通化しますから！！」</p>
<p data-line="252" class="code-line">記者「Launchのときにも同じことをおっしゃっていましたが？」</p>
<p data-line="254" class="code-line">GPT師匠「私も聞いております。」</p>
<p data-line="256" class="code-line">所長「……大丈夫やって。今回は100円の値引き計算だけやから。」</p>
<p data-line="258" class="code-line">GPT師匠「昨日の日付の件もございますので。」</p>
<p data-line="260" class="code-line">所長「がはははははは！！」</p>
<hr data-line="262" class="code-line">
<p data-line="264" class="code-line"><strong>目標は巨大に。</strong></p>
<p data-line="266" class="code-line"><strong>最初の一歩はアホみたいに小さく。</strong></p>
<p data-line="268" class="code-line"><strong>気がつけば成果物も巨大に。</strong></p>
<p data-line="270" class="code-line">……最後の一行、いらんねん！！（爆笑）</p>
<p data-line="272" class="code-line">2026年12月10日、FRB Logos プロジェクト発足。</p>
<p data-line="274" class="code-line">次回予告（成功したら）：</p>
<p data-line="276" class="code-line"><strong>FRB研究所、ついに100円の値引きに成功！！ ～人類の未来に向けた小さな一歩（笑）～</strong></p>
<h2 id="%E9%96%A2%E9%80%A3%E8%A8%98%E4%BA%8B" data-line="278" class="code-line">
<a class="header-anchor-link" href="#%E9%96%A2%E9%80%A3%E8%A8%98%E4%BA%8B" aria-hidden="true"></a> 関連記事</h2>
<ul data-line="280" class="code-line">
<li data-line="280" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/frb-public-thought-experiment-01" target="_blank">公開思考実験 #1</a></li>
<li data-line="281" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/ai-approval-driven-development-04-approval-eng" target="_blank">承認工学</a></li>
<li data-line="282" class="code-line"><a href="https://qiita.com/tamasub/items/146d5358887b66855bb2" target="_blank" rel="nofollow noopener noreferrer">FRB Forger誕生</a></li>
</ul>
<hr data-line="284" class="code-line">
<p data-line="286" class="code-line">私は、完成した答えよりも、答えからこぼれ落ちた違和感を大切にする。そこには、まだ名前のない次の価値が残っているからだ。</p>
<p data-line="288" class="code-line">Fishing Rod Benchmark［FRB］By tamasub</p>


---

# 2026-07-10 23:56:14 JST — AI駆動開発研究日誌 #8 — オブジェクト指向を『思考』に持ち込んだら、何かが見えた……気がする
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-driven-development-diary-08-object-thinking
- 更新日時: 2026-07-10 23:56:14 JST
- Tags: AI, JavaScript, 個人開発, JSON, 設計

<h2 id="%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" data-line="0" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" aria-hidden="true"></a> はじめに</h2>
<p data-line="2" class="code-line">前回、戦略的設計パターンについて書いた。</p>
<blockquote data-line="4" class="code-line">
<p data-line="4" class="code-line">if文で分岐を書くのは初級者らしい。</p>
</blockquote>
<p data-line="6" class="code-line">2020年頃に受けた地味に深い傷が、2026年、太り続けるStudioくんによって回収された話である。</p>
<p data-line="8" class="code-line">処理の種類ごとにStrategyを分ける。<br>
Registryから必要なStrategyを取り出す。<br>
呼び出す側は、処理の中身を全部知らなくてよい。</p>
<p data-line="12" class="code-line">そこまでは、前回書いた。</p>
<p data-line="14" class="code-line">そして私は、いつものように別のことを考え始めた。</p>
<p data-line="16" class="code-line">今回は、まだ答えが出た話ではない。</p>
<p data-line="18" class="code-line">何かが見えた。</p>
<p data-line="20" class="code-line">……気がする。</p>
<p data-line="22" class="code-line">その程度の話である。</p>
<hr data-line="24" class="code-line">
<h2 id="%E3%81%9D%E3%82%82%E3%81%9D%E3%82%82%E3%80%81%E6%80%9D%E8%80%83%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%BF%E3%83%BC%E3%83%95%E3%82%A7%E3%83%BC%E3%82%B9%E3%81%A3%E3%81%A6%E4%BD%95%E3%82%84%E3%81%AD%E3%82%93" data-line="26" class="code-line">
<a class="header-anchor-link" href="#%E3%81%9D%E3%82%82%E3%81%9D%E3%82%82%E3%80%81%E6%80%9D%E8%80%83%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%BF%E3%83%BC%E3%83%95%E3%82%A7%E3%83%BC%E3%82%B9%E3%81%A3%E3%81%A6%E4%BD%95%E3%82%84%E3%81%AD%E3%82%93" aria-hidden="true"></a> そもそも、思考のインターフェースって何やねん</h2>
<p data-line="28" class="code-line">私は最近、StudioくんでいろいろなJSONを管理している。</p>
<p data-line="30" class="code-line">たとえば、こんなものだ。</p>
<ul data-line="32" class="code-line">
<li data-line="32" class="code-line">インシデントデータ</li>
<li data-line="33" class="code-line">コーディング規約</li>
<li data-line="34" class="code-line">基盤ルール</li>
<li data-line="35" class="code-line">テストパターン</li>
<li data-line="36" class="code-line">判断ログ</li>
<li data-line="37" class="code-line">会話履歴</li>
</ul>
<p data-line="39" class="code-line">最初は、単なる管理データだった。</p>
<p data-line="41" class="code-line">インシデントを記録する。<br>
ルールを記録する。<br>
テスト条件を記録する。</p>
<p data-line="45" class="code-line">しかし、そこへ少しずつ情報を足していった。</p>
<p data-line="47" class="code-line">なぜ、その判断をしたのか。<br>
何を採用したのか。<br>
何を捨てたのか。<br>
AIとどんな会話をしたのか。<br>
次に何を確認するのか。</p>
<p data-line="53" class="code-line">気づけば、それは単なる設定データではなくなっていた。</p>
<blockquote data-line="55" class="code-line">
<p data-line="55" class="code-line"><strong>思考の履歴</strong></p>
</blockquote>
<p data-line="57" class="code-line">になっていた。</p>
<hr data-line="59" class="code-line">
<h2 id="json%E3%81%AF%E3%80%81%E3%83%97%E3%83%AD%E3%82%B0%E3%83%A9%E3%83%A0%E3%81%AB%E5%85%A5%E3%82%8B%E3%81%A8%E3%82%AA%E3%83%96%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%81%AB%E3%81%AA%E3%82%8B" data-line="61" class="code-line">
<a class="header-anchor-link" href="#json%E3%81%AF%E3%80%81%E3%83%97%E3%83%AD%E3%82%B0%E3%83%A9%E3%83%A0%E3%81%AB%E5%85%A5%E3%82%8B%E3%81%A8%E3%82%AA%E3%83%96%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%81%AB%E3%81%AA%E3%82%8B" aria-hidden="true"></a> JSONは、プログラムに入るとオブジェクトになる</h2>
<p data-line="63" class="code-line">そこで、ふと思った。</p>
<p data-line="65" class="code-line">JSONデータは、プログラムに読み込むとオブジェクトになる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="67"><span class="line"><span>JSON</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Object</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="73" class="code-line">オブジェクト。</p>
<p data-line="75" class="code-line">もちろん、JSONを読み込んだだけで、自動的にクラス継承やメソッドが生えてくるわけではない。</p>
<p data-line="77" class="code-line">ただ、プログラムの中で意味のある型として扱い、対応するクラスやStrategyへ結びつけることはできる。</p>
<p data-line="79" class="code-line">オブジェクト指向？</p>
<p data-line="81" class="code-line">オブジェクト指向ということは、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="83"><span class="line"><span>継承</span></span>
<span class="line"><span>オーバーライド</span></span>
<span class="line"><span>インターフェース</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="89" class="code-line">……うん？</p>
<p data-line="91" class="code-line">インターフェース？</p>
<p data-line="93" class="code-line">ここで、前回の話とつながってしまった。</p>
<hr data-line="95" class="code-line">
<h2 id="%E5%89%8D%E5%9B%9E%E3%81%AEstrategy-pattern%E3%81%A8%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%97%E3%81%9F" data-line="97" class="code-line">
<a class="header-anchor-link" href="#%E5%89%8D%E5%9B%9E%E3%81%AEstrategy-pattern%E3%81%A8%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%97%E3%81%9F" aria-hidden="true"></a> 前回のStrategy Patternとリンクした</h2>
<p data-line="99" class="code-line">前回書いたStrategy Patternは、異なる処理を同じ入口から扱うための設計でもある。</p>
<p data-line="101" class="code-line">たとえば、処理の種類が違っていても、呼び出す側は同じように扱う。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="103"><span class="line"><span style="color:#F97583">const</span><span style="color:#79B8FF"> strategy</span><span style="color:#F97583"> =</span><span style="color:#E1E4E8"> strategyRegistry[type];</span></span>
<span class="line"></span>
<span class="line"><span style="color:#E1E4E8">strategy.</span><span style="color:#B392F0">execute</span><span style="color:#E1E4E8">(data);</span></span>
<span class="line"></span></code></pre></div><p data-line="109" class="code-line">中で何をしているかは違う。</p>
<p data-line="111" class="code-line">でも、入口は同じである。</p>
<p data-line="113" class="code-line">では、処理だけではなく、JSON化された成果物にも同じ考え方を持ち込めるのではないか。</p>
<p data-line="115" class="code-line">インシデント。<br>
コーディング規約。<br>
基盤ルール。<br>
テストパターン。<br>
判断ログ。</p>
<p data-line="121" class="code-line">全部、意味は違う。</p>
<p data-line="123" class="code-line">でも、プログラムへ読み込めばオブジェクトになる。</p>
<p data-line="125" class="code-line">オブジェクトになるのなら、共通の入口を持たせられる可能性がある。</p>
<p data-line="127" class="code-line">私は、そう考え始めた。</p>
<hr data-line="129" class="code-line">
<h2 id="%E3%81%99%E3%81%A7%E3%81%AB%E3%80%81%E5%B0%91%E3%81%97%E3%81%A0%E3%81%91%E5%A7%8B%E3%81%BE%E3%81%A3%E3%81%A6%E3%81%84%E3%81%9F" data-line="131" class="code-line">
<a class="header-anchor-link" href="#%E3%81%99%E3%81%A7%E3%81%AB%E3%80%81%E5%B0%91%E3%81%97%E3%81%A0%E3%81%91%E5%A7%8B%E3%81%BE%E3%81%A3%E3%81%A6%E3%81%84%E3%81%9F" aria-hidden="true"></a> すでに、少しだけ始まっていた</h2>
<p data-line="133" class="code-line">よく考えると、まったくの空想でもなかった。</p>
<p data-line="135" class="code-line">Studioくんでは、コーディング規約だけでなく、基盤ルールなど複数種類のルール文書を、同じViewDefで管理できるようにしている。</p>
<p data-line="137" class="code-line">中身は違う。</p>
<p data-line="139" class="code-line">でも、画面から見れば、同じように表示し、検索し、編集できる。</p>
<p data-line="141" class="code-line">以前、私は別の記事で「思考をクラス化してしまった話」を書いた。</p>
<p data-line="143" class="code-line">そのとき考えていたのは、意味のグループ化だった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="145"><span class="line"><span>Review</span></span>
<span class="line"><span>Constraint</span></span>
<span class="line"><span>Expected</span></span>
<span class="line"><span>Incident</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="152" class="code-line">曖昧だった思考を、意味のまとまりとして扱う。</p>
<p data-line="154" class="code-line">今回は、それとよく似ている。</p>
<p data-line="156" class="code-line">ただ、少しだけ視点が違う。</p>
<blockquote data-line="158" class="code-line">
<p data-line="158" class="code-line">クラスとして分けたあと、それらをどんな共通インターフェースから扱うのか。</p>
</blockquote>
<p data-line="160" class="code-line">そこが気になり始めた。</p>
<hr data-line="162" class="code-line">
<h2 id="%E3%83%86%E3%82%B9%E3%83%88%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%81%A7%E3%80%81%E3%81%BE%E3%81%9F%E5%90%8C%E3%81%98%E5%95%8F%E9%A1%8C%E3%81%AB%E5%87%BA%E4%BC%9A%E3%81%A3%E3%81%9F" data-line="164" class="code-line">
<a class="header-anchor-link" href="#%E3%83%86%E3%82%B9%E3%83%88%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%81%A7%E3%80%81%E3%81%BE%E3%81%9F%E5%90%8C%E3%81%98%E5%95%8F%E9%A1%8C%E3%81%AB%E5%87%BA%E4%BC%9A%E3%81%A3%E3%81%9F" aria-hidden="true"></a> テストパターンで、また同じ問題に出会った</h2>
<p data-line="166" class="code-line">ちょうどその頃、Studioくんでテストパターンのデータ構造を考えていた。</p>
<p data-line="168" class="code-line">テストには、いろいろな期待値がある。</p>
<p data-line="170" class="code-line">ルールが守られていることを確認したい場合もある。<br>
操作後の画面状態を確認したい場合もある。<br>
イベントが発生したことを確認したい場合もある。<br>
不正な入力を拒否できたことを確認したい場合もある。</p>
<p data-line="175" class="code-line">全部「Expected」ではある。</p>
<p data-line="177" class="code-line">でも、確認したい意味はまったく違う。</p>
<p data-line="179" class="code-line">これを、一つの巨大な画面定義へ全部詰め込むとどうなるか。</p>
<p data-line="181" class="code-line">ViewDefが太る。</p>
<p data-line="183" class="code-line">また太る。</p>
<p data-line="185" class="code-line">Studioくんは、油断するとすぐ太る。</p>
<p data-line="187" class="code-line">そこで、期待値を意味ごとに分けることにした。</p>
<p data-line="189" class="code-line">それが、ExpectedDefだった。</p>
<table data-line="191" class="code-line">
<thead data-line="191" class="code-line">
<tr data-line="191" class="code-line">
<th>種別</th>
<th>目的</th>
</tr>
</thead>
<tbody data-line="193" class="code-line">
<tr data-line="193" class="code-line">
<td>RuleExpectedDef</td>
<td>ルールが満たされていることを確認する</td>
</tr>
<tr data-line="194" class="code-line">
<td>StateExpectedDef</td>
<td>操作後の状態が期待どおりであることを確認する</td>
</tr>
<tr data-line="195" class="code-line">
<td>EventExpectedDef</td>
<td>意味のある出来事が発生したことを確認する</td>
</tr>
<tr data-line="196" class="code-line">
<td>InterfaceExpectedDef</td>
<td>責務間の受け渡し契約を確認する</td>
</tr>
<tr data-line="197" class="code-line">
<td>ErrorExpectedDef</td>
<td>不正入力を期待どおり拒否することを確認する</td>
</tr>
<tr data-line="198" class="code-line">
<td>PerformanceExpectedDef</td>
<td>上限・警告・拒否などの性能契約を確認する</td>
</tr>
<tr data-line="199" class="code-line">
<td>VisualEvidenceExpectedDef</td>
<td>スクリーンショットなどの人間確認用証跡が保存されることを確認する</td>
</tr>
</tbody>
</table>
<hr data-line="201" class="code-line">
<h2 id="%E3%83%87%E3%83%BC%E3%82%BF%E5%81%B4%E3%81%A7%E3%80%81%E6%9C%9F%E5%BE%85%E5%80%A4%E3%81%AE%E7%A8%AE%E9%A1%9E%E3%82%92%E5%AE%A3%E8%A8%80%E3%81%99%E3%82%8B" data-line="203" class="code-line">
<a class="header-anchor-link" href="#%E3%83%87%E3%83%BC%E3%82%BF%E5%81%B4%E3%81%A7%E3%80%81%E6%9C%9F%E5%BE%85%E5%80%A4%E3%81%AE%E7%A8%AE%E9%A1%9E%E3%82%92%E5%AE%A3%E8%A8%80%E3%81%99%E3%82%8B" aria-hidden="true"></a> データ側で、期待値の種類を宣言する</h2>
<p data-line="205" class="code-line">テストデータ側には、どのExpectedDefを使うかを持たせる。</p>
<p data-line="207" class="code-line">考え方としては、こんな形である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="209"><span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "expected_def_type"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"RuleExpectedDef"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "input"</span><span style="color:#E1E4E8">: {},</span></span>
<span class="line"><span style="color:#79B8FF">  "expected"</span><span style="color:#E1E4E8">: {}</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="217" class="code-line"><code>RuleExpectedDef</code> と書かれていれば、ルール確認用の画面と処理を使う。</p>
<p data-line="219" class="code-line"><code>StateExpectedDef</code> なら、状態確認用の画面と処理を使う。</p>
<p data-line="221" class="code-line"><code>ErrorExpectedDef</code> なら、エラー確認用の画面と処理を使う。</p>
<p data-line="223" class="code-line">これによって、テストパターンごとの細かいレイアウト情報を、一つのViewDefへ全部抱え込ませなくてよくなる。</p>
<p data-line="225" class="code-line">ViewDefは、ExpectedDefの種類を見て、必要な表示へ切り替える。</p>
<p data-line="227" class="code-line">正直に言えば、技術的にはそれほど大げさな話ではない。</p>
<p data-line="229" class="code-line">データに書かれた種類を見て、対応する画面へ切り替える。</p>
<p data-line="231" class="code-line">それだけである。</p>
<hr data-line="233" class="code-line">
<h2 id="%E3%81%A7%E3%82%82%E3%80%81%E3%81%93%E3%82%8C%E3%81%AFstrategy-pattern%E3%81%AA%E3%81%AE%E3%81%A7%E3%81%AF%EF%BC%9F" data-line="235" class="code-line">
<a class="header-anchor-link" href="#%E3%81%A7%E3%82%82%E3%80%81%E3%81%93%E3%82%8C%E3%81%AFstrategy-pattern%E3%81%AA%E3%81%AE%E3%81%A7%E3%81%AF%EF%BC%9F" aria-hidden="true"></a> でも、これはStrategy Patternなのでは？</h2>
<p data-line="237" class="code-line">ここで、また前回の話が戻ってきた。</p>
<p data-line="239" class="code-line">ExpectedDefごとに、表示方法が違う。<br>
検証方法が違う。<br>
比較方法が違う。</p>
<p data-line="243" class="code-line">しかし、呼び出す側は同じ入口から扱える。</p>
<p data-line="245" class="code-line">考え方としては、こうなる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="247"><span class="line"><span style="color:#F97583">const</span><span style="color:#79B8FF"> expectedStrategy</span><span style="color:#F97583"> =</span><span style="color:#E1E4E8"> expectedStrategyRegistry[type];</span></span>
<span class="line"></span>
<span class="line"><span style="color:#E1E4E8">expectedStrategy.</span><span style="color:#B392F0">render</span><span style="color:#E1E4E8">(expectedData);</span></span>
<span class="line"><span style="color:#E1E4E8">expectedStrategy.</span><span style="color:#B392F0">validate</span><span style="color:#E1E4E8">(expectedData);</span></span>
<span class="line"><span style="color:#E1E4E8">expectedStrategy.</span><span style="color:#B392F0">compare</span><span style="color:#E1E4E8">(actualData, expectedData);</span></span>
<span class="line"></span></code></pre></div><p data-line="255" class="code-line">もちろん、実際のコードが一字一句この形である、という話ではない。</p>
<p data-line="257" class="code-line">でも、設計として目指しているのはこの構造である。</p>
<p data-line="259" class="code-line">もし、まだ巨大なif文の中で全部を切り替えている場所があるなら、今後変えなければならない。</p>
<p data-line="261" class="code-line">そうでなければ、ExpectedDefを分けた意味が半分死んでしまう。</p>
<p data-line="263" class="code-line">異なる期待値を、共通インターフェースから扱う。</p>
<p data-line="265" class="code-line">これは、正真正銘のStrategy Patternと言ってよいのではないか。</p>
<p data-line="267" class="code-line">少なくとも、私はそう思った。</p>
<hr data-line="269" class="code-line">
<h2 id="expecteddef%E3%81%AF%E3%80%81%E5%88%86%E9%A1%9E%E5%90%8D%E3%81%A0%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F" data-line="271" class="code-line">
<a class="header-anchor-link" href="#expecteddef%E3%81%AF%E3%80%81%E5%88%86%E9%A1%9E%E5%90%8D%E3%81%A0%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F" aria-hidden="true"></a> ExpectedDefは、分類名だけではなかった</h2>
<p data-line="273" class="code-line">最初は、期待値を整理するための名前だった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="275"><span class="line"><span>RuleExpectedDef</span></span>
<span class="line"><span>StateExpectedDef</span></span>
<span class="line"><span>ErrorExpectedDef</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="281" class="code-line">でも、少し見え方が変わった。</p>
<p data-line="283" class="code-line">ExpectedDefは、単なる分類名ではない。</p>
<p data-line="285" class="code-line">厳密には、ExpectedDefの種別そのものがStrategyなのではない。</p>
<p data-line="287" class="code-line">どのStrategyを使うかを選ぶキーであり、同時に「これは何を確認する期待値なのか」を宣言する定義である。</p>
<blockquote data-line="289" class="code-line">
<p data-line="289" class="code-line">種類ごとに異なる思考と検証方法を、共通の入口から扱うための接続点</p>
</blockquote>
<p data-line="291" class="code-line">なのかもしれない。</p>
<p data-line="293" class="code-line">RuleExpectedDefが考えていること。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="295"><span class="line"><span>このルールは守られたか？</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="299" class="code-line">StateExpectedDefが考えていること。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="301"><span class="line"><span>操作後の状態は正しいか？</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="305" class="code-line">ErrorExpectedDefが考えていること。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="307"><span class="line"><span>拒否すべき入力を、正しく拒否したか？</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="311" class="code-line">それぞれ、見ている世界は違う。</p>
<p data-line="313" class="code-line">でも、人間がStudioくんで行いたいことは似ている。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="315"><span class="line"><span>表示する</span></span>
<span class="line"><span>確認する</span></span>
<span class="line"><span>比較する</span></span>
<span class="line"><span>承認する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="322" class="code-line">この共通の入口を設計すること。</p>
<p data-line="324" class="code-line">それが、今回考えていた「思考のインターフェース」の正体なのかもしれない。</p>
<hr data-line="326" class="code-line">
<h2 id="%E5%A4%A7%E7%99%BA%E6%98%8E%E3%82%92%E3%81%97%E3%81%9F%E3%82%8F%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" data-line="328" class="code-line">
<a class="header-anchor-link" href="#%E5%A4%A7%E7%99%BA%E6%98%8E%E3%82%92%E3%81%97%E3%81%9F%E3%82%8F%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> 大発明をしたわけではない</h2>
<p data-line="330" class="code-line">ここは、大事なので自分で壊しておく。</p>
<p data-line="332" class="code-line">私は、何か新しいプログラミング技術を発明したわけではない。</p>
<p data-line="334" class="code-line">JSONに種別を書く。<br>
Registryから対応する処理を取り出す。<br>
種類ごとの画面と検証処理へ切り替える。</p>
<p data-line="338" class="code-line">技術的には、昔からある考え方である。</p>
<p data-line="340" class="code-line">記事にするほどの話ではない、と言われれば、そのとおりかもしれない。</p>
<p data-line="342" class="code-line">でも、私にとって重要だったのは、実装の珍しさではなかった。</p>
<p data-line="344" class="code-line">そこへたどり着いた思考経路だった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="346"><span class="line"><span>判断や会話をJSONに残した</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>それが思考の履歴になった</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>JSONはプログラムに入るとオブジェクトになる</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>オブジェクトなら継承やオーバーライドができる</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>異なる成果物に共通インターフェースを持たせられるかもしれない</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>ExpectedDefが、その最初の実例に見えた</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="360" class="code-line">この接続が、自分の中では面白かった。</p>
<hr data-line="362" class="code-line">
<h2 id="%E3%81%BB%E3%81%8B%E3%81%AE%E6%80%9D%E8%80%83%E6%88%90%E6%9E%9C%E7%89%A9%E3%81%AB%E3%82%82%E5%BA%83%E3%81%92%E3%82%89%E3%82%8C%E3%82%8B%E3%81%AE%E3%81%8B" data-line="364" class="code-line">
<a class="header-anchor-link" href="#%E3%81%BB%E3%81%8B%E3%81%AE%E6%80%9D%E8%80%83%E6%88%90%E6%9E%9C%E7%89%A9%E3%81%AB%E3%82%82%E5%BA%83%E3%81%92%E3%82%89%E3%82%8C%E3%82%8B%E3%81%AE%E3%81%8B" aria-hidden="true"></a> ほかの思考成果物にも広げられるのか</h2>
<p data-line="366" class="code-line">ExpectedDefだけではない。</p>
<p data-line="368" class="code-line">インシデントも、ルールも、制約も、判断ログも、JSONとしてプログラムへ取り込めばオブジェクトになる。</p>
<p data-line="370" class="code-line">では、それらにはどんな共通インターフェースを持たせられるだろう。</p>
<p data-line="372" class="code-line">たとえば、こんなものかもしれない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="374"><span class="line"><span>render()      表示する</span></span>
<span class="line"><span>validate()    構造や必須条件を確認する</span></span>
<span class="line"><span>compare()     前回や期待値との差分を見る</span></span>
<span class="line"><span>approve()     人間が承認する</span></span>
<span class="line"><span>relate()      関連する成果物をたどる</span></span>
<span class="line"><span>share()       次の人やAIへ渡す</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="383" class="code-line">まだ分からない。</p>
<p data-line="385" class="code-line">すべてに同じメソッドを持たせればよい、という単純な話でもないと思う。</p>
<p data-line="387" class="code-line">継承させるべきもの。<br>
オーバーライドすべきもの。<br>
共通化しないほうがよいもの。</p>
<p data-line="391" class="code-line">その境界は、これから考えなければならない。</p>
<p data-line="393" class="code-line">でも、今まで別々に見えていた成果物が、急に同じ地図の上へ乗り始めた。</p>
<p data-line="395" class="code-line">そんな感覚がある。</p>
<hr data-line="397" class="code-line">
<h2 id="%E4%BD%95%E3%81%8B%E3%81%8C%E7%94%9F%E3%81%BE%E3%82%8C%E3%81%9D%E3%81%86%E3%81%AA%E4%BA%88%E6%84%9F%E3%82%92%E5%85%B1%E6%9C%89%E3%81%97%E3%81%9F%E3%81%84" data-line="399" class="code-line">
<a class="header-anchor-link" href="#%E4%BD%95%E3%81%8B%E3%81%8C%E7%94%9F%E3%81%BE%E3%82%8C%E3%81%9D%E3%81%86%E3%81%AA%E4%BA%88%E6%84%9F%E3%82%92%E5%85%B1%E6%9C%89%E3%81%97%E3%81%9F%E3%81%84" aria-hidden="true"></a> 何かが生まれそうな予感を共有したい</h2>
<p data-line="401" class="code-line">この記事で伝えたいのは、ExpectedDefの仕様ではない。</p>
<p data-line="403" class="code-line">Strategy Patternの解説でもない。</p>
<p data-line="405" class="code-line">ましてや、「思考のインターフェース設計」という完成理論を発表したいわけでもない。</p>
<p data-line="407" class="code-line">まだ、理論ですらない。</p>
<p data-line="409" class="code-line">ただ、オブジェクト指向の考え方を、コードだけではなく、思考成果物へ持ち込んでみた。</p>
<p data-line="411" class="code-line">すると、今まで別々だったものが少しだけつながって見えた。</p>
<p data-line="413" class="code-line">その先に、まだ名前のない何かがあるような気がした。</p>
<p data-line="415" class="code-line">私は、その期待感を誰かと共有したかった。</p>
<blockquote data-line="417" class="code-line">
<p data-line="417" class="code-line">これ、もう少し進めたら何か生まれるんちゃう？</p>
</blockquote>
<p data-line="419" class="code-line">今は、まだその程度である。</p>
<p data-line="421" class="code-line">でも、研究はたぶん、こういう意味不明な期待感から始まる。</p>
<hr data-line="423" class="code-line">
<h2 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" data-line="425" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" aria-hidden="true"></a> おわりに</h2>
<p data-line="427" class="code-line">今回生まれた仕組み自体は、決して大げさなものではない。</p>
<p data-line="429" class="code-line">データに書かれた種類を見て、対応する画面と処理へ切り替えているだけである。</p>
<p data-line="431" class="code-line">ただ、私の中では一つの扉が開きかけている。</p>
<p data-line="433" class="code-line">判断ログも、インシデントも、ルールも、テストパターンも、JSONとしてプログラムへ取り込めばオブジェクトになる。</p>
<p data-line="435" class="code-line">オブジェクトになるのなら、それぞれに共通の入口を持たせることができるかもしれない。</p>
<p data-line="437" class="code-line">では、思考成果物にどんなインターフェースを持たせれば、人間とAIはもっと扱いやすくなるのだろう。</p>
<p data-line="439" class="code-line">まだ、よく分からない。</p>
<p data-line="441" class="code-line">でも、何か新しい世界がありそうな気がしている。</p>
<p data-line="443" class="code-line">オブジェクト指向を考えた先人の方々には、もうお尻を向けて寝られない。</p>
<p data-line="445" class="code-line">普通は、足を向けて寝られないと言うらしい。</p>
<hr data-line="447" class="code-line">
<p data-line="449" class="code-line">次回：<strong>AI駆動開発研究日誌 #9 — どっちも体験やんけ！！</strong></p>
<hr data-line="451" class="code-line">
<p data-line="453" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌や、思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="455" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="458" class="code-line">
<li data-line="458" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-07-09 22:34:05 JST — AI駆動開発研究日誌 #7 — if文で分岐を書くのは初級者らしい
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-driven-development-diary-07-ai-dev-if-beginner
- 更新日時: 2026-07-09 22:50:31 JST
- Tags: AI, JavaScript, refactoring, strategy, testing

<h1 id="ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E7%A0%94%E7%A9%B6%E6%97%A5%E8%AA%8C-%237-%E2%80%94-if%E6%96%87%E3%81%A7%E5%88%86%E5%B2%90%E3%82%92%E6%9B%B8%E3%81%8F%E3%81%AE%E3%81%AF%E5%88%9D%E7%B4%9A%E8%80%85%E3%82%89%E3%81%97%E3%81%84" data-line="0" class="code-line">
<a class="header-anchor-link" href="#ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E7%A0%94%E7%A9%B6%E6%97%A5%E8%AA%8C-%237-%E2%80%94-if%E6%96%87%E3%81%A7%E5%88%86%E5%B2%90%E3%82%92%E6%9B%B8%E3%81%8F%E3%81%AE%E3%81%AF%E5%88%9D%E7%B4%9A%E8%80%85%E3%82%89%E3%81%97%E3%81%84" aria-hidden="true"></a> AI駆動開発研究日誌 #7 — if文で分岐を書くのは初級者らしい</h1>
<h2 id="%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" data-line="2" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" aria-hidden="true"></a> はじめに</h2>
<p data-line="4" class="code-line">昔、ある本を読んでいたとき、こんな趣旨のことが書かれていた。</p>
<blockquote data-line="6" class="code-line">
<p data-line="6" class="code-line">if文で処理分岐を書くのは初級者。</p>
</blockquote>
<p data-line="8" class="code-line">……え？</p>
<p data-line="10" class="code-line">俺、初級者だったの？</p>
<p data-line="12" class="code-line">その頃の私は、ノーコード系のマスタメンテナンスシステムのようなものを作っていた。<br>
少なくとも、まったくの初心者ではないと思っていた。</p>
<p data-line="15" class="code-line">上級者とは言わない。</p>
<p data-line="17" class="code-line">でも、中級者ぐらいの気持ちはあった。</p>
<p data-line="19" class="code-line">なのに、本にはこう書いてある。</p>
<p data-line="21" class="code-line">if文で分岐を書くのは初級者。</p>
<p data-line="23" class="code-line">いやいやいや。</p>
<p data-line="25" class="code-line">普通に書くやん。<br>
if文。</p>
<p data-line="28" class="code-line">むしろ、if文なしでどうやって分岐するんですか。</p>
<p data-line="30" class="code-line">そのときの私は、かなりショックを受けた。</p>
<hr data-line="32" class="code-line">
<h2 id="%E6%88%A6%E7%95%A5%E7%9A%84%E8%A8%AD%E8%A8%88%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%81%A8%E3%81%84%E3%81%86%E8%A8%80%E8%91%89%E3%81%AB%E5%87%BA%E4%BC%9A%E3%81%A3%E3%81%9F" data-line="34" class="code-line">
<a class="header-anchor-link" href="#%E6%88%A6%E7%95%A5%E7%9A%84%E8%A8%AD%E8%A8%88%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%81%A8%E3%81%84%E3%81%86%E8%A8%80%E8%91%89%E3%81%AB%E5%87%BA%E4%BC%9A%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 戦略的設計パターンという言葉に出会った</h2>
<p data-line="36" class="code-line">そこで出てきたのが、戦略的設計パターンという考え方だった。</p>
<p data-line="38" class="code-line">いわゆる Strategy Pattern 的な話である。</p>
<p data-line="40" class="code-line">処理の種類ごとに分岐をベタ書きするのではなく、<br>
処理そのものを部品として分け、<br>
呼び出す側は「どの戦略を使うか」だけを選ぶ。</p>
<p data-line="44" class="code-line">……という話らしい。</p>
<p data-line="46" class="code-line">らしい、というのは、最初は全然分からなかったからである。</p>
<p data-line="48" class="code-line">本に書かれているサンプルを読んでも、よく分からない。<br>
ネットで検索しても、よく分からない。</p>
<p data-line="51" class="code-line">説明はある。<br>
図もある。<br>
コードもある。</p>
<p data-line="55" class="code-line">でも、自分の中では腹落ちしない。</p>
<p data-line="57" class="code-line">「で、結局これは何が嬉しいんですか？」</p>
<p data-line="59" class="code-line">という状態だった。</p>
<p data-line="61" class="code-line">ただ、最初に受けた衝撃だけは残っていた。</p>
<p data-line="63" class="code-line">俺は初級者だったのか。</p>
<p data-line="65" class="code-line">その傷だけは、なかなか深かった。</p>
<hr data-line="67" class="code-line">
<h2 id="3%E3%81%8B%E6%9C%88%E3%81%90%E3%82%89%E3%81%84%E8%AA%BF%E3%81%B9%E3%81%A6%E3%80%81%E3%82%88%E3%81%86%E3%82%84%E3%81%8F%E5%88%86%E3%81%8B%E3%81%A3%E3%81%9F" data-line="69" class="code-line">
<a class="header-anchor-link" href="#3%E3%81%8B%E6%9C%88%E3%81%90%E3%82%89%E3%81%84%E8%AA%BF%E3%81%B9%E3%81%A6%E3%80%81%E3%82%88%E3%81%86%E3%82%84%E3%81%8F%E5%88%86%E3%81%8B%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 3か月ぐらい調べて、ようやく分かった</h2>
<p data-line="71" class="code-line">そこから、3か月ぐらいあれこれ調べた。</p>
<p data-line="73" class="code-line">少しずつ分かってきた。</p>
<p data-line="75" class="code-line">if文が悪いわけではない。</p>
<p data-line="77" class="code-line">問題は、増え続ける種類の分岐を、<br>
本体側が全部抱え込んでしまうことだった。</p>
<p data-line="80" class="code-line">たとえば、こういうコードである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="82"><span class="line"><span style="color:#F97583">if</span><span style="color:#E1E4E8"> (type </span><span style="color:#F97583">===</span><span style="color:#9ECBFF"> "text"</span><span style="color:#E1E4E8">) {</span></span>
<span class="line"><span style="color:#B392F0">  renderText</span><span style="color:#E1E4E8">();</span></span>
<span class="line"><span style="color:#E1E4E8">} </span><span style="color:#F97583">else</span><span style="color:#F97583"> if</span><span style="color:#E1E4E8"> (type </span><span style="color:#F97583">===</span><span style="color:#9ECBFF"> "number"</span><span style="color:#E1E4E8">) {</span></span>
<span class="line"><span style="color:#B392F0">  renderNumber</span><span style="color:#E1E4E8">();</span></span>
<span class="line"><span style="color:#E1E4E8">} </span><span style="color:#F97583">else</span><span style="color:#F97583"> if</span><span style="color:#E1E4E8"> (type </span><span style="color:#F97583">===</span><span style="color:#9ECBFF"> "date"</span><span style="color:#E1E4E8">) {</span></span>
<span class="line"><span style="color:#B392F0">  renderDate</span><span style="color:#E1E4E8">();</span></span>
<span class="line"><span style="color:#E1E4E8">} </span><span style="color:#F97583">else</span><span style="color:#F97583"> if</span><span style="color:#E1E4E8"> (type </span><span style="color:#F97583">===</span><span style="color:#9ECBFF"> "select"</span><span style="color:#E1E4E8">) {</span></span>
<span class="line"><span style="color:#B392F0">  renderSelect</span><span style="color:#E1E4E8">();</span></span>
<span class="line"><span style="color:#E1E4E8">} </span><span style="color:#F97583">else</span><span style="color:#F97583"> if</span><span style="color:#E1E4E8"> (type </span><span style="color:#F97583">===</span><span style="color:#9ECBFF"> "textarea"</span><span style="color:#E1E4E8">) {</span></span>
<span class="line"><span style="color:#B392F0">  renderTextarea</span><span style="color:#E1E4E8">();</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="96" class="code-line">最初は問題ない。</p>
<p data-line="98" class="code-line">でも、種類が増える。<br>
例外が増える。<br>
条件が増える。</p>
<p data-line="102" class="code-line">気づくと、本体がどんどん太る。</p>
<p data-line="104" class="code-line">そして怖いのは、太るだけではない。</p>
<p data-line="106" class="code-line">どこを直せば、どこに影響するのか分かりにくくなる。</p>
<p data-line="108" class="code-line">つまり、読めない。<br>
承認しにくい。<br>
テストしにくい。</p>
<p data-line="112" class="code-line">これが本当の問題だった。</p>
<hr data-line="114" class="code-line">
<h2 id="%E6%88%A6%E7%95%A5%E7%9A%84%E8%A8%AD%E8%A8%88%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%82%92%E4%BD%BF%E3%82%8F%E3%81%AA%E3%81%84%E3%81%A8%E4%BD%95%E3%81%8C%E8%B5%B7%E3%81%8D%E3%82%8B%E3%81%AE%E3%81%8B" data-line="116" class="code-line">
<a class="header-anchor-link" href="#%E6%88%A6%E7%95%A5%E7%9A%84%E8%A8%AD%E8%A8%88%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%82%92%E4%BD%BF%E3%82%8F%E3%81%AA%E3%81%84%E3%81%A8%E4%BD%95%E3%81%8C%E8%B5%B7%E3%81%8D%E3%82%8B%E3%81%AE%E3%81%8B" aria-hidden="true"></a> 戦略的設計パターンを使わないと何が起きるのか</h2>
<p data-line="118" class="code-line">もう少し業務システムっぽい例で考えてみる。</p>
<p data-line="120" class="code-line">たとえば、業務システムに「支払方法」という区分があるとする。</p>
<p data-line="122" class="code-line">最初はこうだった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="124"><span class="line"><span>支払方法</span></span>
<span class="line"><span>- 納付書</span></span>
<span class="line"><span>- 口座振替</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="130" class="code-line">このくらいなら、if文で書いても問題なさそうに見える。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="132"><span class="line"><span style="color:#F97583">if</span><span style="color:#E1E4E8"> (paymentType </span><span style="color:#F97583">===</span><span style="color:#9ECBFF"> "payment_slip"</span><span style="color:#E1E4E8">) {</span></span>
<span class="line"><span style="color:#B392F0">  createPaymentSlipInvoice</span><span style="color:#E1E4E8">();</span></span>
<span class="line"><span style="color:#E1E4E8">} </span><span style="color:#F97583">else</span><span style="color:#F97583"> if</span><span style="color:#E1E4E8"> (paymentType </span><span style="color:#F97583">===</span><span style="color:#9ECBFF"> "bank_transfer"</span><span style="color:#E1E4E8">) {</span></span>
<span class="line"><span style="color:#B392F0">  createBankTransferInvoice</span><span style="color:#E1E4E8">();</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="140" class="code-line">実際、最初はこれで動く。</p>
<p data-line="142" class="code-line">問題は、この <code>paymentType</code> が一箇所だけで使われるとは限らないことだ。</p>
<p data-line="144" class="code-line">請求書作成。<br>
画面表示。<br>
入力チェック。<br>
CSV出力。<br>
PDF出力。<br>
会計連携。<br>
通知文言。<br>
締め処理。<br>
取消処理。</p>
<p data-line="154" class="code-line">気づけば、同じ <code>paymentType</code> の分岐が、あちこちに散らばる。</p>
<p data-line="156" class="code-line">もし、この分岐が1000か所にあったらどうなるか。</p>
<p data-line="158" class="code-line">そこに、新しく「クレジットカード」が追加される。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="160"><span class="line"><span>支払方法</span></span>
<span class="line"><span>- 納付書</span></span>
<span class="line"><span>- 口座振替</span></span>
<span class="line"><span>- クレジットカード</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="167" class="code-line">この瞬間、1000か所のif文を見に行くことになる。</p>
<p data-line="169" class="code-line">もちろん、実際には全部を直すとは限らない。</p>
<p data-line="171" class="code-line">でも、全部を確認しないと安心できない。</p>
<p data-line="173" class="code-line">これがつらい。</p>
<p data-line="175" class="code-line">コードが多いことよりも、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="177"><span class="line"><span>どこに分岐が散らばっているか分からない</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="181" class="code-line">ことが怖い。</p>
<p data-line="183" class="code-line">しかも、AIに修正を頼むときもつらい。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="185"><span class="line"><span>支払方法にクレジットカードを追加してください。</span></span>
<span class="line"><span>関連する箇所を全部直してください。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="190" class="code-line">こういう依頼になってしまう。</p>
<p data-line="192" class="code-line">これは怖い。</p>
<p data-line="194" class="code-line">AIは頑張って探す。<br>
人間も頑張ってレビューする。</p>
<p data-line="197" class="code-line">でも、どこまで見れば安心なのか分からない。</p>
<hr data-line="199" class="code-line">
<h2 id="strategy-%2F-registry-%E3%82%92%E4%BD%BF%E3%81%86%E3%81%A8%E3%81%A9%E3%81%86%E5%A4%89%E3%82%8F%E3%82%8B%E3%81%AE%E3%81%8B" data-line="201" class="code-line">
<a class="header-anchor-link" href="#strategy-%2F-registry-%E3%82%92%E4%BD%BF%E3%81%86%E3%81%A8%E3%81%A9%E3%81%86%E5%A4%89%E3%82%8F%E3%82%8B%E3%81%AE%E3%81%8B" aria-hidden="true"></a> Strategy / Registry を使うとどう変わるのか</h2>
<p data-line="203" class="code-line">一方で、Strategy / Registry 的に考えると、支払方法ごとの処理を外へ出せる。</p>
<p data-line="205" class="code-line">たとえば、こういう形にする。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="207"><span class="line"><span style="color:#F97583">const</span><span style="color:#79B8FF"> paymentStrategies</span><span style="color:#F97583"> =</span><span style="color:#E1E4E8"> {</span></span>
<span class="line"><span style="color:#E1E4E8">  payment_slip: {</span></span>
<span class="line"><span style="color:#E1E4E8">    label: </span><span style="color:#9ECBFF">"納付書"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#E1E4E8">    validate: validatePaymentSlip,</span></span>
<span class="line"><span style="color:#E1E4E8">    createInvoice: createPaymentSlipInvoice,</span></span>
<span class="line"><span style="color:#E1E4E8">    exportCsv: exportPaymentSlipCsv</span></span>
<span class="line"><span style="color:#E1E4E8">  },</span></span>
<span class="line"><span style="color:#E1E4E8">  bank_transfer: {</span></span>
<span class="line"><span style="color:#E1E4E8">    label: </span><span style="color:#9ECBFF">"口座振替"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#E1E4E8">    validate: validateBankTransfer,</span></span>
<span class="line"><span style="color:#E1E4E8">    createInvoice: createBankTransferInvoice,</span></span>
<span class="line"><span style="color:#E1E4E8">    exportCsv: exportBankTransferCsv</span></span>
<span class="line"><span style="color:#E1E4E8">  }</span></span>
<span class="line"><span style="color:#E1E4E8">};</span></span>
<span class="line"></span></code></pre></div><p data-line="224" class="code-line">呼び出す側は、こうなる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="226"><span class="line"><span style="color:#F97583">const</span><span style="color:#79B8FF"> strategy</span><span style="color:#F97583"> =</span><span style="color:#E1E4E8"> paymentStrategies[paymentType];</span></span>
<span class="line"></span>
<span class="line"><span style="color:#E1E4E8">strategy.</span><span style="color:#B392F0">validate</span><span style="color:#E1E4E8">(input);</span></span>
<span class="line"><span style="color:#E1E4E8">strategy.</span><span style="color:#B392F0">createInvoice</span><span style="color:#E1E4E8">(input);</span></span>
<span class="line"><span style="color:#E1E4E8">strategy.</span><span style="color:#B392F0">exportCsv</span><span style="color:#E1E4E8">(input);</span></span>
<span class="line"></span></code></pre></div><p data-line="234" class="code-line">呼び出す側は、「納付書なのか、口座振替なのか」を細かく知らなくてよい。</p>
<p data-line="236" class="code-line"><code>paymentType</code> に対応するStrategyを取り出して、<br>
そのStrategyに処理を任せる。</p>
<p data-line="239" class="code-line">この状態で「クレジットカード」が増えたら、基本的にはStrategyを一つ追加する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="241"><span class="line"><span style="color:#E1E4E8">paymentStrategies.credit_card </span><span style="color:#F97583">=</span><span style="color:#E1E4E8"> {</span></span>
<span class="line"><span style="color:#E1E4E8">  label: </span><span style="color:#9ECBFF">"クレジットカード"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#E1E4E8">  validate: validateCreditCard,</span></span>
<span class="line"><span style="color:#E1E4E8">  createInvoice: createCreditCardInvoice,</span></span>
<span class="line"><span style="color:#E1E4E8">  exportCsv: exportCreditCardCsv</span></span>
<span class="line"><span style="color:#E1E4E8">};</span></span>
<span class="line"></span></code></pre></div><p data-line="250" class="code-line">もちろん、実務では既存処理との調整やテストは必要になる。</p>
<p data-line="252" class="code-line">でも、大事なのはここだ。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="254"><span class="line"><span>1000か所のif文を探し回るのではなく、</span></span>
<span class="line"><span>1か所に「クレジットカード用のStrategyを追加する」</span></span>
<span class="line"><span>という作業にできる。</span></span>
<span class="line"><span></span></span></code></pre></div><blockquote data-line="260" class="code-line">
<p data-line="260" class="code-line">1000か所 と 1か所 。どちらがお好みですか？</p>
</blockquote>
<p data-line="263" class="code-line">これが、私が理解した戦略的設計パターンだった。</p>
<table data-line="265" class="code-line">
<thead data-line="265" class="code-line">
<tr data-line="265" class="code-line">
<th>観点</th>
<th>if文が散らばる設計</th>
<th>Strategy / Registry</th>
</tr>
</thead>
<tbody data-line="267" class="code-line">
<tr data-line="267" class="code-line">
<td>新区分追加</td>
<td>関係しそうなif文を探す</td>
<td>Strategyを追加する</td>
</tr>
<tr data-line="268" class="code-line">
<td>影響範囲</td>
<td>広く散る(Ex.1000か所)</td>
<td>原則としてStrategy周辺に寄る(Ex.1か所)</td>
</tr>
<tr data-line="269" class="code-line">
<td>レビュー</td>
<td>どこを見ればよいか分かりにくい</td>
<td>追加Strategyを中心に見ればよい</td>
</tr>
<tr data-line="270" class="code-line">
<td>テスト</td>
<td>分岐経路が散らばる</td>
<td>Strategy単位でテストしやすい</td>
</tr>
<tr data-line="271" class="code-line">
<td>AIへの依頼</td>
<td>「関連箇所を全部直して」になりがち</td>
<td>「このStrategyを追加して」になりやすい</td>
</tr>
</tbody>
</table>
<p data-line="273" class="code-line">ここでようやく、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="275"><span class="line"><span>if文で分岐を書くのは初級者</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="279" class="code-line">という言葉の意味が、少し見えてきた。</p>
<p data-line="281" class="code-line">if文を書くこと自体が悪いのではない。</p>
<p data-line="283" class="code-line">増え続ける区分の責任を、本体側に散らばらせるのが危ない。</p>
<p data-line="285" class="code-line">そういう話だった。</p>
<hr data-line="287" class="code-line">
<h2 id="%E3%81%82%E3%82%8C%EF%BC%9F%E6%98%94%E8%A6%8B%E3%81%9F%E7%BE%8E%E3%81%97%E3%81%84%E3%82%B3%E3%83%BC%E3%83%89%E3%80%81%E3%81%82%E3%82%8C%E3%81%98%E3%82%83%E3%82%93" data-line="289" class="code-line">
<a class="header-anchor-link" href="#%E3%81%82%E3%82%8C%EF%BC%9F%E6%98%94%E8%A6%8B%E3%81%9F%E7%BE%8E%E3%81%97%E3%81%84%E3%82%B3%E3%83%BC%E3%83%89%E3%80%81%E3%81%82%E3%82%8C%E3%81%98%E3%82%83%E3%82%93" aria-hidden="true"></a> あれ？昔見た美しいコード、あれじゃん</h2>
<p data-line="291" class="code-line">しばらくして、あることに気づいた。</p>
<p data-line="293" class="code-line">自分が昔、ノーコード系のマスタメンテナンスシステムを作るきっかけになった、<br>
フリーのGridコントロールのサンプルコード。</p>
<p data-line="296" class="code-line">あれが、まさにこの考え方で書かれていた。</p>
<p data-line="298" class="code-line">Gridから編集画面を自動生成するサンプルだった。</p>
<p data-line="300" class="code-line">見た目が、とにかく美しかった。</p>
<p data-line="302" class="code-line">分岐はある。<br>
でも、分岐が汚くない。</p>
<p data-line="305" class="code-line">処理の種類ごとに、責務が分かれている。<br>
本体が全部を抱えていない。</p>
<p data-line="308" class="code-line">なんやぁーーー。</p>
<p data-line="310" class="code-line">これのことだったのか。</p>
<p data-line="312" class="code-line">そのとき、ようやく腹落ちした。</p>
<p data-line="314" class="code-line">戦略的設計パターンとは、<br>
難しい言葉で上級者ぶるためのものではなかった。</p>
<p data-line="317" class="code-line">増え続ける処理を、<br>
人間が理解できる形に分けるための考え方だった。</p>
<hr data-line="320" class="code-line">
<h2 id="%E3%81%9D%E3%81%97%E3%81%A6studio%E3%81%8F%E3%82%93%E3%81%8C%E5%A4%AA%E3%81%A3%E3%81%9F" data-line="322" class="code-line">
<a class="header-anchor-link" href="#%E3%81%9D%E3%81%97%E3%81%A6studio%E3%81%8F%E3%82%93%E3%81%8C%E5%A4%AA%E3%81%A3%E3%81%9F" aria-hidden="true"></a> そしてStudioくんが太った</h2>
<p data-line="324" class="code-line">時は流れて、2026年。</p>
<p data-line="326" class="code-line">私はAIと一緒にStudioくんを作っていた。</p>
<p data-line="328" class="code-line">Studioくんについては、#1「Studioくん爆誕物語」で書いたので、ここでは深くは触れない。</p>
<p data-line="330" class="code-line">ただ一つだけ補足しておくと、Studioくんには前世がある。</p>
<p data-line="332" class="code-line">昔作っていたノーコード系のマスタメンテナンスシステムだ。</p>
<p data-line="334" class="code-line">当時の構造は、ざっくり言えばこうだった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="336"><span class="line"><span>Web → DB(data, ViewDef) → JSON → Web</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="340" class="code-line">DB側に data と ViewDef があり、<br>
WebはそれをJSONとして受け取って画面を作っていた。</p>
<p data-line="343" class="code-line">Studioくんでは、その思想がJSON側へ移った。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="345"><span class="line"><span>JSON(data, ViewDef) → Web</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="349" class="code-line">つまり、昔からやっていた「データとViewDefから画面を作る」という考え方が、<br>
AI時代のJSON世界に転生したようなものだった。</p>
<p data-line="352" class="code-line">ここまではよかった。</p>
<p data-line="354" class="code-line">問題は、その後である。</p>
<p data-line="356" class="code-line">Studioくんは食欲旺盛だった。</p>
<p data-line="358" class="code-line">ViewDefを食べる。<br>
Actionを食べる。<br>
Markdownを食べる。<br>
Diffを食べる。<br>
ExpectedDefを食べる。<br>
Incidentを食べる。</p>
<p data-line="365" class="code-line">JSONを食べる。<br>
Markdownを食べる。<br>
Git diffまで食べる。</p>
<p data-line="369" class="code-line">そして気づいた。</p>
<p data-line="371" class="code-line">app.jsが太っている。</p>
<p data-line="373" class="code-line">最初は1KSぐらいだった気がする。</p>
<p data-line="375" class="code-line">それが、気づけば5KSぐらいになっていた。</p>
<p data-line="377" class="code-line">共通化しているはずなのに、太っている。</p>
<p data-line="379" class="code-line">意味が分からない。</p>
<p data-line="381" class="code-line">いや、意味は分かる。</p>
<p data-line="383" class="code-line">Studioくんが食べたのである。</p>
<hr data-line="385" class="code-line">
<h2 id="%E5%85%B1%E9%80%9A%E5%8C%96%E3%81%97%E3%81%9F%E3%81%AE%E3%81%AB%E5%A4%AA%E3%82%8B" data-line="387" class="code-line">
<a class="header-anchor-link" href="#%E5%85%B1%E9%80%9A%E5%8C%96%E3%81%97%E3%81%9F%E3%81%AE%E3%81%AB%E5%A4%AA%E3%82%8B" aria-hidden="true"></a> 共通化したのに太る</h2>
<p data-line="389" class="code-line">ここで一つ、誤解していたことに気づいた。</p>
<p data-line="391" class="code-line">私は、共通化すればコードは痩せると思っていた。</p>
<p data-line="393" class="code-line">重複をなくす。<br>
共通関数にする。<br>
同じ処理を一箇所にまとめる。</p>
<p data-line="397" class="code-line">そうすれば、コードは減る。</p>
<p data-line="399" class="code-line">たしかに、それは間違っていない。</p>
<p data-line="401" class="code-line">でも、共通化には別の側面があった。</p>
<p data-line="403" class="code-line">共通化すると、共通化を支えるための構造が必要になる。</p>
<p data-line="405" class="code-line">設定が増える。<br>
Registryが増える。<br>
定義が増える。<br>
呼び出し口が増える。</p>
<p data-line="410" class="code-line">つまり、体重は減らないことがある。</p>
<p data-line="412" class="code-line">むしろ増えることすらある。</p>
<p data-line="414" class="code-line">ただし、太り方が変わる。</p>
<p data-line="416" class="code-line">ここが大事だった。</p>
<hr data-line="418" class="code-line">
<h2 id="5ks%E3%81%8B%E3%82%8910ks%E3%81%B8" data-line="420" class="code-line">
<a class="header-anchor-link" href="#5ks%E3%81%8B%E3%82%8910ks%E3%81%B8" aria-hidden="true"></a> 5KSから10KSへ</h2>
<p data-line="422" class="code-line">本当は、5KSぐらいになった時点で分かっていた。</p>
<p data-line="424" class="code-line">これは単なる共通化だけでは足りない。</p>
<p data-line="426" class="code-line">Rendererも、Actionも、FieldTypeも、ExpectedDefも、<br>
種類が増える前提で考えないといけない。</p>
<p data-line="429" class="code-line">つまり、戦略的設計パターンの出番だった。</p>
<p data-line="431" class="code-line">でも、そのときの私は思った。</p>
<p data-line="433" class="code-line">まあ、次でええか。</p>
<p data-line="435" class="code-line">目の前には、追加したい機能がある。<br>
Markdownも出したい。<br>
Diffも見たい。<br>
Expectedも管理したい。<br>
画面状態JSONも比較したい。</p>
<p data-line="441" class="code-line">Studioくんは、どんどん食べる。</p>
<p data-line="443" class="code-line">そして気づけば、5KSが10KSぐらいになっていた。</p>
<p data-line="445" class="code-line">あかん。</p>
<p data-line="447" class="code-line">これはもう、成長期ではない。</p>
<p data-line="449" class="code-line">設計の成人病である。</p>
<hr data-line="451" class="code-line">
<h2 id="%E6%85%8C%E3%81%A6%E3%81%A6strategy-%2F-registry%E5%8C%96%E3%81%99%E3%82%8B" data-line="453" class="code-line">
<a class="header-anchor-link" href="#%E6%85%8C%E3%81%A6%E3%81%A6strategy-%2F-registry%E5%8C%96%E3%81%99%E3%82%8B" aria-hidden="true"></a> 慌ててStrategy / Registry化する</h2>
<p data-line="455" class="code-line">そこで、ようやく本格的に向き合うことになった。</p>
<p data-line="457" class="code-line">RendererをRegistry化する。<br>
ActionをRegistry化する。<br>
FieldTypeごとの処理を分ける。<br>
ExpectedDefの比較処理も、CompareStrategyとして分ける。</p>
<p data-line="462" class="code-line">本体が、すべての種類をif文で抱え込まないようにする。</p>
<p data-line="464" class="code-line">たとえば、考え方としてはこうである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="466"><span class="line"><span style="color:#F97583">const</span><span style="color:#79B8FF"> renderer</span><span style="color:#F97583"> =</span><span style="color:#E1E4E8"> rendererRegistry[field.type];</span></span>
<span class="line"><span style="color:#E1E4E8">renderer.</span><span style="color:#B392F0">render</span><span style="color:#E1E4E8">(field, value);</span></span>
<span class="line"></span></code></pre></div><p data-line="471" class="code-line">もちろん、実際のコードはもっと複雑である。</p>
<p data-line="473" class="code-line">でも、大事なのはここだ。</p>
<p data-line="475" class="code-line">本体が、すべての種類を知らなくてよい。</p>
<p data-line="477" class="code-line">本体は、Registryに聞く。<br>
処理の実体は、それぞれのStrategyが持つ。</p>
<p data-line="480" class="code-line">これによって、分岐の責任を外へ逃がせる。</p>
<p data-line="482" class="code-line">if文をゼロにすることが目的ではない。</p>
<p data-line="484" class="code-line">if文が本体に集まりすぎないようにする。</p>
<p data-line="486" class="code-line">ここが大事だった。</p>
<hr data-line="488" class="code-line">
<h2 id="%E3%81%A7%E3%82%82%E3%80%81%E4%BD%93%E9%87%8D%E3%81%AF%E6%B8%9B%E3%82%89%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F" data-line="490" class="code-line">
<a class="header-anchor-link" href="#%E3%81%A7%E3%82%82%E3%80%81%E4%BD%93%E9%87%8D%E3%81%AF%E6%B8%9B%E3%82%89%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F" aria-hidden="true"></a> でも、体重は減らなかった</h2>
<p data-line="492" class="code-line">Strategy / Registry化した。</p>
<p data-line="494" class="code-line">これで痩せる。</p>
<p data-line="496" class="code-line">そう思っていた。</p>
<p data-line="498" class="code-line">でも、体重は劇的には減らなかった。</p>
<p data-line="500" class="code-line">app.jsを分けても、コード全体の量はそこまで減らない。<br>
むしろ、RegistryやStrategyのためのファイルは増える。</p>
<p data-line="503" class="code-line">一瞬、思った。</p>
<p data-line="505" class="code-line">あれ？</p>
<p data-line="507" class="code-line">ダイエット失敗？</p>
<p data-line="509" class="code-line">でも、違った。</p>
<p data-line="511" class="code-line">これはダイエットではなかった。</p>
<p data-line="513" class="code-line">健康診断だった。</p>
<p data-line="515" class="code-line">どこに何の責務があるのか分かる。<br>
どの処理がどの種類を担当しているのか分かる。<br>
追加したとき、どこを見ればよいか分かる。<br>
テストすべき単位が見える。</p>
<p data-line="520" class="code-line">体重は変わらない。</p>
<p data-line="522" class="code-line">でも、身体の構造が分かるようになった。</p>
<p data-line="524" class="code-line">Studioくんは痩せなかった。</p>
<p data-line="526" class="code-line">でも、どこに何を食べたかは分かるようになった。</p>
<hr data-line="528" class="code-line">
<h2 id="ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%A7%E6%9C%AC%E5%BD%93%E3%81%AB%E6%80%96%E3%81%84%E3%81%93%E3%81%A8" data-line="530" class="code-line">
<a class="header-anchor-link" href="#ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%A7%E6%9C%AC%E5%BD%93%E3%81%AB%E6%80%96%E3%81%84%E3%81%93%E3%81%A8" aria-hidden="true"></a> AI駆動開発で本当に怖いこと</h2>
<p data-line="532" class="code-line">ここで、AI駆動開発の話に戻る。</p>
<p data-line="534" class="code-line">AIがコードを書く時代になった。</p>
<p data-line="536" class="code-line">AIは速い。<br>
こちらが頼めば、どんどんコードを書く。</p>
<p data-line="539" class="code-line">しかし、ここで怖いのは、AIがコードを書くことそのものではない。</p>
<p data-line="541" class="code-line">怖いのは、AIが書いたコードを、<br>
人間が承認できない形で太らせてしまうことだ。</p>
<p data-line="544" class="code-line">行数が少ないから安全、ではない。</p>
<p data-line="546" class="code-line">短い巨大if文も危ない。</p>
<p data-line="548" class="code-line">逆に、行数が多くても、責務が分かれていて、<br>
どこを見ればよいか分かるコードは承認しやすい。</p>
<p data-line="551" class="code-line">AI駆動開発で大事なのは、コードを短くすることではない。</p>
<p data-line="553" class="code-line">人間が承認できる形に、責務を分けることだ。</p>
<hr data-line="555" class="code-line">
<h2 id="%E3%83%86%E3%82%B9%E3%83%88%E3%81%B8%E3%81%AE%E4%BF%A1%E9%A0%BC%E3%82%82%E5%A4%89%E3%82%8F%E3%82%8B" data-line="557" class="code-line">
<a class="header-anchor-link" href="#%E3%83%86%E3%82%B9%E3%83%88%E3%81%B8%E3%81%AE%E4%BF%A1%E9%A0%BC%E3%82%82%E5%A4%89%E3%82%8F%E3%82%8B" aria-hidden="true"></a> テストへの信頼も変わる</h2>
<p data-line="559" class="code-line">責務が分かれると、テストの見え方も変わる。</p>
<p data-line="561" class="code-line">本体にすべての分岐が詰まっていると、<br>
テストが通っていても不安が残る。</p>
<p data-line="564" class="code-line">どの分岐を通ったのか。<br>
どの条件が保証されているのか。<br>
どの種類の処理が対象なのか。</p>
<p data-line="568" class="code-line">見えにくい。</p>
<p data-line="570" class="code-line">でも、Strategyごとに責務が分かれていれば、<br>
テスト対象も分けやすい。</p>
<p data-line="573" class="code-line">Rendererのテスト。<br>
Actionのテスト。<br>
CompareStrategyのテスト。<br>
FieldTypeごとのテスト。</p>
<p data-line="578" class="code-line">これは、テストコードへの信頼を高めるための設計でもある。</p>
<p data-line="581" class="code-line">私が最近考えているAI駆動開発では、<br>
テストコードは単なる品質保証ではない。</p>
<p data-line="584" class="code-line">判断の根拠を、再現可能な形で残すためのものだ。</p>
<p data-line="586" class="code-line">そのためには、テストしやすい責務構造が必要になる。</p>
<p data-line="588" class="code-line">つまり、Strategy / Registry化は、<br>
コードを美しくするためだけではなかった。</p>
<p data-line="591" class="code-line">AIが生成したコードを、<br>
人間がレビューし、承認し、テストで信じるための構造だった。</p>
<hr data-line="594" class="code-line">
<h2 id="if%E6%96%87%E3%81%8C%E6%82%AA%E3%81%84%E3%82%8F%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" data-line="596" class="code-line">
<a class="header-anchor-link" href="#if%E6%96%87%E3%81%8C%E6%82%AA%E3%81%84%E3%82%8F%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> if文が悪いわけではない</h2>
<p data-line="598" class="code-line">念のために書いておく。</p>
<p data-line="600" class="code-line">if文が悪いわけではない。</p>
<p data-line="602" class="code-line">if文は普通に使う。<br>
必要な場所では使う。</p>
<p data-line="605" class="code-line">問題は、増え続ける種類の分岐を、<br>
本体が全部抱え込み続けることだ。</p>
<p data-line="608" class="code-line">そこに気づかないまま進むと、<br>
コードは太る。</p>
<p data-line="611" class="code-line">しかも、ただ太るだけではない。</p>
<p data-line="613" class="code-line">承認しにくく太る。<br>
テストしにくく太る。<br>
AIに説明しにくく太る。</p>
<p data-line="617" class="code-line">これがつらい。</p>
<p data-line="619" class="code-line">だから、分岐の責任を外へ逃がす。</p>
<p data-line="621" class="code-line">Strategyへ逃がす。<br>
Registryへ逃がす。<br>
ViewDefへ逃がす。<br>
ExpectedDefへ逃がす。</p>
<p data-line="626" class="code-line">コードの中に閉じ込めるのではなく、<br>
構造として扱える場所へ移す。</p>
<p data-line="629" class="code-line">これが、Studioくんでやりたかったことだった。</p>
<hr data-line="631" class="code-line">
<h2 id="2020%E5%B9%B4%E3%81%AE%E5%82%B7%E3%81%8C%E3%80%81studio%E3%81%8F%E3%82%93%E3%81%A7%E5%9B%9E%E5%8F%8E%E3%81%95%E3%82%8C%E3%81%9F" data-line="633" class="code-line">
<a class="header-anchor-link" href="#2020%E5%B9%B4%E3%81%AE%E5%82%B7%E3%81%8C%E3%80%81studio%E3%81%8F%E3%82%93%E3%81%A7%E5%9B%9E%E5%8F%8E%E3%81%95%E3%82%8C%E3%81%9F" aria-hidden="true"></a> 2020年の傷が、Studioくんで回収された</h2>
<p data-line="635" class="code-line">2020年頃、私はこう思った。</p>
<p data-line="637" class="code-line">if文で処理分岐を書くのは初級者らしい。</p>
<p data-line="639" class="code-line">えっ。<br>
俺、初級者だったの？</p>
<p data-line="642" class="code-line">その衝撃から、戦略的設計パターンを調べた。<br>
3か月ぐらいかけて、ようやく腹落ちした。</p>
<p data-line="645" class="code-line">ただ、そのときはまだ、知識としての理解だった。</p>
<p data-line="647" class="code-line">2026年。</p>
<p data-line="649" class="code-line">Studioくんが太った。</p>
<p data-line="651" class="code-line">共通化したのに太った。</p>
<p data-line="653" class="code-line">そのとき、昔の傷が戻ってきた。</p>
<p data-line="655" class="code-line">あれだ。</p>
<p data-line="657" class="code-line">これは、あのときの問題だ。</p>
<p data-line="659" class="code-line">if文で処理分岐を抱え続けると、<br>
本体が太る。</p>
<p data-line="662" class="code-line">共通化だけでは足りない。</p>
<p data-line="664" class="code-line">分岐の責任を、設計として逃がす必要がある。</p>
<p data-line="666" class="code-line">私は、ようやくその知識を、<br>
AI駆動開発の現場で使うことになった。</p>
<p data-line="669" class="code-line">Studioくんは、2020年の宿題を回収してくれた。</p>
<hr data-line="671" class="code-line">
<h2 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" data-line="673" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" aria-hidden="true"></a> おわりに</h2>
<p data-line="675" class="code-line">Studioくんは太った。</p>
<p data-line="677" class="code-line">共通化したのに太った。</p>
<p data-line="679" class="code-line">Strategy / Registry化しても、劇的には痩せなかった。</p>
<p data-line="681" class="code-line">でも、それでよかった。</p>
<p data-line="683" class="code-line">目的はダイエットではなかった。</p>
<p data-line="685" class="code-line">目的は、AIが生成したコードを、<br>
人間が承認できる構造にすることだった。</p>
<p data-line="688" class="code-line">コードの行数を減らすことではなく、<br>
責務を見える場所に分けること。</p>
<p data-line="691" class="code-line">巨大なif文を眺めて祈るのではなく、<br>
処理の種類ごとに、見る場所とテストする場所を分けること。</p>
<p data-line="694" class="code-line">それが、AI駆動開発で必要な設計なのだと思う。</p>
<p data-line="696" class="code-line">戦略的設計パターンは、上級者ぶるための技術ではなかった。</p>
<p data-line="698" class="code-line">AI時代に、<br>
人間がコードを信じるための構造だった。</p>
<p data-line="701" class="code-line">なお、Studioくんは今日も食欲旺盛である。</p>
<p data-line="703" class="code-line">次回へ続く。</p>
<hr data-line="706" class="code-line">
<p data-line="708" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌 や 思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="710" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="713" class="code-line">
<li data-line="713" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>

