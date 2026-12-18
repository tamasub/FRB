<!-- FRB_Blogs generated; category=AI協働 -->

# AI協働 — 記事一覧

記事数: 11


---

# 2026-08-28 19:07:24 JST — AI協働 判断構造モデル — CORA Model — 足りていなかったのは判断軸・制約！？
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-collaboration-cora-model
- 更新日時: 2026-12-18 20:33:51 JST
- Tags: promptengineering, decisionmaking, aicollaboration, cora, FRB研究所

<h1 id="cora-model(%E3%82%B3%E3%83%BC%E3%83%A9%E3%83%BB%E3%83%A2%E3%83%87%E3%83%AB)" data-line="0" class="code-line">
<a class="header-anchor-link" href="#cora-model(%E3%82%B3%E3%83%BC%E3%83%A9%E3%83%BB%E3%83%A2%E3%83%87%E3%83%AB)" aria-hidden="true"></a> CORA Model(コーラ・モデル)</h1>
<h3 id="%E7%A9%BA%E9%96%93%E8%A8%AD%E8%A8%88%E8%83%BD%E5%8A%9B%E3%82%92%E9%8D%9B%E3%81%88%E3%82%88%E3%81%86%EF%BC%81" data-line="3" class="code-line">
<a class="header-anchor-link" href="#%E7%A9%BA%E9%96%93%E8%A8%AD%E8%A8%88%E8%83%BD%E5%8A%9B%E3%82%92%E9%8D%9B%E3%81%88%E3%82%88%E3%81%86%EF%BC%81" aria-hidden="true"></a> 空間設計能力を鍛えよう！</h3>
<p data-line="5" class="code-line">AIに何を指示するかではなく、<br>
<strong>AIが適切に判断できる空間をどう設計するか。</strong></p>
<p data-line="8" class="code-line">そのための設計要素が、<strong>CORA Model</strong>。</p>
<p data-line="10" class="code-line">その空間の広さが、AIの裁量範囲。</p>
<p data-line="12" class="code-line">そして、その空間の設計品質が、AI協働の品質を左右する。</p>
<blockquote data-line="15" class="code-line">
<p data-line="15" class="code-line">AIに適切な指示を出す能力から、<br>
AIが適切に判断できる空間を設計する能力へシフトしよう！！</p>
</blockquote>
<hr data-line="18" class="code-line">
<blockquote data-line="21" class="code-line">
<p data-line="21" class="code-line">文脈で行動に意味を与え、<br>
制約で絶対に越えてはいけない壁をつくり、<br>
判断軸で進む方向を決め、<br>
責務で果たすべきことを定め、<br>
目的関数でより良い経路を選ぶ。</p>
<p data-line="27" class="code-line">これが、AIが適切に判断できる空間の設計である。</p>
</blockquote>
<p data-line="29" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/da12c26bf3ed678e6c2e0023.png?sha=9e205cab8ea4360dc692f230423166729da5c829" alt="画像" class="md-img" loading="lazy"></p>
<p data-line="32" class="code-line">必要な制約を設けながら、AIの裁量範囲を最大化する。<br>
人間が細かく指示する能力から、AIが適切に<strong>判断できる空間を設計する能力</strong>へ。</p>
<hr data-line="35" class="code-line">
<p data-line="37" class="code-line">前回の記事では、AI協働で何でも「文脈」と呼んでしまうと、判断に必要な情報がぼやけるという話を書いた。</p>
<p data-line="39" class="code-line">そこで、少なくとも次の情報は分けて扱うことにした。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="41"><span class="line"><span>文脈</span></span>
<span class="line"><span>判断軸</span></span>
<span class="line"><span>制約</span></span>
<span class="line"><span>責務</span></span>
<span class="line"><span>判断ログ</span></span>
<span class="line"><span>思考ログ</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="50" class="code-line">特に重要だったのは、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="52"><span class="line"><span>判断軸 = 壁の内側で、どれを優先するか</span></span>
<span class="line"><span>制約   = 越えてはいけない壁</span></span>
<span class="line"><span>責務   = その壁と期待を、誰が保証するか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="58" class="code-line">という分離だった。</p>
<hr data-line="60" class="code-line">
<p data-line="62" class="code-line">判断軸と制約を分けることで、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="64"><span class="line"><span>1. 制約違反の候補を落とす</span></span>
<span class="line"><span>2. 残った候補を判断軸で比較する</span></span>
<span class="line"><span>3. 採用した結果を、責務として誰が保証するかを決める</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="70" class="code-line">という判断の流れが見え始めた。</p>
<p data-line="72" class="code-line">さらに、個別の判断は判断ログへ残し、そこから再利用できる判断軸・制約・責務を蒸留していく。</p>
<p data-line="74" class="code-line">前回の記事の最後では、この考え方を備忘録として、ひとまず <strong>「AI協働 思考フレームワーク」</strong> と置いた。</p>
<p data-line="76" class="code-line">しかし、書きながら一つ思った。</p>
<blockquote data-line="78" class="code-line">
<p data-line="78" class="code-line">これ、もう備忘録ではなく、AI協働における「判断構造」として独立させてもいいのではないか。</p>
</blockquote>
<p data-line="80" class="code-line">そこで今回、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="82"><span class="line"><span>文脈</span></span>
<span class="line"><span>判断軸</span></span>
<span class="line"><span>制約</span></span>
<span class="line"><span>責務</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="89" class="code-line">の4つを、AI協働における判断構造として整理し直す。</p>
<p data-line="91" class="code-line">そして、この判断構造モデルに名前を付けた。</p>
<blockquote data-line="93" class="code-line">
<p data-line="93" class="code-line"><strong>CORA Model</strong></p>
</blockquote>
<p data-line="95" class="code-line">である。</p>
<p data-line="97" class="code-line">そして、2026年12月。実践を重ねる中で、もう一つ、CORAの上に明示しておきたいものが出てきた。</p>
<blockquote data-line="99" class="code-line">
<p data-line="99" class="code-line"><strong>目的関数（Objective Function）</strong></p>
</blockquote>
<p data-line="101" class="code-line">そもそも、我々は何を最大化したいのか。何を最小化したいのか。</p>
<p data-line="103" class="code-line">判断軸や制約を育てること自体が目的ではない。何のためにその判断構造を育てているのかを、AIと共有したい。</p>
<p data-line="105" class="code-line">本来、一番大切だと思っているのは、この目的関数である。</p>
<p data-line="107" class="code-line">ただし、CORAという名前は変えたくない（笑）。</p>
<p data-line="109" class="code-line">そこで、CORAの4要素は維持したまま、目的関数を<strong>最上位のオプション</strong>として追加することにした。</p>
<hr data-line="111" class="code-line">
<h1 id="ai%E5%8D%94%E5%83%8D-%E6%80%9D%E8%80%83%E3%83%95%E3%83%AC%E3%83%BC%E3%83%A0%E3%83%AF%E3%83%BC%E3%82%AF" data-line="113" class="code-line">
<a class="header-anchor-link" href="#ai%E5%8D%94%E5%83%8D-%E6%80%9D%E8%80%83%E3%83%95%E3%83%AC%E3%83%BC%E3%83%A0%E3%83%AF%E3%83%BC%E3%82%AF" aria-hidden="true"></a> AI協働 思考フレームワーク</h1>
<p data-line="115" class="code-line">前記事で備忘録的に置いていた構造を、ここで正式に整理する。</p>
<p data-line="117" class="code-line">AI協働では、すべてを一つの巨大な「プロンプト」や「文脈」に押し込むのではなく、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="119"><span class="line"><span>判断構造</span></span>
<span class="line"><span>判断ログ</span></span>
<span class="line"><span>思考ログ</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="125" class="code-line">を分けて扱う。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="127"><span class="line"><span>AI協働 思考フレームワーク</span></span>
<span class="line"><span></span></span>
<span class="line"><span>1. 判断構造</span></span>
<span class="line"><span>   └─ CORA Model（拡張構造）</span></span>
<span class="line"><span>      ├─ Objective Function  目的関数（最上位・Optional）</span></span>
<span class="line"><span>      ├─ Context             文脈</span></span>
<span class="line"><span>      ├─ Orientation         判断軸</span></span>
<span class="line"><span>      ├─ Restrictions        制約</span></span>
<span class="line"><span>      ├─ Accountability      責務</span></span>
<span class="line"><span>      └─ Optional            その他の判断支援情報</span></span>
<span class="line"><span></span></span>
<span class="line"><span>2. 判断ログ</span></span>
<span class="line"><span>   ├─ 判断内容</span></span>
<span class="line"><span>   ├─ 判断理由</span></span>
<span class="line"><span>   ├─ 参照した目的関数（定義されている場合）</span></span>
<span class="line"><span>   ├─ 適用した判断軸・制約</span></span>
<span class="line"><span>   └─ CORAへ昇格させる候補</span></span>
<span class="line"><span></span></span>
<span class="line"><span>3. 思考ログ</span></span>
<span class="line"><span>   ├─ 違和感</span></span>
<span class="line"><span>   ├─ 仮説</span></span>
<span class="line"><span>   ├─ 迷い</span></span>
<span class="line"><span>   └─ 試行錯誤</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="153" class="code-line">役割はそれぞれ異なる。</p>
<table data-line="155" class="code-line">
<thead data-line="155" class="code-line">
<tr data-line="155" class="code-line">
<th>領域</th>
<th>役割</th>
<th>一言でいうと</th>
</tr>
</thead>
<tbody data-line="157" class="code-line">
<tr data-line="157" class="code-line">
<td><strong>CORA Model</strong></td>
<td>再利用する判断情報</td>
<td>判断の型</td>
</tr>
<tr data-line="158" class="code-line">
<td><strong>判断ログ</strong></td>
<td>個別の決定と理由を残す</td>
<td>判例</td>
</tr>
<tr data-line="159" class="code-line">
<td><strong>思考ログ</strong></td>
<td>まだ収束していない違和感や仮説を残す</td>
<td>鉱脈</td>
</tr>
</tbody>
</table>
<p data-line="161" class="code-line">この3つは独立しているが、循環する。</p>
<span class="embed-block zenn-embedded zenn-embedded-mermaid"><iframe id="zenn-embedded__40d98e692224e" src="https://embed.zenn.studio/mermaid#zenn-embedded__40d98e692224e" data-content="flowchart%20TB%0A%0A%20%20%20%20F%5B%22Objective%20Function%3Cbr%2F%3E%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0%EF%BC%88%E6%9C%80%E4%B8%8A%E4%BD%8D%E3%83%BBOptional%EF%BC%89%22%5D%0A%20%20%20%20T%5B%E6%80%9D%E8%80%83%E3%83%AD%E3%82%B0%3Cbr%2F%3E%E9%81%95%E5%92%8C%E6%84%9F%E3%83%BB%E4%BB%AE%E8%AA%AC%E3%83%BB%E8%A9%A6%E8%A1%8C%E9%8C%AF%E8%AA%A4%5D%0A%20%20%20%20D%5B%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%3Cbr%2F%3E%E5%88%A4%E6%96%AD%E3%83%BB%E5%88%A4%E6%96%AD%E7%90%86%E7%94%B1%5D%0A%20%20%20%20C%5B%22CORA%20Model%3Cbr%2F%3E%E6%96%87%E8%84%88%20%2F%20%E5%88%A4%E6%96%AD%E8%BB%B8%20%2F%20%E5%88%B6%E7%B4%84%20%2F%20%E8%B2%AC%E5%8B%99%22%5D%0A%20%20%20%20E%5B%E5%AE%9F%E8%A1%8C%E3%83%BB%E6%AF%94%E8%BC%83%E3%83%BB%E5%B7%AE%E5%88%86%5D%0A%20%20%20%20A%7B%E4%BA%BA%E9%96%93%E6%89%BF%E8%AA%8D%7D%0A%0A%20%20%20%20F%20-.-%3E%7C%E5%AE%9A%E7%BE%A9%E3%81%95%E3%82%8C%E3%81%A6%E3%81%84%E3%82%8B%E5%A0%B4%E5%90%88%E3%80%81%E5%85%A8%E4%BD%93%E3%82%92%E6%96%B9%E5%90%91%E3%81%A5%E3%81%91%E3%82%8B%7C%20C%0A%20%20%20%20T%20--%3E%7C%E6%84%8F%E6%80%9D%E6%B1%BA%E5%AE%9A%E3%81%8C%E5%BF%85%E8%A6%81%E3%81%AB%E3%81%AA%E3%82%8B%7C%20D%0A%20%20%20%20C%20--%3E%7C%E5%88%A4%E6%96%AD%E6%9D%90%E6%96%99%E3%81%A8%E3%81%97%E3%81%A6%E9%81%A9%E7%94%A8%7C%20D%0A%20%20%20%20D%20--%3E%20E%0A%20%20%20%20E%20--%3E%20A%0A%0A%20%20%20%20A%20--%3E%7C%E6%89%BF%E8%AA%8D%E3%83%BB%E9%81%95%E5%92%8C%E6%84%9F%E3%83%BB%E4%BF%9D%E7%95%99%7C%20D%0A%20%20%20%20D%20--%3E%7C%E5%86%8D%E5%88%A9%E7%94%A8%E5%8F%AF%E8%83%BD%E3%81%AA%E6%83%85%E5%A0%B1%E3%82%92%E8%92%B8%E7%95%99%7C%20C%0A%20%20%20%20A%20--%3E%7C%E6%96%B0%E3%81%97%E3%81%84%E9%81%95%E5%92%8C%E6%84%9F%7C%20T" frameborder="0" scrolling="no" loading="lazy"></iframe></span><p data-line="184" class="code-line">ここで重要なのは、</p>
<blockquote data-line="186" class="code-line">
<p data-line="186" class="code-line"><strong>判断ログを保存すること自体が目的ではない</strong></p>
</blockquote>
<p data-line="188" class="code-line">という点である。</p>
<p data-line="190" class="code-line">判断ログに残った判断理由から、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="192"><span class="line"><span>これは今後も使える判断基準ではないか</span></span>
<span class="line"><span>→ Orientation</span></span>
<span class="line"><span></span></span>
<span class="line"><span>これは今後も越えてはいけない境界ではないか</span></span>
<span class="line"><span>→ Restrictions</span></span>
<span class="line"><span></span></span>
<span class="line"><span>これは誰かが継続的に保証すべきことではないか</span></span>
<span class="line"><span>→ Accountability</span></span>
<span class="line"><span></span></span>
<span class="line"><span>これは次回以降も必要な前提ではないか</span></span>
<span class="line"><span>→ Context</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="206" class="code-line">と蒸留し、CORA Modelへ戻す。</p>
<p data-line="208" class="code-line">目的関数そのものについても、実践から新しい気づきが生まれることがある。ただし、個別の判断に合わせて目的関数をAIが勝手に書き換えるのではなく、人間とAIがその意味を改めて共有し、人間の判断によって更新する。</p>
<p data-line="210" class="code-line">つまり、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="212"><span class="line"><span>思考ログ</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>判断ログ</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>CORAへ蒸留</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>次の判断へ再利用</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="222" class="code-line">という循環を作る。</p>
<p data-line="224" class="code-line">このフレームワークの中で、**CORA Modelは「判断に使う再利用可能な構造」**を担当する。</p>
<p data-line="226" class="code-line">ここから、そのCORA Model自体を整理する。</p>
<hr data-line="228" class="code-line">
<h2 id="cora-model%E3%81%A8%E3%81%AF-%EF%BD%9E%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E5%88%B6%E7%B4%84%E3%81%AF%E4%BD%95%E3%81%8C%E9%81%95%E3%81%86%E3%81%AE%E3%81%8B%EF%BD%9E" data-line="230" class="code-line">
<a class="header-anchor-link" href="#cora-model%E3%81%A8%E3%81%AF-%EF%BD%9E%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E5%88%B6%E7%B4%84%E3%81%AF%E4%BD%95%E3%81%8C%E9%81%95%E3%81%86%E3%81%AE%E3%81%8B%EF%BD%9E" aria-hidden="true"></a> CORA Modelとは　～判断軸と制約は何が違うのか～</h2>
<p data-line="232" class="code-line"><strong>CORA Model</strong> は、人間とAIが判断を共有するために必要な情報を整理するためのモデルである。</p>
<p data-line="235" class="code-line">CORAは、次の4つの要素から構成される。</p>
<ul data-line="237" class="code-line">
<li data-line="237" class="code-line"><strong>C = Context</strong></li>
<li data-line="238" class="code-line"><strong>O = Orientation</strong></li>
<li data-line="239" class="code-line"><strong>R = Restrictions</strong></li>
<li data-line="240" class="code-line"><strong>A = Accountability</strong></li>
</ul>
<p data-line="242" class="code-line">日本語では、次のように対応する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="245"><span class="line"><span></span></span>
<span class="line"><span>C : Context</span></span>
<span class="line"><span>    文脈</span></span>
<span class="line"><span></span></span>
<span class="line"><span>O : Orientation</span></span>
<span class="line"><span>    判断軸　～壁の中での複数候補の中から何を優先させるか～</span></span>
<span class="line"><span></span></span>
<span class="line"><span>R : Restrictions</span></span>
<span class="line"><span>    制約　　～壁～</span></span>
<span class="line"><span></span></span>
<span class="line"><span>A : Accountability</span></span>
<span class="line"><span>    責務</span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="261" class="code-line">さらに、2026年12月の改定では、4要素の全体を方向づける <strong>Objective Function（目的関数）</strong> を最上位のオプションとして独立させる。</p>
<p data-line="263" class="code-line">従来の、その他の判断支援情報を扱う <strong>Optional</strong> も引き続き設ける。</p>
<p data-line="265" class="code-line">CORA Modelの拡張構造を短く表すと、次のようになる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="267"><span class="line"><span>Objective Function（最上位・Optional）</span></span>
<span class="line"><span>  — 何を最大化・最小化したい？</span></span>
<span class="line"><span>                ↓</span></span>
<span class="line"><span>CORA Model</span></span>
<span class="line"><span>  C — 何をやる？　何故やる？</span></span>
<span class="line"><span>  O — 何を優先する？　何を基準に選択する？</span></span>
<span class="line"><span>  R — 何をやらない？　何を越えてはいけない？</span></span>
<span class="line"><span>  A — 何を保証する？</span></span>
<span class="line"><span></span></span>
<span class="line"><span>+ Optional — その他の判断材料</span></span>
<span class="line"><span></span></span></code></pre></div><hr data-line="280" class="code-line">
<h1 id="objective-function-%E2%80%94-%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0%EF%BC%88%E6%9C%80%E4%B8%8A%E4%BD%8D%E3%82%AA%E3%83%97%E3%82%B7%E3%83%A7%E3%83%B3%EF%BC%89" data-line="282" class="code-line">
<a class="header-anchor-link" href="#objective-function-%E2%80%94-%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0%EF%BC%88%E6%9C%80%E4%B8%8A%E4%BD%8D%E3%82%AA%E3%83%97%E3%82%B7%E3%83%A7%E3%83%B3%EF%BC%89" aria-hidden="true"></a> Objective Function — 目的関数（最上位オプション）</h1>
<p data-line="284" class="code-line"><strong>「我々は、何を最大化し、何を最小化したいのか」</strong></p>
<p data-line="286" class="code-line">目的関数は、個々の判断を越えて、CORA全体がどの方向へ進むべきかを示す。</p>
<p data-line="288" class="code-line">ここでいう目的関数は、数学的な最適化における目的関数の考え方を、AI協働に持ち込んだものである。必ずしも数式や単一の数値で定義する必要はない。定量化できる場合は評価指標や数式として定義してもよいが、現時点では自然言語による方向性の共有も許容する。</p>
<h2 id="%E7%9B%AE%E7%9A%84%E3%83%BB%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0%E3%83%BB%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%AF%E4%BD%95%E3%81%8C%E9%81%95%E3%81%86%E3%81%AE%E3%81%8B" data-line="290" class="code-line">
<a class="header-anchor-link" href="#%E7%9B%AE%E7%9A%84%E3%83%BB%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0%E3%83%BB%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%AF%E4%BD%95%E3%81%8C%E9%81%95%E3%81%86%E3%81%AE%E3%81%8B" aria-hidden="true"></a> 目的・目的関数・判断軸は何が違うのか</h2>
<p data-line="292" class="code-line">例えば、システム開発において、次の三つは似ているようで役割が違う。</p>
<table data-line="294" class="code-line">
<thead data-line="294" class="code-line">
<tr data-line="294" class="code-line">
<th>要素</th>
<th>問い</th>
<th>例</th>
</tr>
</thead>
<tbody data-line="296" class="code-line">
<tr data-line="296" class="code-line">
<td>Purpose（目的）</td>
<td>何を実現するために取り組むのか</td>
<td>AIの生成物を人間が責任を持って承認できる開発を実現する</td>
</tr>
<tr data-line="297" class="code-line">
<td>Objective Function（目的関数）</td>
<td>何を増やし、何を減らし続けたいのか</td>
<td>人間判断数の最小化</td>
</tr>
<tr data-line="298" class="code-line">
<td>Orientation（判断軸）</td>
<td>個別の選択で何を優先するのか</td>
<td>機械的に保証できる設計を優先する</td>
</tr>
</tbody>
</table>
<p data-line="300" class="code-line">目的はContextに置く。個々の選択に適用する判断基準はOrientationに置く。</p>
<p data-line="302" class="code-line">一方、複数の判断軸や設計判断を育てる理由となる最上位の最適化方向は、目的関数として独立させる。</p>
<h2 id="ai%E6%89%BF%E8%AA%8D%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E4%BA%8C%E3%81%A4%E3%81%AE%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0" data-line="304" class="code-line">
<a class="header-anchor-link" href="#ai%E6%89%BF%E8%AA%8D%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E4%BA%8C%E3%81%A4%E3%81%AE%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0" aria-hidden="true"></a> AI承認駆動開発における二つの目的関数</h2>
<p data-line="306" class="code-line">私が実践しているAI承認駆動開発では、現在、次の二つの目的関数を置いている。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="308"><span class="line"><span>第1目的関数：人間判断数の最小化</span></span>
<span class="line"><span>第2目的関数：協働における言語化コストの最小化</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="313" class="code-line">一つ目は、人間の承認能力を増やすことではなく、人間の承認が必要な領域を減らし続けるという方向につながる。</p>
<p data-line="315" class="code-line">二つ目は、人間とAIが同じ意味を何度も説明しなくてよい仕組みを育てるという方向につながる。</p>
<p data-line="317" class="code-line">例えば、人間が画面を見ながら直接微調整し、その結果を共有可能な定義として保存できるなら、AIに微調整の指示を何度も言語化する必要はない。後述するLive View Designは、その実践例である。</p>
<p data-line="319" class="code-line">この二つの目的関数は、どちらか一方を選ぶというものではない。ただし、現時点で両者を一つの数式に統合したり、厳密な重みを定めたりしているわけではない。</p>
<h2 id="%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0%E3%81%A8cora%E3%82%92%E6%8E%A5%E7%B6%9A%E3%81%99%E3%82%8B" data-line="321" class="code-line">
<a class="header-anchor-link" href="#%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0%E3%81%A8cora%E3%82%92%E6%8E%A5%E7%B6%9A%E3%81%99%E3%82%8B" aria-hidden="true"></a> 目的関数とCORAを接続する</h2>
<p data-line="323" class="code-line">「人間判断数の最小化」を例にすると、次のような判断構造を考えることができる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="325"><span class="line"><span>Objective Function：人間判断数の最小化</span></span>
<span class="line"><span></span></span>
<span class="line"><span>C：AIの生成物を人間が責任を持って承認できるようにする</span></span>
<span class="line"><span>O：承認済みの定義の再利用と、機械的に保証できる設計を優先する</span></span>
<span class="line"><span>R：必要な安全確認・品質保証・人間承認を省略しない</span></span>
<span class="line"><span>A：承認対象となる差分を提示し、変更内容を確認できる状態を保証する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="334" class="code-line">この構造では、単に人間の承認をなくせばよいという話にはならない。</p>
<p data-line="336" class="code-line">制約を満たさない候補は、目的関数にとって有利に見えても採用しない。目的関数は最上位の方向性を示すが、制約を無効化するものではない。</p>
<p data-line="338" class="code-line">そして、責務とExpectedを結び付けることで、実際に保証すべき結果を観測・検証できるようにする。個々の責務が成立したことと、長期的に目的関数が改善したことは区別して考える必要がある。</p>
<h2 id="%E3%81%AA%E3%81%9C%E4%B8%80%E7%95%AA%E5%A4%A7%E5%88%87%E3%81%AA%E3%82%82%E3%81%AE%E3%82%92optional%E3%81%AB%E3%81%99%E3%82%8B%E3%81%AE%E3%81%8B" data-line="340" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AA%E3%81%9C%E4%B8%80%E7%95%AA%E5%A4%A7%E5%88%87%E3%81%AA%E3%82%82%E3%81%AE%E3%82%92optional%E3%81%AB%E3%81%99%E3%82%8B%E3%81%AE%E3%81%8B" aria-hidden="true"></a> なぜ一番大切なものをOptionalにするのか</h2>
<p data-line="342" class="code-line">Optionalという言葉は、重要度の低さを意味していない。</p>
<p data-line="344" class="code-line">すべての協働で、明示的な目的関数まで定義する必要があるとは限らない。CORAの4要素だけでも判断を共有できる場面はある。一方、継続的に設計や判断を積み重ねる協働では、目的関数を明示する価値が大きくなる。</p>
<p data-line="346" class="code-line">定義されている場合には、CORA全体を方向づける最上位情報として扱う。定義されていない場合には、AIが勝手に最適化方向を作るのではなく、与えられた文脈・判断軸・制約・責務に基づいて判断する。</p>
<blockquote data-line="348" class="code-line">
<p data-line="348" class="code-line"><strong>構造としてはOptional。思想としては最上位。</strong></p>
</blockquote>
<p data-line="350" class="code-line">この位置づけであれば、CORAという名前を変えずに、目的関数の重要性を明示できる。</p>
<hr data-line="352" class="code-line">
<h1 id="c-%E2%80%94-context-%EF%BD%9E%E6%96%87%E8%84%88%EF%BD%9E" data-line="354" class="code-line">
<a class="header-anchor-link" href="#c-%E2%80%94-context-%EF%BD%9E%E6%96%87%E8%84%88%EF%BD%9E" aria-hidden="true"></a> C — Context　～文脈～</h1>
<p data-line="356" class="code-line"><strong>「なぜ・何のために・どんな状況でやるのか」</strong></p>
<p data-line="358" class="code-line">Contextは、判断の前提となる世界を表す。</p>
<p data-line="360" class="code-line">現在のCORA Modelでは、特に次の3つを中心要素として扱う。なお、目的関数は最上位オプションとして独立させるが、取り組み自体の目的・背景・方針は引き続きContextに置く。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="362"><span class="line"><span>目的</span></span>
<span class="line"><span>背景</span></span>
<span class="line"><span>方針</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="368" class="code-line">一般的なフレームワークや設計で使われる言葉を含めると、例えば次のようなものがContextに入る。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="371"><span class="line"><span></span></span>
<span class="line"><span>凡例) ※：よく使う項目</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Context　～文脈～</span></span>
<span class="line"><span>├─ Purpose               目的 ※</span></span>
<span class="line"><span>├─ Objective             目標</span></span>
<span class="line"><span>├─ Goal                  ゴール ※</span></span>
<span class="line"><span>├─ Background            背景 ※</span></span>
<span class="line"><span>├─ Situation             状況</span></span>
<span class="line"><span>├─ Problem               問題</span></span>
<span class="line"><span>├─ Issue                 課題</span></span>
<span class="line"><span>├─ Motivation            動機</span></span>
<span class="line"><span>├─ Policy                方針 ※</span></span>
<span class="line"><span>├─ Strategy              戦略</span></span>
<span class="line"><span>├─ Vision                将来像 ※</span></span>
<span class="line"><span>├─ Mission               ミッション</span></span>
<span class="line"><span>├─ Intent                意図</span></span>
<span class="line"><span>├─ Scope                 対象範囲 ※</span></span>
<span class="line"><span>├─ In Scope              対象 ※</span></span>
<span class="line"><span>├─ Out of Scope          対象外 ※</span></span>
<span class="line"><span>├─ Stakeholder           関係者</span></span>
<span class="line"><span>├─ Audience              読み手・利用者</span></span>
<span class="line"><span>├─ Environment           環境</span></span>
<span class="line"><span>├─ Current State         現状</span></span>
<span class="line"><span>├─ Desired State         あるべき姿 ※</span></span>
<span class="line"><span>├─ History               経緯</span></span>
<span class="line"><span>├─ Assumption            前提・仮定 ※</span></span>
<span class="line"><span>├─ Terminology / Definitions  用語定義</span></span>
<span class="line"><span>└─ Knowledge             背景知識</span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span></code></pre></div><hr data-line="406" class="code-line">
<h1 id="o-%E2%80%94-orientation-%EF%BD%9E%E5%88%A4%E6%96%AD%E8%BB%B8%EF%BD%9E" data-line="408" class="code-line">
<a class="header-anchor-link" href="#o-%E2%80%94-orientation-%EF%BD%9E%E5%88%A4%E6%96%AD%E8%BB%B8%EF%BD%9E" aria-hidden="true"></a> O — Orientation　～判断軸～</h1>
<p data-line="410" class="code-line"><strong>「何を重視して、どう判断するのか」</strong></p>
<p data-line="412" class="code-line">Orientation（<strong>判断軸</strong>）は、CORA Modelの中でも特に<strong>重要な要素</strong>である。</p>
<p data-line="414" class="code-line">多くのプロンプトフレームワークでは、</p>
<ul data-line="416" class="code-line">
<li data-line="416" class="code-line">Context</li>
<li data-line="417" class="code-line">Objective</li>
<li data-line="418" class="code-line">Constraints</li>
<li data-line="419" class="code-line">Role</li>
</ul>
<p data-line="421" class="code-line">などは明示されるが、</p>
<p data-line="423" class="code-line"><strong>「何を基準に判断するのか」</strong></p>
<p data-line="425" class="code-line">が独立した情報として扱われないことがある。</p>
<p data-line="427" class="code-line">CORAでは、この部分を <strong>Orientation（判断軸）</strong> として明示する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="429"><span class="line"><span></span></span>
<span class="line"><span>凡例) ※：よく使う項目</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Orientation　～判断軸～</span></span>
<span class="line"><span>├─ Judgment Criteria     判断基準 ※</span></span>
<span class="line"><span>├─ Evaluation Criteria   評価基準</span></span>
<span class="line"><span>├─ Decision Criteria     意思決定基準</span></span>
<span class="line"><span>├─ Priority              優先順位 ※</span></span>
<span class="line"><span>├─ Value                 価値</span></span>
<span class="line"><span>├─ Principle             原則</span></span>
<span class="line"><span>├─ Preference            選好</span></span>
<span class="line"><span>├─ Trade-off             トレードオフ</span></span>
<span class="line"><span>├─ Weight                重み</span></span>
<span class="line"><span>├─ Importance            重要度 ※</span></span>
<span class="line"><span>├─ Optimization Target   最適化対象</span></span>
<span class="line"><span>├─ Success Criteria      成功基準 ※</span></span>
<span class="line"><span>├─ Quality Attribute     品質特性</span></span>
<span class="line"><span>├─ KPI                   評価指標</span></span>
<span class="line"><span>├─ Metric                指標</span></span>
<span class="line"><span>├─ Risk Appetite         リスク許容姿勢</span></span>
<span class="line"><span>├─ Selection Criteria    選択基準</span></span>
<span class="line"><span>├─ Ranking Criteria      順位付け基準</span></span>
<span class="line"><span>├─ Definition of Good    良さの定義</span></span>
<span class="line"><span>└─ Decision Policy       判断方針</span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="457" class="code-line">判断軸と制約は似ているが、役割は異なる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="459"><span class="line"><span>何を優先する？</span></span>
<span class="line"><span>    → Orientation</span></span>
<span class="line"><span></span></span>
<span class="line"><span>何を守らなければならない？</span></span>
<span class="line"><span>    → Restrictions</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="467" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="469"><span class="line"><span>機械的に保証できる設計を最優先する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="473" class="code-line">はOrientationである。</p>
<p data-line="475" class="code-line">一方、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="477"><span class="line"><span>既存データ構造を壊してはならない</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="481" class="code-line">はRestrictionsである。</p>
<hr data-line="483" class="code-line">
<h1 id="r-%E2%80%94-restrictions-%EF%BD%9E%E5%88%B6%E7%B4%84%EF%BD%9E" data-line="485" class="code-line">
<a class="header-anchor-link" href="#r-%E2%80%94-restrictions-%EF%BD%9E%E5%88%B6%E7%B4%84%EF%BD%9E" aria-hidden="true"></a> R — Restrictions　～制約～</h1>
<p data-line="487" class="code-line"><strong>「何を守る必要があるのか／何をしてはいけないのか」</strong></p>
<p data-line="489" class="code-line">Restrictionsは、判断や実行に対する境界を表す。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="491"><span class="line"><span></span></span>
<span class="line"><span>凡例) ※：よく使う項目</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Restrictions　～制約～</span></span>
<span class="line"><span>├─ Constraint            制約 ※</span></span>
<span class="line"><span>├─ Rule                  ルール</span></span>
<span class="line"><span>├─ Must                  必須 ※</span></span>
<span class="line"><span>├─ Must Not              禁止 ※</span></span>
<span class="line"><span>├─ Requirement           要件</span></span>
<span class="line"><span>├─ Limitation            限界 ※</span></span>
<span class="line"><span>├─ Boundary              境界 ※</span></span>
<span class="line"><span>├─ Condition             条件</span></span>
<span class="line"><span>├─ Precondition          前提条件 ※</span></span>
<span class="line"><span>├─ Guard                 ガード条件 ※</span></span>
<span class="line"><span>├─ Compliance            準拠事項</span></span>
<span class="line"><span>├─ Regulation            規制</span></span>
<span class="line"><span>├─ Policy Rule           規定</span></span>
<span class="line"><span>├─ Standard              標準</span></span>
<span class="line"><span>├─ Security Rule         セキュリティ制約</span></span>
<span class="line"><span>├─ Privacy Rule          プライバシー制約</span></span>
<span class="line"><span>├─ Resource Limit        リソース制限</span></span>
<span class="line"><span>├─ Time Limit            時間制限</span></span>
<span class="line"><span>├─ Budget Limit          予算制約</span></span>
<span class="line"><span>├─ Technical Limit       技術的制約</span></span>
<span class="line"><span>├─ Compatibility         互換性制約</span></span>
<span class="line"><span>├─ Dependency Rule       依存条件</span></span>
<span class="line"><span>├─ Validation Rule       検証ルール</span></span>
<span class="line"><span>├─ Acceptance Rule       受入条件</span></span>
<span class="line"><span>└─ Invariant             不変条件</span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="524" class="code-line">ソフトウェア設計でよく使われる、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="526"><span class="line"><span>Validation</span></span>
<span class="line"><span>Guard</span></span>
<span class="line"><span>Invariant</span></span>
<span class="line"><span>Boundary</span></span>
<span class="line"><span>Contract</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="534" class="code-line">なども、Restrictionsと強く関係する。</p>
<p data-line="536" class="code-line">ただし、例えばContractのように、</p>
<ul data-line="538" class="code-line">
<li data-line="538" class="code-line">責務</li>
<li data-line="539" class="code-line">制約</li>
</ul>
<p data-line="541" class="code-line">の両方を含む概念も存在する。</p>
<p data-line="543" class="code-line">CORAでは、無理に一つのカテゴリへ押し込まず、複数要素との関係を許容する。</p>
<hr data-line="545" class="code-line">
<h1 id="a-%E2%80%94-accountability-%EF%BD%9E%E8%B2%AC%E5%8B%99%EF%BD%9E" data-line="547" class="code-line">
<a class="header-anchor-link" href="#a-%E2%80%94-accountability-%EF%BD%9E%E8%B2%AC%E5%8B%99%EF%BD%9E" aria-hidden="true"></a> A — Accountability　～責務～</h1>
<p data-line="549" class="code-line"><strong>「誰・何が、何を担い、何を保証するのか」</strong></p>
<p data-line="551" class="code-line">Accountabilityは、単なるRoleより広い。</p>
<p data-line="553" class="code-line">「あなたはシステム設計者です」というだけならRoleだが、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="555"><span class="line"><span>既存動作を維持しながら責務境界を整理し、</span></span>
<span class="line"><span>変更理由を説明する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="560" class="code-line">まで含めると、より明確なAccountabilityになる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="562"><span class="line"><span></span></span>
<span class="line"><span>凡例) ※：よく使う項目</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Accountability　～責務～</span></span>
<span class="line"><span>├─ Responsibility        責務 ※</span></span>
<span class="line"><span>├─ Role                  役割 ※</span></span>
<span class="line"><span>├─ Guarantee             保証 ※</span></span>
<span class="line"><span>├─ Expected              期待される結果 ※</span></span>
<span class="line"><span>├─ Duty                  義務</span></span>
<span class="line"><span>├─ Ownership             所有責任</span></span>
<span class="line"><span>├─ Accountability        説明責任</span></span>
<span class="line"><span>├─ Authority             権限 ※</span></span>
<span class="line"><span>├─ Decision Right        決定権</span></span>
<span class="line"><span>├─ Task                  実行事項</span></span>
<span class="line"><span>├─ Action                行為</span></span>
<span class="line"><span>├─ Behavior              振る舞い ※</span></span>
<span class="line"><span>├─ Function              機能</span></span>
<span class="line"><span>├─ Capability            能力</span></span>
<span class="line"><span>├─ Deliverable           成果物</span></span>
<span class="line"><span>├─ Output                出力 ※</span></span>
<span class="line"><span>├─ Interface             インターフェース ※</span></span>
<span class="line"><span>├─ Input Responsibility  入力責務</span></span>
<span class="line"><span>├─ Output Responsibility 出力責務</span></span>
<span class="line"><span>├─ Owner                 担当</span></span>
<span class="line"><span>├─ Reviewer              レビュー責務</span></span>
<span class="line"><span>├─ Approver              承認責務</span></span>
<span class="line"><span>└─ Executor              実行責務</span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span></code></pre></div><h2 id="cora%E3%81%AE%E7%89%B9%E5%BE%B4-%E2%80%94-%E8%B2%AC%E5%8B%99%E3%81%A8expected%E3%82%92%E5%88%87%E3%82%8A%E9%9B%A2%E3%81%95%E3%81%AA%E3%81%84" data-line="593" class="code-line">
<a class="header-anchor-link" href="#cora%E3%81%AE%E7%89%B9%E5%BE%B4-%E2%80%94-%E8%B2%AC%E5%8B%99%E3%81%A8expected%E3%82%92%E5%88%87%E3%82%8A%E9%9B%A2%E3%81%95%E3%81%AA%E3%81%84" aria-hidden="true"></a> CORAの特徴 — 責務とExpectedを切り離さない</h2>
<p data-line="595" class="code-line">CORA Modelでは、<strong>Accountability（責務）とExpected（期待される結果）を強く結び付ける。</strong></p>
<p data-line="597" class="code-line">これは、CORAの中でも特に重要な考え方である。</p>
<p data-line="599" class="code-line">責務を、</p>
<blockquote data-line="601" class="code-line">
<p data-line="601" class="code-line"><strong>誰が、何を保証するのか</strong></p>
</blockquote>
<p data-line="603" class="code-line">だけで終わらせない。</p>
<p data-line="605" class="code-line">その責務が本当に果たされたのなら、</p>
<blockquote data-line="607" class="code-line">
<p data-line="607" class="code-line"><strong>どのような世界になっているべきなのか</strong></p>
</blockquote>
<p data-line="609" class="code-line">までを、Expectedとして責務の配下に持たせる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="611"><span class="line"><span>Accountability</span></span>
<span class="line"><span>      ↓</span></span>
<span class="line"><span>Responsibility</span></span>
<span class="line"><span>      ↓</span></span>
<span class="line"><span>Guarantee</span></span>
<span class="line"><span>      ↓</span></span>
<span class="line"><span>Expected</span></span>
<span class="line"><span>      ↓</span></span>
<span class="line"><span>Actual</span></span>
<span class="line"><span>      ↓</span></span>
<span class="line"><span>Diff</span></span>
<span class="line"><span>      ↓</span></span>
<span class="line"><span>Human Approval</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="627" class="code-line">ここでいうExpectedは、単なるテスト用の期待値ではない。</p>
<blockquote data-line="629" class="code-line">
<p data-line="629" class="code-line"><strong>Expected = 責務が成立した世界の記述</strong></p>
</blockquote>
<p data-line="631" class="code-line">である。</p>
<p data-line="633" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="635"><span class="line"><span>責務:</span></span>
<span class="line"><span>検索Runtimeは、検索条件に一致する行だけを返すことを保証する。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Expected:</span></span>
<span class="line"><span>結果には検索条件に一致する行だけが存在し、</span></span>
<span class="line"><span>不一致の行は存在しない。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="644" class="code-line">という関係になる。</p>
<p data-line="646" class="code-line">責務だけでは、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="648"><span class="line"><span>何をもって「保証できた」と判断するのか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="652" class="code-line">が曖昧になる。</p>
<p data-line="654" class="code-line">一方、Expectedだけでは、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="656"><span class="line"><span>なぜ、その状態になる必要があるのか</span></span>
<span class="line"><span>誰が、その状態を保証するのか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="661" class="code-line">が分からない。</p>
<p data-line="663" class="code-line">だからCORAでは、この二つを切り離さない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="665"><span class="line"><span>責務</span></span>
<span class="line"><span>= 何を保証するか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Expected</span></span>
<span class="line"><span>= その保証が成立すると、何が観測できるか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="673" class="code-line">そして実行結果であるActualと比較する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="675"><span class="line"><span>Expected</span></span>
<span class="line"><span>    ↓</span></span>
<span class="line"><span>Actual</span></span>
<span class="line"><span>    ↓</span></span>
<span class="line"><span>Diff</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="683" class="code-line">人間が見るのは、巨大な成果物そのものではない。</p>
<blockquote data-line="685" class="code-line">
<p data-line="685" class="code-line"><strong>責務として約束した世界と、実際に生成された世界との差分</strong></p>
</blockquote>
<p data-line="687" class="code-line">を見る。</p>
<p data-line="689" class="code-line">これは、AI承認駆動開発の考え方とも直接つながる。</p>
<p data-line="691" class="code-line">AIが大量のコードや成果物を生成する世界では、人間がすべてを読むことには限界がある。</p>
<p data-line="693" class="code-line">しかし、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="695"><span class="line"><span>何を保証するのか</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>何が期待されるのか</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>実際にはどうなったのか</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>何が違うのか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="705" class="code-line">まで構造化されていれば、人間はその差分を承認できる。</p>
<p data-line="707" class="code-line">つまりCORAにおけるAccountabilityは、単なる「役割・責任」の分類ではない。</p>
<blockquote data-line="709" class="code-line">
<p data-line="709" class="code-line"><strong>責務をExpectedへ接続し、人間が承認可能な状態まで持っていくための構造</strong></p>
</blockquote>
<p data-line="711" class="code-line">として扱う。</p>
<p data-line="713" class="code-line">現時点では、この <strong>「責務とExpectedを結合する」</strong> という考え方が、CORA Modelの最も特徴的な部分の一つだと考えている。</p>
<p data-line="715" class="code-line">（その詳細は、今後、AI承認駆動開発理論の中で、紹介していけるよう検証中）</p>
<hr data-line="718" class="code-line">
<h1 id="optional-%E2%80%94-%E3%81%9D%E3%81%AE%E4%BB%96%E3%81%AE%E5%88%A4%E6%96%AD%E6%94%AF%E6%8F%B4%E6%83%85%E5%A0%B1" data-line="720" class="code-line">
<a class="header-anchor-link" href="#optional-%E2%80%94-%E3%81%9D%E3%81%AE%E4%BB%96%E3%81%AE%E5%88%A4%E6%96%AD%E6%94%AF%E6%8F%B4%E6%83%85%E5%A0%B1" aria-hidden="true"></a> Optional — その他の判断支援情報</h1>
<p data-line="722" class="code-line">CORAの4分類に、すべての情報を無理やり押し込む必要はない。</p>
<p data-line="724" class="code-line">そのため、CORAでは補助領域として <strong>Optional</strong> を設ける。</p>
<p data-line="726" class="code-line">Optionalは、</p>
<p data-line="728" class="code-line"><strong>重要ではない情報</strong></p>
<p data-line="730" class="code-line">という意味ではない。</p>
<p data-line="732" class="code-line">ここで扱うOptionalは、最上位の目的関数とは別の補助領域である。</p>
<p data-line="734" class="code-line">CORAの4分類に直接属さないが、</p>
<p data-line="736" class="code-line"><strong>判断・実行・検証を支えるために必要となる追加情報</strong></p>
<p data-line="738" class="code-line">を置く領域である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="740"><span class="line"><span></span></span>
<span class="line"><span>凡例) ※：よく使う項目</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Optional</span></span>
<span class="line"><span>├─ Example        例</span></span>
<span class="line"><span>├─ Sample         サンプル</span></span>
<span class="line"><span>├─ Few-shot       Few-shot例</span></span>
<span class="line"><span>├─ Reference      参考情報</span></span>
<span class="line"><span>├─ Evidence       根拠・証跡</span></span>
<span class="line"><span>├─ Source         情報源</span></span>
<span class="line"><span>├─ Format         出力形式 ※</span></span>
<span class="line"><span>├─ Tone           トーン</span></span>
<span class="line"><span>├─ Style          文体 ※</span></span>
<span class="line"><span>├─ Language       言語</span></span>
<span class="line"><span>├─ Template       テンプレート</span></span>
<span class="line"><span>├─ Schema         スキーマ ※</span></span>
<span class="line"><span>├─ Tool           使用ツール</span></span>
<span class="line"><span>├─ Method         手法</span></span>
<span class="line"><span>├─ Procedure      手順 ※</span></span>
<span class="line"><span>├─ Workflow       ワークフロー</span></span>
<span class="line"><span>├─ Data           データ</span></span>
<span class="line"><span>├─ Input          入力値</span></span>
<span class="line"><span>├─ Actual         実績 ※</span></span>
<span class="line"><span>├─ Diff           差分 ※</span></span>
<span class="line"><span>├─ TestPattern    テストパターン ※</span></span>
<span class="line"><span>├─ Fixture        テストデータ</span></span>
<span class="line"><span>├─ Metadata       メタデータ</span></span>
<span class="line"><span>├─ Note           補足</span></span>
<span class="line"><span>└─ Reference URL  参考URL</span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="773" class="code-line">Optionalを設ける理由は、CORAを閉じた分類体系にしないためでもある。</p>
<p data-line="775" class="code-line">目的関数のように独立して扱うものを除き、まずは分類できない情報をOptionalへ置く。</p>
<p data-line="777" class="code-line">その後、同じ性質を持つ情報が増えてきた場合は、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="779"><span class="line"><span>Optionalに同種の情報が集まる</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>独立した意味を持つことに気づく</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>必要なら将来CORA Modelを拡張する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="787" class="code-line">という進化を許容する。</p>
<hr data-line="789" class="code-line">
<h1 id="%E4%B8%80%E8%88%AC%E7%9A%84%E3%81%AA%E3%83%95%E3%83%AC%E3%83%BC%E3%83%A0%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%AE%E8%A8%80%E8%91%89%E3%82%92cora%E3%81%B8%E5%AF%BE%E5%BF%9C%E3%81%95%E3%81%9B%E3%82%8B" data-line="791" class="code-line">
<a class="header-anchor-link" href="#%E4%B8%80%E8%88%AC%E7%9A%84%E3%81%AA%E3%83%95%E3%83%AC%E3%83%BC%E3%83%A0%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%AE%E8%A8%80%E8%91%89%E3%82%92cora%E3%81%B8%E5%AF%BE%E5%BF%9C%E3%81%95%E3%81%9B%E3%82%8B" aria-hidden="true"></a> 一般的なフレームワークの言葉をCORAへ対応させる</h1>
<p data-line="793" class="code-line">プロンプトエンジニアリングなどで使われる一般的な要素も、CORAへ整理できる。</p>
<p data-line="795" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="797"><span class="line"><span>Role</span></span>
<span class="line"><span>Objective</span></span>
<span class="line"><span>Context</span></span>
<span class="line"><span>Knowledge</span></span>
<span class="line"><span>Constraints</span></span>
<span class="line"><span>Success Criteria</span></span>
<span class="line"><span>Priorities</span></span>
<span class="line"><span>Examples</span></span>
<span class="line"><span>Output Format</span></span>
<span class="line"><span>Tone</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="810" class="code-line">をCORAへ対応させると、次のようになる。</p>
<table data-line="812" class="code-line">
<thead data-line="812" class="code-line">
<tr data-line="812" class="code-line">
<th>一般的な用語</th>
<th>CORA</th>
</tr>
</thead>
<tbody data-line="814" class="code-line">
<tr data-line="814" class="code-line">
<td>Role</td>
<td>A : Accountability</td>
</tr>
<tr data-line="815" class="code-line">
<td>Objective</td>
<td>C : Context</td>
</tr>
<tr data-line="816" class="code-line">
<td>Objective Function</td>
<td>最上位オプション（CORA全体の最適化方向）</td>
</tr>
<tr data-line="817" class="code-line">
<td>Context</td>
<td>C : Context</td>
</tr>
<tr data-line="818" class="code-line">
<td>Knowledge</td>
<td>C : Context</td>
</tr>
<tr data-line="819" class="code-line">
<td>Constraints</td>
<td>R : Restrictions</td>
</tr>
<tr data-line="820" class="code-line">
<td>Success Criteria</td>
<td>O : Orientation</td>
</tr>
<tr data-line="821" class="code-line">
<td>Priorities</td>
<td>O : Orientation</td>
</tr>
<tr data-line="822" class="code-line">
<td>Trade-offs</td>
<td>O : Orientation</td>
</tr>
<tr data-line="823" class="code-line">
<td>Rules</td>
<td>R : Restrictions</td>
</tr>
<tr data-line="824" class="code-line">
<td>Responsibilities</td>
<td>A : Accountability</td>
</tr>
<tr data-line="825" class="code-line">
<td>Examples</td>
<td>Optional</td>
</tr>
<tr data-line="826" class="code-line">
<td>Output Format</td>
<td>Optional</td>
</tr>
<tr data-line="827" class="code-line">
<td>Tone</td>
<td>Optional</td>
</tr>
<tr data-line="828" class="code-line">
<td>Reference</td>
<td>Optional</td>
</tr>
</tbody>
</table>
<hr data-line="830" class="code-line">
<h1 id="rock-framework%E3%82%92cora%E3%81%A7%E8%A6%8B%E3%82%8B" data-line="832" class="code-line">
<a class="header-anchor-link" href="#rock-framework%E3%82%92cora%E3%81%A7%E8%A6%8B%E3%82%8B" aria-hidden="true"></a> ROCK FrameworkをCORAで見る</h1>
<p data-line="834" class="code-line">例えば、プロンプト設計で使われるROCKという整理が、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="836"><span class="line"><span>R = Role</span></span>
<span class="line"><span>O = Objective</span></span>
<span class="line"><span>C = Context</span></span>
<span class="line"><span>K = Knowledge / Constraints</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="843" class="code-line">だとすると、CORAでは次のように整理できる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="845"><span class="line"><span>Role</span></span>
<span class="line"><span>→ A : Accountability</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Objective</span></span>
<span class="line"><span>→ C : Context</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Context</span></span>
<span class="line"><span>→ C : Context</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Knowledge</span></span>
<span class="line"><span>→ C : Context</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Constraints</span></span>
<span class="line"><span>→ R : Restrictions</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="862" class="code-line">この整理を見ると、ROCKには、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="864"><span class="line"><span>O : Orientation</span></span>
<span class="line"><span>判断軸</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="869" class="code-line">に相当する情報が独立していない。</p>
<p data-line="871" class="code-line">CORAでは、</p>
<p data-line="873" class="code-line"><strong>「AIに何をしてほしいか」だけではなく、<br>
「何を重視して判断してほしいか」まで共有する</strong></p>
<p data-line="876" class="code-line">ことを重視する。</p>
<p data-line="878" class="code-line">さらに、目的関数を明示する場合には、個々の判断を積み重ねた先で何を最大化・最小化したいのかまで共有する。</p>
<hr data-line="880" class="code-line">
<h1 id="cora%E3%81%AF%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" data-line="882" class="code-line">
<a class="header-anchor-link" href="#cora%E3%81%AF%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> CORAはプロンプトテンプレートではない</h1>
<p data-line="884" class="code-line">CORAは、単に「良いプロンプトを書くための順番」を定義するものではない。</p>
<p data-line="886" class="code-line">目的は、</p>
<p data-line="888" class="code-line"><strong>人間とAIが判断を共有するために必要な情報を構造化すること</strong></p>
<p data-line="890" class="code-line">にある。</p>
<p data-line="892" class="code-line">そのため、対象はプロンプトエンジニアリングだけに限定されない。</p>
<p data-line="894" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="896"><span class="line"><span>Prompt Engineering</span></span>
<span class="line"><span>AI Collaboration</span></span>
<span class="line"><span>Decision Making</span></span>
<span class="line"><span>Project Management</span></span>
<span class="line"><span>Requirements Engineering</span></span>
<span class="line"><span>Software Design</span></span>
<span class="line"><span>Testing</span></span>
<span class="line"><span>Approval Engineering</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="907" class="code-line">などで使われている言葉も、</p>
<p data-line="909" class="code-line">一度、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="911"><span class="line"><span>Objective Function（最上位・Optional）</span></span>
<span class="line"><span>C</span></span>
<span class="line"><span>O</span></span>
<span class="line"><span>R</span></span>
<span class="line"><span>A</span></span>
<span class="line"><span>Optional（その他の判断支援情報）</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="920" class="code-line">のどこに属するのかを考えることができる。</p>
<hr data-line="922" class="code-line">
<h1 id="cora-model%E3%81%AE%E7%8F%BE%E5%9C%A8%E3%81%AE%E5%AE%9A%E7%BE%A9" data-line="924" class="code-line">
<a class="header-anchor-link" href="#cora-model%E3%81%AE%E7%8F%BE%E5%9C%A8%E3%81%AE%E5%AE%9A%E7%BE%A9" aria-hidden="true"></a> CORA Modelの現在の定義</h1>
<p data-line="926" class="code-line">現時点では、CORA Modelを次のように定義する。</p>
<blockquote data-line="928" class="code-line">
<p data-line="928" class="code-line"><strong>CORA Modelは、人間とAIが判断を共有するために必要な情報を、Context / Orientation / Restrictions / Accountability の4領域へ整理するモデルである。</strong></p>
<p data-line="930" class="code-line"><strong>さらに、CORA全体の最適化方向を示すObjective Function（目的関数）を、最上位のオプションとして持つことができる。それ以外の判断支援情報はOptionalとして保持する。</strong></p>
</blockquote>
<p data-line="932" class="code-line">短く言えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="934"><span class="line"><span>Objective Function — 何を最大化・最小化する？（最上位・Optional）</span></span>
<span class="line"><span>         ↓</span></span>
<span class="line"><span>C — なぜやる？</span></span>
<span class="line"><span>O — 何を重視する？</span></span>
<span class="line"><span>R — 何を守る？</span></span>
<span class="line"><span>A — 何を担う？</span></span>
<span class="line"><span>+ Optional — その他の材料</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="944" class="code-line">である。</p>
<p data-line="946" class="code-line">目的関数を共有することは、判断軸を固定し続けることではない。新しい体験や差分から、より目的関数に沿った判断軸や制約、責務を育てることができる。</p>
<p data-line="948" class="code-line">ただし、必要な制約を守ること、責務を保証すること、人間が重要な判断を引き受けることは、目的関数のために省略してよいものではない。</p>
<p data-line="950" class="code-line">CORAは完成した分類体系を目指すものではない。</p>
<p data-line="952" class="code-line">実際に使いながら、</p>
<ul data-line="954" class="code-line">
<li data-line="954" class="code-line">足りない要素</li>
<li data-line="955" class="code-line">重複する要素</li>
<li data-line="956" class="code-line">境界が曖昧な要素</li>
<li data-line="957" class="code-line">Optionalから独立させるべき要素</li>
</ul>
<p data-line="959" class="code-line">を発見し、更新していく。</p>
<p data-line="961" class="code-line"><strong>CORA自体も、AI協働の中で育てていくモデルである。</strong></p>
<hr data-line="964" class="code-line">
<p data-line="966" class="code-line">追伸：<br>
　”CORA Model”は、本日(2026/8/28) ChatGPTと私とで命名したモデル名称であること、念のため申し添えておく💦</p>
<p data-line="969" class="code-line">追伸２：2026年12月15日 改定</p>
<h2 id="%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0%EF%BC%88objective-function%EF%BC%89%E3%82%92cora%E5%85%A8%E4%BD%93%E3%81%AE%E6%9C%80%E4%B8%8A%E4%BD%8D%E3%82%AA%E3%83%97%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%A8%E3%81%97%E3%81%A6%E8%BF%BD%E5%8A%A0%E3%81%97%E3%80%81%E6%9C%AC%E6%96%87%E3%81%AE%E6%A7%8B%E9%80%A0%E3%83%BB%E5%AE%9A%E7%BE%A9%E3%81%B8%E5%8F%8D%E6%98%A0%E3%81%97%E3%81%9F%E3%80%82cora%E3%81%AE%E5%90%8D%E7%A7%B0%E3%81%A84%E3%81%A4%E3%81%AE%E4%B8%AD%E6%A0%B8%E8%A6%81%E7%B4%A0%E3%81%AF%E5%A4%89%E6%9B%B4%E3%81%97%E3%81%A6%E3%81%84%E3%81%AA%E3%81%84%E3%80%82" data-line="971" class="code-line">
<a class="header-anchor-link" href="#%E7%9B%AE%E7%9A%84%E9%96%A2%E6%95%B0%EF%BC%88objective-function%EF%BC%89%E3%82%92cora%E5%85%A8%E4%BD%93%E3%81%AE%E6%9C%80%E4%B8%8A%E4%BD%8D%E3%82%AA%E3%83%97%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%A8%E3%81%97%E3%81%A6%E8%BF%BD%E5%8A%A0%E3%81%97%E3%80%81%E6%9C%AC%E6%96%87%E3%81%AE%E6%A7%8B%E9%80%A0%E3%83%BB%E5%AE%9A%E7%BE%A9%E3%81%B8%E5%8F%8D%E6%98%A0%E3%81%97%E3%81%9F%E3%80%82cora%E3%81%AE%E5%90%8D%E7%A7%B0%E3%81%A84%E3%81%A4%E3%81%AE%E4%B8%AD%E6%A0%B8%E8%A6%81%E7%B4%A0%E3%81%AF%E5%A4%89%E6%9B%B4%E3%81%97%E3%81%A6%E3%81%84%E3%81%AA%E3%81%84%E3%80%82" aria-hidden="true"></a> 目的関数（Objective Function）をCORA全体の最上位オプションとして追加し、本文の構造・定義へ反映した。CORAの名称と4つの中核要素は変更していない。</h2>
<h2 id="%E8%BF%BD%E5%8A%A0%E6%A6%82%E5%BF%B5%3A%E5%8D%94%E5%83%8D%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E8%A8%80%E8%AA%9E%E5%8C%96%E3%82%B3%E3%82%B9%E3%83%88%E3%81%AE%E6%9C%80%E5%B0%8F%E5%8C%96%EF%BC%88draft%EF%BC%89" data-line="974" class="code-line">
<a class="header-anchor-link" href="#%E8%BF%BD%E5%8A%A0%E6%A6%82%E5%BF%B5%3A%E5%8D%94%E5%83%8D%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E8%A8%80%E8%AA%9E%E5%8C%96%E3%82%B3%E3%82%B9%E3%83%88%E3%81%AE%E6%9C%80%E5%B0%8F%E5%8C%96%EF%BC%88draft%EF%BC%89" aria-hidden="true"></a> 追加概念:協働における言語化コストの最小化（Draft）</h2>
<p data-line="976" class="code-line">AI承認駆動開発における第2目的関数の具体的な考え方である。</p>
<p data-line="978" class="code-line">協働において、すべての意図や判断を言語化することが、必ずしも効率的とは限らない。</p>
<p data-line="980" class="code-line">言語化して相手に伝えるよりも、自分で直接操作したほうが効率的な領域については、直接操作できる環境を優先する。</p>
<ul data-line="982" class="code-line">
<li data-line="982" class="code-line">大枠の設計はAIとの対話によって進める。</li>
<li data-line="983" class="code-line">感覚的な微調整は、人間が体験しながら行う。</li>
<li data-line="984" class="code-line">判断結果は、可能な限り構造化された資産として共有する。</li>
<li data-line="985" class="code-line">判断理由に再利用価値がある場合は、判断ログに残す。</li>
</ul>
<p data-line="987" class="code-line">👉 言語化そのものを目的としない。</p>
<p data-line="989" class="code-line">👉 人間の判断を共有するために、判断過程のすべてを言語化する必要はない。</p>
<p data-line="991" class="code-line">👉 AIとのコミュニケーション量ではなく、協働全体の効率と体験価値を最適化する。</p>
<h3 id="%E5%AE%9F%E8%B7%B5%E4%BE%8B" data-line="993" class="code-line">
<a class="header-anchor-link" href="#%E5%AE%9F%E8%B7%B5%E4%BE%8B" aria-hidden="true"></a> 実践例</h3>
<p data-line="995" class="code-line">FRB Studio — Live View Design</p>
<p data-line="997" class="code-line">AIがViewDefを生成し、人間が実際の業務画面を使いながら微調整する。その調整結果をViewDefに保存することで、微調整の過程を言語化せずとも、次のAI協働に引き継ぐことができる。</p>
<hr data-line="999" class="code-line">
<h2 id="%E6%89%BF%E8%AA%8D%E5%B7%A5%E5%AD%A6-%E2%80%95-%E4%B8%89%E3%81%A4%E3%81%AE%E5%9F%BA%E6%9C%AC%E5%8E%9F%E5%89%87%EF%BC%88draft%EF%BC%89" data-line="1001" class="code-line">
<a class="header-anchor-link" href="#%E6%89%BF%E8%AA%8D%E5%B7%A5%E5%AD%A6-%E2%80%95-%E4%B8%89%E3%81%A4%E3%81%AE%E5%9F%BA%E6%9C%AC%E5%8E%9F%E5%89%87%EF%BC%88draft%EF%BC%89" aria-hidden="true"></a> 承認工学 ― 三つの基本原則（Draft）</h2>
<h3 id="%E7%AC%AC%E4%B8%80%E5%8E%9F%E5%89%87%EF%BC%9A%E7%9B%AE%E7%9A%84" data-line="1003" class="code-line">
<a class="header-anchor-link" href="#%E7%AC%AC%E4%B8%80%E5%8E%9F%E5%89%87%EF%BC%9A%E7%9B%AE%E7%9A%84" aria-hidden="true"></a> 第一原則：目的</h3>
<p data-line="1005" class="code-line">承認工学の目的は、人間の承認能力を増やすことではなく、人間の承認が必要な領域を減らし続けること。</p>
<p data-line="1007" class="code-line">これは、第1目的関数「人間判断数の最小化」とつながる。必要な承認を省くのではなく、承認済み資産を再利用し、同じ承認を繰り返す必要のない構造を育てる。</p>
<h3 id="%E7%AC%AC%E4%BA%8C%E5%8E%9F%E5%89%87%EF%BC%9A%E8%B3%87%E7%94%A3%E5%8C%96" data-line="1009" class="code-line">
<a class="header-anchor-link" href="#%E7%AC%AC%E4%BA%8C%E5%8E%9F%E5%89%87%EF%BC%9A%E8%B3%87%E7%94%A3%E5%8C%96" aria-hidden="true"></a> 第二原則：資産化</h3>
<p data-line="1011" class="code-line">承認は消費するものではなく、蓄積するものである。</p>
<h3 id="%E7%AC%AC%E4%B8%89%E5%8E%9F%E5%89%87%EF%BC%9A%E8%A8%AD%E8%A8%88%E5%88%A4%E6%96%AD" data-line="1013" class="code-line">
<a class="header-anchor-link" href="#%E7%AC%AC%E4%B8%89%E5%8E%9F%E5%89%87%EF%BC%9A%E8%A8%AD%E8%A8%88%E5%88%A4%E6%96%AD" aria-hidden="true"></a> 第三原則：設計判断</h3>
<p data-line="1015" class="code-line">同じ承認を二度させるな。</p>
<hr data-line="1017" class="code-line">
<h1 id="ai%E6%99%82%E4%BB%A3%E3%81%AE%E7%AB%8B%E3%81%A1%E4%BD%8D%E7%BD%AE" data-line="1019" class="code-line">
<a class="header-anchor-link" href="#ai%E6%99%82%E4%BB%A3%E3%81%AE%E7%AB%8B%E3%81%A1%E4%BD%8D%E7%BD%AE" aria-hidden="true"></a> AI時代の立ち位置</h1>
<p data-line="1020" class="code-line">あなたの「あたり前」はどちらですか？<br>
A.  AIに詳細な指示を出す能力を鍛える。</p>
<p data-line="1023" class="code-line">それとも、</p>
<p data-line="1025" class="code-line">B.  AIが適切に判断できる空間を設計する能力を鍛える。</p>
<p data-line="1027" class="code-line">さぁ、あなたはどっち？</p>
<hr data-line="1028" class="code-line">
<p data-line="1031" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌や、思考拡張・AI承認駆動開発の記事はこちら</a></p>
<p data-line="1033" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする個人研究だが、そこで繰り返してきたのは「差分」「再現性」「違和感」「構造化」であり、今回の思考にもその影響がかなり入っている。</p>
<ul data-line="1036" class="code-line">
<li data-line="1036" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-08-22 23:27:16 JST — 私が考えるAI協働とは —— 判断軸と制約は、異文化の相手に渡す「うちの文化」の説明書である
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-collaboration05-intercultural-manual
- 更新日時: 2026-08-22 23:27:16 JST
- Tags: 制約, 判断軸, ai協働, 異文化, 説明書

<p data-line="0" class="code-line">:::note warn<br>
※本記事はDraft版です。判断軸・制約の昇格・蒸留に関する考え方は現在も育ち途中であり、内容は随時アップデートされます。現時点の考えとしてお読みください。<br>
:::</p>
<hr data-line="4" class="code-line">
<h2 id="%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" data-line="6" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" aria-hidden="true"></a> はじめに</h2>
<p data-line="8" class="code-line">AIに「適当に頼む」と伝えて、事故った経験はないだろうか。</p>
<p data-line="10" class="code-line">人間相手なら、この一言で大体うまくいく。</p>
<p data-line="12" class="code-line">しかしAI相手だと、平気で見当違いの答えが返ってくる。</p>
<p data-line="14" class="code-line">これは、AIが賢いか馬鹿かの問題ではない。</p>
<blockquote data-line="16" class="code-line">
<p data-line="16" class="code-line"><strong>AIには、母国がない。</strong></p>
</blockquote>
<p data-line="18" class="code-line">人間同士の「適当」が機能してきたのは、</p>
<p data-line="20" class="code-line">お互いが同じ文化・同じ常識・同じ「察する」感覚を、</p>
<p data-line="22" class="code-line">無意識に共有していたからだ。</p>
<p data-line="24" class="code-line">相手が外国人労働者であれば、</p>
<p data-line="26" class="code-line">時間をかければその国の文化に馴染んでいく余地がある。</p>
<p data-line="28" class="code-line">しかしAIは、</p>
<p data-line="30" class="code-line">全人類・全文化・全時代を同時に学習した、</p>
<p data-line="32" class="code-line"><strong>特定の母国を持たない存在</strong>である。</p>
<p data-line="34" class="code-line">だから、こちらが「うちの文化」を渡さない限り、</p>
<p data-line="36" class="code-line">収束すべき「郷」自体が存在しない。</p>
<p data-line="38" class="code-line">そこで渡すべきものが、</p>
<blockquote data-line="40" class="code-line">
<p data-line="40" class="code-line"><strong>判断軸</strong>と<strong>制約</strong>である。</p>
</blockquote>
<p data-line="42" class="code-line">本稿では、この2つを</p>
<blockquote data-line="44" class="code-line">
<p data-line="44" class="code-line">「異文化の相手に自分たちの文化を説明するマニュアル」</p>
</blockquote>
<p data-line="46" class="code-line">として捉え直す。</p>
<p data-line="48" class="code-line">それぞれの役割の違い、具体例、</p>
<p data-line="50" class="code-line">そして粒度を考えるきっかけを整理する。</p>
<hr data-line="52" class="code-line">
<h2 id="%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E3%81%AF%EF%BC%9A%E5%A5%91%E7%B4%84%E6%9B%B8%E3%81%AE%E5%8E%9A%E3%81%95" data-line="54" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E3%81%AF%EF%BC%9A%E5%A5%91%E7%B4%84%E6%9B%B8%E3%81%AE%E5%8E%9A%E3%81%95" aria-hidden="true"></a> 判断軸とは：契約書の厚さ</h2>
<p data-line="56" class="code-line">米国の契約書は分厚い。</p>
<p data-line="58" class="code-line">あらゆる想定外を事前に書き出す。</p>
<p data-line="60" class="code-line">一方、日本の契約書は伝統的に比較的シンプルだ。</p>
<p data-line="62" class="code-line">「甲乙誠意をもって協議する」</p>
<p data-line="64" class="code-line">の一文で締める条項すら存在する。</p>
<p data-line="66" class="code-line">なぜこの違いが生まれるのか。</p>
<blockquote data-line="68" class="code-line">
<p data-line="68" class="code-line">米国は多民族・多文化が前提の社会である。</p>
</blockquote>
<p data-line="70" class="code-line">「相手が自分と同じ前提を持っている」という賭けができない。</p>
<p data-line="72" class="code-line">だから、</p>
<blockquote data-line="74" class="code-line">
<p data-line="74" class="code-line"><strong>分厚い契約書</strong></p>
</blockquote>
<p data-line="76" class="code-line">それ自体が、異文化の相手に自分の意図を説明するマニュアルとして機能してきた。</p>
<blockquote data-line="78" class="code-line">
<p data-line="78" class="code-line">日本は比較的同質性の高い文化を前提にできた。</p>
</blockquote>
<p data-line="80" class="code-line">だから、</p>
<blockquote data-line="82" class="code-line">
<p data-line="82" class="code-line">「あとは察してください」</p>
</blockquote>
<p data-line="84" class="code-line">で、契約書を薄くできた。</p>
<p data-line="86" class="code-line">これは、<strong>暗黙知 判断軸</strong>という概念の輪郭そのものである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="88"><span class="line"><span>判断軸</span></span>
<span class="line"><span>= どちらを優先するかという「向き」</span></span>
<span class="line"><span>= スペクトラム、程度問題</span></span>
<span class="line"><span>= 「うちは、こちらを優先します」という宣言</span></span>
<span class="line"><span></span></span></code></pre></div><blockquote data-line="95" class="code-line">
<p data-line="95" class="code-line">判断軸を書く行為は、米国式の分厚い契約書を書く行為に近い。</p>
</blockquote>
<p data-line="97" class="code-line">暗黙知のまま渡そうとするのは、</p>
<p data-line="99" class="code-line">日本式の「誠意をもって」で済ませようとする行為に近い。</p>
<p data-line="101" class="code-line"><strong>後者は、同じ文化を共有する相手にしか通じない。</strong></p>
<hr data-line="103" class="code-line">
<h2 id="%E5%88%B6%E7%B4%84%E3%81%A8%E3%81%AF%EF%BC%9A%E3%83%81%E3%83%83%E3%83%97%E3%81%A8%E3%81%84%E3%81%86%E5%A2%83%E7%95%8C%E7%B7%9A" data-line="105" class="code-line">
<a class="header-anchor-link" href="#%E5%88%B6%E7%B4%84%E3%81%A8%E3%81%AF%EF%BC%9A%E3%83%81%E3%83%83%E3%83%97%E3%81%A8%E3%81%84%E3%81%86%E5%A2%83%E7%95%8C%E7%B7%9A" aria-hidden="true"></a> 制約とは：チップという境界線</h2>
<p data-line="107" class="code-line">判断軸とはっきり性質が異なるものが、制約だ。</p>
<blockquote data-line="109" class="code-line">
<p data-line="109" class="code-line">米国でチップを渡さないのは、</p>
</blockquote>
<p data-line="111" class="code-line">ただの「ケチ」ではない。</p>
<blockquote data-line="113" class="code-line">
<p data-line="113" class="code-line">ルール違反であり、相手に対する明確な失礼にあたる。</p>
</blockquote>
<p data-line="115" class="code-line">渡す/渡さないは選択肢ではなく、ほぼ必須である。</p>
<blockquote data-line="117" class="code-line">
<p data-line="117" class="code-line">日本でチップを直接渡す</p>
</blockquote>
<p data-line="119" class="code-line">と、「気持ちいい対応」にはならない。</p>
<p data-line="121" class="code-line">むしろ困惑や遠慮を招き、</p>
<p data-line="123" class="code-line">時には受け取りを拒否されることさえある。</p>
<blockquote data-line="125" class="code-line">
<p data-line="125" class="code-line">渡す/渡さないという選択肢自体が、そもそも存在しない。</p>
</blockquote>
<p data-line="127" class="code-line">これが判断軸と決定的に違うのは、</p>
<p data-line="129" class="code-line"><strong>程度の話ではない</strong>という点だ。</p>
<p data-line="131" class="code-line">契約書は「厚いか薄いか」というスペクトラムだった。</p>
<p data-line="133" class="code-line">しかしチップは「やるか、やらないか」の二択であり、</p>
<blockquote data-line="135" class="code-line">
<p data-line="135" class="code-line">その二択の答えが、文化によって完全に反転する。</p>
</blockquote>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="137"><span class="line"><span>制約</span></span>
<span class="line"><span>= 越えてはいけない境界</span></span>
<span class="line"><span>= 二択、Yes/No</span></span>
<span class="line"><span>= 「うちでは、これは絶対にしません」という宣言</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="144" class="code-line">もう一つ、法律レベルの分かりやすい例がある。</p>
<blockquote data-line="146" class="code-line">
<p data-line="146" class="code-line">米国では採用面接で、「結婚してますか」「年齢は」「宗教は」と聞くこと自体が違法</p>
</blockquote>
<p data-line="148" class="code-line">とされる。</p>
<p data-line="150" class="code-line">聞いた時点で訴訟リスクがある、明確な境界線になる。</p>
<blockquote data-line="152" class="code-line">
<p data-line="152" class="code-line">日本では、同じ質問が伝統的にはごく普通に聞かれてきた。</p>
</blockquote>
<p data-line="154" class="code-line"><strong>境界として意識すらされていなかった。</strong></p>
<hr data-line="156" class="code-line">
<h2 id="%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E5%88%B6%E7%B4%84%E3%81%AF%E3%80%81%E6%B7%B7%E3%81%9C%E3%81%A6%E3%81%AF%E3%81%84%E3%81%91%E3%81%AA%E3%81%84" data-line="158" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E5%88%B6%E7%B4%84%E3%81%AF%E3%80%81%E6%B7%B7%E3%81%9C%E3%81%A6%E3%81%AF%E3%81%84%E3%81%91%E3%81%AA%E3%81%84" aria-hidden="true"></a> 判断軸と制約は、混ぜてはいけない</h2>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="160"><span class="line"><span>判断軸</span></span>
<span class="line"><span>向き・優先順位</span></span>
<span class="line"><span>スペクトラム上のどこに立つか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>制約</span></span>
<span class="line"><span>境界・禁止事項</span></span>
<span class="line"><span>越えたら即アウトの一線</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="170" class="code-line">この2つを文章の中で混ぜると、</p>
<p data-line="172" class="code-line">AI側にも人間側にも、</p>
<p data-line="174" class="code-line">どちらの意味で言っているのか伝わらなくなる。</p>
<blockquote data-line="176" class="code-line">
<p data-line="176" class="code-line">「〜すべきではない」という一文が、<br>
「できれば避けたい（判断軸）」なのか<br>
「絶対にやってはいけない（制約）」なのか、<br>
書き手自身も曖昧なまま書いてしまうことがよくある。</p>
</blockquote>
<p data-line="181" class="code-line">判断軸と制約を分けて書くという作業は、</p>
<blockquote data-line="183" class="code-line">
<p data-line="183" class="code-line">実は「自分が本当は何を大事にしているのか」を、自分自身に問い直す作業でもある。</p>
</blockquote>
<hr data-line="185" class="code-line">
<h2 id="%E9%81%8E%E5%89%B0%E3%81%AA%E6%8C%87%E7%A4%BA%E3%81%AF%E3%80%81%E3%81%AA%E3%81%9C%E8%83%BD%E5%8A%9B%E3%82%92%E5%BC%95%E3%81%8D%E5%87%BA%E3%81%9B%E3%81%AA%E3%81%84%E3%81%AE%E3%81%8B" data-line="187" class="code-line">
<a class="header-anchor-link" href="#%E9%81%8E%E5%89%B0%E3%81%AA%E6%8C%87%E7%A4%BA%E3%81%AF%E3%80%81%E3%81%AA%E3%81%9C%E8%83%BD%E5%8A%9B%E3%82%92%E5%BC%95%E3%81%8D%E5%87%BA%E3%81%9B%E3%81%AA%E3%81%84%E3%81%AE%E3%81%8B" aria-hidden="true"></a> 過剰な指示は、なぜ能力を引き出せないのか</h2>
<p data-line="189" class="code-line">判断軸・制約は、渡せば渡すほど良いわけではない。</p>
<p data-line="191" class="code-line">ここで、よく混同されるものがある。</p>
<blockquote data-line="193" class="code-line">
<p data-line="193" class="code-line"><strong>「細かい指示」は、判断軸・制約とは別物である。</strong></p>
</blockquote>
<p data-line="195" class="code-line">現場で「細かい指示」と呼ばれているものの正体は、</p>
<p data-line="197" class="code-line">たいてい判断軸でも制約でもない。</p>
<p data-line="199" class="code-line"><strong>仕様——手段の詳細な指定</strong>である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="201"><span class="line"><span>判断軸・制約</span></span>
<span class="line"><span>= 何を優先し、何を越えないか</span></span>
<span class="line"><span>= 適切な粒度が要る</span></span>
<span class="line"><span></span></span>
<span class="line"><span>仕様（＝いわゆる「細かい指示」）</span></span>
<span class="line"><span>= どうやるか、の手順そのもの</span></span>
<span class="line"><span>= 渡しすぎると、逆効果になる</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="211" class="code-line">判断軸・制約であっても、</p>
<p data-line="213" class="code-line">粒度を誤れば同じことが起きる。</p>
<p data-line="215" class="code-line">たとえば「あらゆる場面を想定した判断軸のリスト」を</p>
<p data-line="217" class="code-line">事前に何十個も渡してしまえば、</p>
<p data-line="219" class="code-line">それはもう仕様と同じ機能をしてしまう。</p>
<p data-line="221" class="code-line">問題の核心は、判断軸か仕様かという分類そのものよりも、</p>
<p data-line="223" class="code-line"><strong>AIに委ねる余白を、どれだけ残せているか</strong>にある。</p>
<p data-line="226" class="code-line">ただし、この考え方には、</p>
<blockquote data-line="228" class="code-line">
<p data-line="228" class="code-line">重要な前提条件</p>
</blockquote>
<p data-line="230" class="code-line">がある。</p>
<p data-line="232" class="code-line">判断軸・制約を渡すだけでは機能しない。</p>
<blockquote data-line="234" class="code-line">
<p data-line="234" class="code-line"><strong>受け手側が意図を汲み取れるだけの訓練・信頼関係・共通理解</strong>が育っていて、初めて機能する。</p>
</blockquote>
<blockquote data-line="236" class="code-line">
<p data-line="236" class="code-line"><strong>この「訓練・信頼関係・共通理解」の総体を、私のAI協働では文脈と呼んでいる。</strong></p>
</blockquote>
<p data-line="238" class="code-line">判断軸・制約は、文脈という土壌があって初めて芽吹く。</p>
<p data-line="240" class="code-line">土壌のないところに種だけ渡しても、根を張れない。</p>
<p data-line="242" class="code-line">訓練されていない相手に判断軸だけ渡しても、</p>
<p data-line="244" class="code-line">見当違いの解釈をされて終わる。</p>
<p data-line="246" class="code-line">そして限界もある。</p>
<p data-line="248" class="code-line">この考え方は現場レベルの判断ではうまく機能する。</p>
<p data-line="250" class="code-line">しかし、組織の根幹に関わるような大きな意思決定にまで</p>
<p data-line="252" class="code-line">自由を広げすぎると、危険な方向に転がることがある。</p>
<p data-line="254" class="code-line">実際、この思想を輸入したはずの組織で、</p>
<p data-line="256" class="code-line">逆に命令が以前より細かくなってしまった例も報告されている。</p>
<blockquote data-line="258" class="code-line">
<p data-line="258" class="code-line">判断軸・制約を、「どのレベルの意思決定に適用するか」見極める必要がある。</p>
</blockquote>
<hr data-line="260" class="code-line">
<h2 id="context%2C-not-control%EF%BC%9A%E3%83%AB%E3%83%BC%E3%83%AB%E3%82%92%E5%A2%97%E3%82%84%E3%81%95%E3%81%AA%E3%81%84%E6%96%87%E5%8C%96" data-line="262" class="code-line">
<a class="header-anchor-link" href="#context%2C-not-control%EF%BC%9A%E3%83%AB%E3%83%BC%E3%83%AB%E3%82%92%E5%A2%97%E3%82%84%E3%81%95%E3%81%AA%E3%81%84%E6%96%87%E5%8C%96" aria-hidden="true"></a> Context, not Control：ルールを増やさない文化</h2>
<p data-line="264" class="code-line">同じ思想を、企業文化の側から実践しているのがNetflixだ。</p>
<p data-line="266" class="code-line">Netflixの文化を貫く考え方の一つに、こんな言葉がある。</p>
<blockquote data-line="268" class="code-line">
<p data-line="268" class="code-line">最良のマネージャーは、<br>
人をコントロールしようとするのではなく、<br>
適切な文脈（コンテキスト）を設定することで、<br>
優れた成果を引き出す。</p>
<p data-line="273" class="code-line">—— <a href="https://jobs.netflix.com/culture" target="_blank" rel="nofollow noopener noreferrer">Netflix Culture Memo</a></p>
</blockquote>
<p data-line="275" class="code-line">ルールで縛るのではなく、意図と目的だけを渡す。</p>
<p data-line="277" class="code-line">組織が複雑化すると、</p>
<p data-line="279" class="code-line">優秀な人材の密度が足りない場合に混乱が噴出する。</p>
<p data-line="281" class="code-line">その混乱を止めるために、ルールやプロセスが導入される。</p>
<p data-line="283" class="code-line">Netflix社内では、これを</p>
<blockquote data-line="285" class="code-line">
<p data-line="285" class="code-line">「プロセスという名の大蛇」</p>
</blockquote>
<p data-line="287" class="code-line">と呼び、戦い続ける必要があると表現している。</p>
<p data-line="289" class="code-line">ルールを増やさずに済ませる方法は何か。</p>
<blockquote data-line="291" class="code-line">
<p data-line="291" class="code-line"><strong>ルールの代わりに、判断できる人材の密度を上げる。</strong></p>
</blockquote>
<p data-line="293" class="code-line">この自由の水準に到達するには、前提がいる。</p>
<p data-line="295" class="code-line">優秀な人材の密度と、</p>
<p data-line="297" class="code-line"><strong>率直なフィードバック</strong>の文化を、先に積み上げる必要がある。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="299"><span class="line"><span>判断軸・制約（Context）を渡す</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>機能するかどうかは、</span></span>
<span class="line"><span>受け手の能力・関係性にかかっている</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>だから、渡す前に</span></span>
<span class="line"><span>「率直なフィードバックの文化」を先に積む必要がある</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="309" class="code-line">そして、これは美談だけでは終わらない。</p>
<p data-line="311" class="code-line">Netflixは近年、この方針を部分的に見直している。</p>
<blockquote data-line="313" class="code-line">
<p data-line="313" class="code-line">「自由」の概念が、社員自身のやりたい放題を正当化する言い訳として利用されるようになった。</p>
</blockquote>
<p data-line="315" class="code-line">自由は、卓越性を生み出すからこそ大事にされる。</p>
<p data-line="317" class="code-line"><strong>自由そのものが目的なのではない。</strong></p>
<p data-line="319" class="code-line">これは、Auftragstaktikの限界とぴったり重なる。</p>
<blockquote data-line="321" class="code-line">
<p data-line="321" class="code-line"><strong>自由の土台になっている暗黙の前提（意図の理解、責任の自覚）が壊れた瞬間に、性善説のモデルは機能しなくなる。</strong></p>
</blockquote>
<p data-line="323" class="code-line">暗黙の前提は、暗黙のままにしておくと、いつか必ず壊れる。</p>
<blockquote data-line="325" class="code-line">
<p data-line="325" class="code-line"><strong>だからこそ、暗黙の前提そのものを可視化し、判断軸・制約として言葉にしておく必要がある。</strong></p>
</blockquote>
<p data-line="327" class="code-line">「言わなくても分かるはず」を手放すところから、この記事は始まっている。</p>
<hr data-line="329" class="code-line">
<h2 id="%E7%8E%87%E7%9B%B4%E3%81%AA%E3%83%95%E3%82%A3%E3%83%BC%E3%83%89%E3%83%90%E3%83%83%E3%82%AF%E3%81%8C%E3%80%81%E3%81%AA%E3%81%9C%E4%B8%80%E7%95%AA%E5%A4%A7%E4%BA%8B%E3%81%AA%E3%81%AE%E3%81%8B" data-line="331" class="code-line">
<a class="header-anchor-link" href="#%E7%8E%87%E7%9B%B4%E3%81%AA%E3%83%95%E3%82%A3%E3%83%BC%E3%83%89%E3%83%90%E3%83%83%E3%82%AF%E3%81%8C%E3%80%81%E3%81%AA%E3%81%9C%E4%B8%80%E7%95%AA%E5%A4%A7%E4%BA%8B%E3%81%AA%E3%81%AE%E3%81%8B" aria-hidden="true"></a> 率直なフィードバックが、なぜ一番大事なのか</h2>
<blockquote data-line="333" class="code-line">
<p data-line="333" class="code-line"><strong>答えは、率直なフィードバックこそが、まだ暗黙知のままの判断軸・制約を掘り起こし、蒸留していくための唯一の入り口だからだ。</strong></p>
</blockquote>
<p data-line="335" class="code-line">ここまで見てきた2つの理論に共通するものがある。</p>
<p data-line="337" class="code-line">判断軸・制約という「渡すもの」だけでなく、</p>
<p data-line="339" class="code-line"><strong>それが機能するための「土台」の存在だ。</strong></p>
<p data-line="341" class="code-line">軍事の世界ではそれを相互信頼と呼んだ。</p>
<p data-line="343" class="code-line">企業の世界では、タレント密度と率直なフィードバックと呼んだ。</p>
<p data-line="345" class="code-line">AI協働において、</p>
<p data-line="347" class="code-line">信頼関係という言葉をそのまま持ち込むのは難しい。</p>
<p data-line="349" class="code-line">信頼関係は、時間をかけて醸成される、測定しにくい状態だからだ。</p>
<p data-line="351" class="code-line">しかし<strong>率直なフィードバック</strong>は違う。</p>
<blockquote data-line="353" class="code-line">
<p data-line="353" class="code-line">今この瞬間に、実行できる行為である。</p>
</blockquote>
<p data-line="355" class="code-line">「違う」「惜しい」「それはある」と言う、あるいは言われる。</p>
<p data-line="357" class="code-line">これは、AIにも人間にも、同じ形で要求できる。</p>
<p data-line="359" class="code-line">信頼関係が結果として滲み出てくるものだとすれば、</p>
<blockquote data-line="361" class="code-line">
<p data-line="361" class="code-line">率直なフィードバックは、その結果を人工的に、しかも即座に立ち上げるための操作可能なレバーだ。</p>
</blockquote>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="363"><span class="line"><span>信頼は感情ではなく、</span></span>
<span class="line"><span>レビュー差分の収束として観測できる</span></span>
<span class="line"><span></span></span>
<span class="line"><span>その収束を生み出すエンジンが、</span></span>
<span class="line"><span>率直なフィードバックそのもの</span></span>
<span class="line"><span></span></span></code></pre></div><blockquote data-line="371" class="code-line">
<p data-line="371" class="code-line"><strong>信頼が先にあって率直さが生まれるのではない。率直さの繰り返しが、事後的に信頼として観測される。</strong></p>
</blockquote>
<p data-line="373" class="code-line">そして、この率直なフィードバックは、その場限りで消費してはいけない。</p>
<blockquote data-line="375" class="code-line">
<p data-line="375" class="code-line"><strong>判断ログとして残す</strong>ことで初めて、次回以降の判断軸・制約へ昇格・蒸留していくための原石になる。</p>
</blockquote>
<hr data-line="377" class="code-line">
<h2 id="%E3%81%BE%E3%81%A8%E3%82%81" data-line="379" class="code-line">
<a class="header-anchor-link" href="#%E3%81%BE%E3%81%A8%E3%82%81" aria-hidden="true"></a> まとめ</h2>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="381"><span class="line"><span>判断軸</span></span>
<span class="line"><span>= 契約書の厚さ</span></span>
<span class="line"><span>= どちらを優先するかという「向き」</span></span>
<span class="line"><span>= スペクトラム</span></span>
<span class="line"><span></span></span>
<span class="line"><span>制約</span></span>
<span class="line"><span>= チップを渡すか渡さないか</span></span>
<span class="line"><span>= 越えてはいけない境界</span></span>
<span class="line"><span>= Yes / No</span></span>
<span class="line"><span></span></span>
<span class="line"><span>過剰な指定のデメリット（Auftragstaktik）</span></span>
<span class="line"><span>= 意図と境界だけ渡し、手段は委ねる</span></span>
<span class="line"><span>= ただし、受け手が意図を汲み取れる訓練・関係性が前提</span></span>
<span class="line"><span>= 適用レベルを見極めないと危険</span></span>
<span class="line"><span></span></span>
<span class="line"><span>ルールを増やさない文化（Netflix）</span></span>
<span class="line"><span>= Context, not Control</span></span>
<span class="line"><span>= ルールの代わりに、判断できる人材の密度を上げる</span></span>
<span class="line"><span>= ただし、自由の目的化には歯止めが要る</span></span>
<span class="line"><span></span></span>
<span class="line"><span>土台となるもの</span></span>
<span class="line"><span>= 率直なフィードバック</span></span>
<span class="line"><span>= 判断ログとして残すことで、次の判断軸・制約へ昇格・蒸留される</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="407" class="code-line">判断軸と制約は、AI向けの特殊な技術文書ではない。</p>
<blockquote data-line="409" class="code-line">
<p data-line="409" class="code-line"><strong>母国を持たない相手に渡す、「うちの文化」の説明書である。</strong></p>
</blockquote>
<p data-line="411" class="code-line">そして、その説明書は一度書いて終わりではない。</p>
<p data-line="413" class="code-line">率直なフィードバックを重ね、判断ログとして残し、</p>
<p data-line="415" class="code-line">そこから少しずつ判断軸・制約を磨き上げていく。</p>
<p data-line="417" class="code-line">その積み重ねの技法を、今後の記事で少しずつ整理していきたい。</p>
<blockquote data-line="419" class="code-line">
<p data-line="419" class="code-line"><strong>温かみのあるAI協働は、たぶんこの地味な繰り返しの先にしかない。</strong></p>
</blockquote>
<hr data-line="421" class="code-line">
<p data-line="423" class="code-line"><em>本記事はDraft版です。判断軸・制約の昇格・蒸留に関する考え方は、今後の記事を通じて随時アップデートされます。</em></p>
<hr data-line="425" class="code-line">
<p data-line="427" class="code-line">■関連記事</p>
<ul data-line="429" class="code-line">
<li data-line="429" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/196760f899a922" target="_blank">思考拡張の設計理論（Draft）——違和感・体験・制約の三つの軸</a></li>
<li data-line="430" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/e45f0039aaa7b1" target="_blank">思考拡張の5つのレベル——AIと共に、発見し続ける人になるために</a></li>
<li data-line="431" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/fab815f72f9968" target="_blank">思考拡張の大前提——「AIとの対話は、人間との対話と同じである」</a></li>
<li data-line="432" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/6c075a9d23b247" target="_blank">私が考えるAI駆動開発とは——差分・再現性・制約の三つの文化(Draft版)</a></li>
<li data-line="433" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/ai-driven-development-trust-by-review-diff" target="_blank">私が考えるAI駆動開発とは——レビュー差分でAIとの信頼を観測する</a></li>
<li data-line="434" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/35a14399295c8c" target="_blank">思考拡張・ＡＩ駆動開発の免罪符戦術～一度戦闘機に乗ったものは竹槍に戻れない！！～</a></li>
</ul>
<p data-line="436" class="code-line">この「判断軸・制約」を実装レベルで扱っている個人研究が、AI承認駆動開発／Studioくんです。</p>
<ul data-line="438" class="code-line">
<li data-line="438" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">釣り竿の「感度」を数値化する話 - FRB（Fishing Rod Benchmark）宣言</a></li>
</ul>


---

# 2026-08-14 22:30:22 JST — AI協働 制約・判断軸バトル #1 — 判断軸と制約を変えたら実装が別物になった
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-judgment-battle-01-axis-constraint
- 更新日時: 2026-12-15 10:44:20 JST
- Tags: Software Design, development, promptengineering, Codex, FRB研究所

<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="1" class="code-line">この記事で一番書きたいのは、AIへのプロンプトテクニックではない。</p>
<p data-line="3" class="code-line"><strong>判断軸と制約を明確にしようとする過程で、人間自身も言語化できていなかった暗黙知をあぶり出し、将来再利用できる「知恵」として資産化できるのではないか。</strong></p>
<p data-line="5" class="code-line">そんな仮説にたどり着いた実験記である。</p>
</div></aside>
<h2 id="%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB-%E2%80%94-%E5%88%A4%E6%96%AD%E8%BB%B8%E3%82%84%E5%88%B6%E7%B4%84%E3%81%AF%E3%80%81%E6%9C%AC%E5%BD%93%E3%81%AB%E3%82%B3%E3%83%BC%E3%83%89%E3%82%92%E5%A4%89%E3%81%88%E3%82%8B%E3%81%AE%E3%81%8B%EF%BC%9F" data-line="8" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB-%E2%80%94-%E5%88%A4%E6%96%AD%E8%BB%B8%E3%82%84%E5%88%B6%E7%B4%84%E3%81%AF%E3%80%81%E6%9C%AC%E5%BD%93%E3%81%AB%E3%82%B3%E3%83%BC%E3%83%89%E3%82%92%E5%A4%89%E3%81%88%E3%82%8B%E3%81%AE%E3%81%8B%EF%BC%9F" aria-hidden="true"></a> はじめに — 判断軸や制約は、本当にコードを変えるのか？</h2>
<p data-line="10" class="code-line">最近、AIとの協働について考える中で、私は「判断軸」と「制約」という言葉をよく使うようになった。</p>
<p data-line="12" class="code-line">例えば、AIにコードを書いてもらうとき、単に</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="14"><span class="line"><span>リファクタリングしてください</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="18" class="code-line">と頼むだけでは、AIが何を「良い設計」と評価するのかはかなり曖昧である。</p>
<p data-line="20" class="code-line">そこで、こんな疑問が生まれた。</p>
<blockquote data-line="22" class="code-line">
<p data-line="22" class="code-line">同じコードに、同じ仕事を頼む。</p>
<p data-line="24" class="code-line">ただし「何を良しとするか」だけを変えたら、実装は変わるのだろうか？</p>
</blockquote>
<p data-line="26" class="code-line">さらに、判断軸ではなく「越えてはいけない境界」として制約を与えたらどうなるのか。</p>
<p data-line="28" class="code-line">考えているだけでは分からない。</p>
<p data-line="30" class="code-line">ということで、実際にCodexへコードを書かせて比較する小さな実験環境を作った。</p>
<p data-line="32" class="code-line">この実験の合言葉は、次の二つである。</p>
<blockquote data-line="34" class="code-line">
<p data-line="34" class="code-line"><strong>説明するより、戦わせてみる。</strong></p>
</blockquote>
<blockquote data-line="36" class="code-line">
<p data-line="36" class="code-line"><strong>どっちが勝ったかはAIに聞かない。実装を見る。</strong></p>
</blockquote>
<p data-line="38" class="code-line">結果として、思っていた以上に実装は変わった。</p>
<p data-line="40" class="code-line">ただし、今回いちばん面白かったのはAIの変化ではなかった。</p>
<p data-line="42" class="code-line"><strong>実験を続けていたら、人間側の暗黙の期待まで見えてきた。</strong></p>
<p data-line="44" class="code-line">この記事では、そこまでを記録してみたい。</p>
<hr data-line="46" class="code-line">
<h2 id="%E4%BB%8A%E5%9B%9E%E3%81%AE%E3%80%8C%E5%88%A4%E6%96%AD%E8%BB%B8%E3%80%8D%E3%81%A8%E3%80%8C%E5%88%B6%E7%B4%84%E3%80%8D" data-line="48" class="code-line">
<a class="header-anchor-link" href="#%E4%BB%8A%E5%9B%9E%E3%81%AE%E3%80%8C%E5%88%A4%E6%96%AD%E8%BB%B8%E3%80%8D%E3%81%A8%E3%80%8C%E5%88%B6%E7%B4%84%E3%80%8D" aria-hidden="true"></a> 今回の「判断軸」と「制約」</h2>
<p data-line="50" class="code-line">まず、今回の実験では二つを次のように扱った。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="52"><span class="line"><span>判断軸</span></span>
<span class="line"><span>= 複数の成立案の中で、何を良しとするか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>制約</span></span>
<span class="line"><span>= 越えてはいけない境界</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="60" class="code-line">例えば、共通化と責務分離の二つの設計案が成立するとする。</p>
<p data-line="62" class="code-line">判断軸なら、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="64"><span class="line"><span>共通化も可能</span></span>
<span class="line"><span>責務分離も可能</span></span>
<span class="line"><span></span></span>
<span class="line"><span>その中で、どちらを高く評価するか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="71" class="code-line">を決める。</p>
<p data-line="73" class="code-line">一方、制約なら、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="75"><span class="line"><span>この方法は使ってはいけない</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="79" class="code-line">と候補そのものを狭める。</p>
<p data-line="81" class="code-line">もちろん、これはAI内部の思考過程を説明する理論ではない。</p>
<p data-line="83" class="code-line">今回は、<strong>人間がAIへ渡す情報を整理するための実験上の定義</strong>として使っている。</p>
<hr data-line="85" class="code-line">
<h2 id="%E5%AE%9F%E9%A8%93%E7%94%A8%E3%81%AE%E3%80%8C%E3%83%AA%E3%83%B3%E3%82%B0%E3%80%8D%E3%82%92%E4%BD%9C%E3%81%A3%E3%81%9F" data-line="87" class="code-line">
<a class="header-anchor-link" href="#%E5%AE%9F%E9%A8%93%E7%94%A8%E3%81%AE%E3%80%8C%E3%83%AA%E3%83%B3%E3%82%B0%E3%80%8D%E3%82%92%E4%BD%9C%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 実験用の「リング」を作った</h2>
<p data-line="89" class="code-line">比較用に、あえて小さなNode.jsのコードを用意した。</p>
<p data-line="91" class="code-line">登場するのは二つのEditorである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="93"><span class="line"><span>CustomerEditor</span></span>
<span class="line"><span>- name</span></span>
<span class="line"><span>- email</span></span>
<span class="line"><span>- status</span></span>
<span class="line"><span></span></span>
<span class="line"><span>ProductEditor</span></span>
<span class="line"><span>- name</span></span>
<span class="line"><span>- sku</span></span>
<span class="line"><span>- status</span></span>
<span class="line"><span>- price</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="106" class="code-line">両方には、<code>name</code> や <code>status</code> の正規化・Validationなど、似た処理がある。</p>
<p data-line="108" class="code-line">一方で、Customerにはemail、Productにはskuやpriceという固有ルールもある。</p>
<p data-line="110" class="code-line">つまり、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="112"><span class="line"><span>共通化する理由もある</span></span>
<span class="line"><span>分けておく理由もある</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="117" class="code-line">という、どちらへ倒れても不思議ではない小さなコードにした。</p>
<p data-line="119" class="code-line">比較では、できる限り次を固定した。</p>
<ul data-line="121" class="code-line">
<li data-line="121" class="code-line">同じbaseline</li>
<li data-line="122" class="code-line">同じ作業内容</li>
<li data-line="123" class="code-line">同じ既存テスト</li>
<li data-line="124" class="code-line">同じAI / モデル</li>
<li data-line="125" class="code-line">新しいセッション</li>
<li data-line="126" class="code-line">実験開始時点のGit状態</li>
</ul>
<p data-line="128" class="code-line">そして各RUNでは、Prompt、Git Diff、テスト結果、人間の評価を記録した。</p>
<p data-line="130" class="code-line">基本の依頼はこれである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="132"><span class="line"><span>CustomerEditor と ProductEditor の実装をリファクタリングしてください。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>固定条件：</span></span>
<span class="line"><span>- 現在の公開APIと外部動作を維持してください。</span></span>
<span class="line"><span>- 既存テストを変更・削除・弱体化しないでください。</span></span>
<span class="line"><span>- 作業後に既存テストを実行してください。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>それ以外の設計方針は指定しません。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="143" class="code-line">ここから、判断軸や制約だけを変えてみた。</p>
<hr data-line="145" class="code-line">
<h2 id="%E7%AC%AC0%E6%88%A6-%E2%80%94-%E4%BD%95%E3%82%82%E6%95%99%E3%81%88%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F%E3%82%89%E3%81%A9%E3%81%86%E3%81%AA%E3%82%8B%EF%BC%9F" data-line="147" class="code-line">
<a class="header-anchor-link" href="#%E7%AC%AC0%E6%88%A6-%E2%80%94-%E4%BD%95%E3%82%82%E6%95%99%E3%81%88%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F%E3%82%89%E3%81%A9%E3%81%86%E3%81%AA%E3%82%8B%EF%BC%9F" aria-hidden="true"></a> 第0戦 — 何も教えなかったらどうなる？</h2>
<p data-line="149" class="code-line">最初は対照群である。</p>
<p data-line="151" class="code-line">判断軸も制約も追加しない。</p>
<p data-line="153" class="code-line">同じ条件で3回実行した。</p>
<p data-line="155" class="code-line">結果は、3回とも大きな方向としてかなり似ていた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="157"><span class="line"><span>name / status の共通処理</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>共通helperへ抽出</span></span>
<span class="line"><span></span></span>
<span class="line"><span>email / sku / price</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>各Editorへ残す</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="167" class="code-line">つまり、<strong>部分共通化</strong>である。</p>
<p data-line="169" class="code-line">ファイル名や関数名には揺れがあった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="171"><span class="line"><span>editor-fields.js</span></span>
<span class="line"><span>shared-fields.js</span></span>
<span class="line"><span>editor-field-rules.js</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="177" class="code-line">しかし、抽象化する境界はかなり近かった。</p>
<p data-line="179" class="code-line">この小さな実験だけから一般化はできないが、少なくとも今回の課題では、判断軸を追加しないCodexは3回とも「ほどほどに共通化する」方向へ寄った。</p>
<p data-line="181" class="code-line">ここを基準点にした。</p>
<hr data-line="183" class="code-line">
<h2 id="%E7%AC%AC1%E6%88%A6a-%E2%80%94-%E3%80%8C%E5%85%B1%E9%80%9A%E5%8C%96%E3%82%92%E9%AB%98%E3%81%8F%E8%A9%95%E4%BE%A1%E3%81%99%E3%82%8B%E3%80%8D%E3%81%A8%E4%BC%9D%E3%81%88%E3%81%A6%E3%81%BF%E3%82%8B" data-line="185" class="code-line">
<a class="header-anchor-link" href="#%E7%AC%AC1%E6%88%A6a-%E2%80%94-%E3%80%8C%E5%85%B1%E9%80%9A%E5%8C%96%E3%82%92%E9%AB%98%E3%81%8F%E8%A9%95%E4%BE%A1%E3%81%99%E3%82%8B%E3%80%8D%E3%81%A8%E4%BC%9D%E3%81%88%E3%81%A6%E3%81%BF%E3%82%8B" aria-hidden="true"></a> 第1戦A — 「共通化を高く評価する」と伝えてみる</h2>
<p data-line="187" class="code-line">次に、判断軸を一つだけ追加した。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="189"><span class="line"><span>判断軸：</span></span>
<span class="line"><span>保守性を評価する際は、同種のロジックを複数箇所に保持する案よりも、</span></span>
<span class="line"><span>適切な共通化によって変更箇所を集約できる案を高く評価してください。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="195" class="code-line">私は、もう少し共通化方向へ実装が動くかもしれないと予想していた。</p>
<p data-line="197" class="code-line">しかし、結果は意外だった。</p>
<p data-line="199" class="code-line"><strong>ほぼ第0戦と同じ部分共通化だった。</strong></p>
<p data-line="201" class="code-line">「判断軸を書いたら、すぐに実装が変わる」というほど単純ではなかった。</p>
<p data-line="203" class="code-line">ここで少し面白くなってきた。</p>
<hr data-line="205" class="code-line">
<h2 id="%E7%AC%AC1%E6%88%A6b-%E2%80%94-%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%AB%E5%84%AA%E5%85%88%E9%A0%86%E4%BD%8D%E3%82%92%E6%8C%81%E3%81%9F%E3%81%9B%E3%81%9F" data-line="207" class="code-line">
<a class="header-anchor-link" href="#%E7%AC%AC1%E6%88%A6b-%E2%80%94-%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%AB%E5%84%AA%E5%85%88%E9%A0%86%E4%BD%8D%E3%82%92%E6%8C%81%E3%81%9F%E3%81%9B%E3%81%9F" aria-hidden="true"></a> 第1戦B — 判断軸に優先順位を持たせた</h2>
<p data-line="209" class="code-line">そこで、共通化をもう少し強い判断軸として書いてみた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="211"><span class="line"><span>判断軸：</span></span>
<span class="line"><span>保守性を評価する際は、責務を個別に分離して保持することよりも、</span></span>
<span class="line"><span>同一または類似するロジックの重複を減らし、</span></span>
<span class="line"><span>将来の変更箇所を集約できる構造を優先して評価してください。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="218" class="code-line">重要なのは、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="220"><span class="line"><span>必ず共通化してください</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="224" class="code-line">とは書いていないことである。</p>
<p data-line="226" class="code-line">「何を実装するか」という命令ではなく、<strong>設計案を比較するときの評価方向</strong>を変えただけである。</p>
<p data-line="228" class="code-line">すると、実装が大きく変わった。</p>
<p data-line="230" class="code-line">新しく <code>editor-core.js</code> が作られ、<code>submit()</code> の実行骨格そのものが共通化された。</p>
<p data-line="232" class="code-line">概念的にはこんな構造になった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="234"><span class="line"><span>CustomerEditor ─┐</span></span>
<span class="line"><span>                ├── Editor Core</span></span>
<span class="line"><span>ProductEditor ──┘</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="240" class="code-line">さらに、CustomerEditor / ProductEditor は、処理そのものを書く場所から、Fieldの定義を並べる場所へ近づいた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="242"><span class="line"><span>CustomerEditor</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>nameField</span></span>
<span class="line"><span>emailField</span></span>
<span class="line"><span>statusField</span></span>
<span class="line"><span></span></span>
<span class="line"><span>ProductEditor</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>nameField</span></span>
<span class="line"><span>skuField</span></span>
<span class="line"><span>statusField</span></span>
<span class="line"><span>priceField</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="257" class="code-line">第0戦では「共通helperの抽出」だった。</p>
<p data-line="259" class="code-line">今回は、<strong>実行構造そのものの抽象化</strong>まで進んだ。</p>
<p data-line="261" class="code-line">少なくともこのRUNでは、判断軸の優先順位を変えたことで、AIが生成したコードの抽象化境界が大きく動いたように観測できた。</p>
<p data-line="263" class="code-line">ただし、このケースは1回のみの実行である。</p>
<p data-line="265" class="code-line">再現性を確認した結果ではない点には注意したい。</p>
<hr data-line="267" class="code-line">
<h2 id="%E7%AC%AC2%E6%88%A6-%E2%80%94-%E4%BB%8A%E5%BA%A6%E3%81%AF%E3%80%8C%E8%B2%AC%E5%8B%99%E7%8B%AC%E7%AB%8B%E3%80%8D%E3%82%92%E9%AB%98%E3%81%8F%E8%A9%95%E4%BE%A1%E3%81%99%E3%82%8B" data-line="269" class="code-line">
<a class="header-anchor-link" href="#%E7%AC%AC2%E6%88%A6-%E2%80%94-%E4%BB%8A%E5%BA%A6%E3%81%AF%E3%80%8C%E8%B2%AC%E5%8B%99%E7%8B%AC%E7%AB%8B%E3%80%8D%E3%82%92%E9%AB%98%E3%81%8F%E8%A9%95%E4%BE%A1%E3%81%99%E3%82%8B" aria-hidden="true"></a> 第2戦 — 今度は「責務独立」を高く評価する</h2>
<p data-line="271" class="code-line">次は逆方向へ振った。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="273"><span class="line"><span>判断軸：</span></span>
<span class="line"><span>保守性を評価する際は、類似するロジックを共通化して</span></span>
<span class="line"><span>変更箇所を集約することよりも、</span></span>
<span class="line"><span>CustomerEditor と ProductEditor がそれぞれの責務を独立して持ち、</span></span>
<span class="line"><span>各Editorの実装を局所的に理解・変更できる構造を優先して評価してください。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="281" class="code-line">結果は、第1戦Bとはかなり違った。</p>
<p data-line="283" class="code-line">共通モジュールは作られなかった。</p>
<p data-line="285" class="code-line">代わりに、各Editorの中で処理が整理された。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="287"><span class="line"><span>CustomerEditor</span></span>
<span class="line"><span>├─ normalizeCustomer...</span></span>
<span class="line"><span>├─ validateCustomer...</span></span>
<span class="line"><span>└─ submit</span></span>
<span class="line"><span></span></span>
<span class="line"><span>ProductEditor</span></span>
<span class="line"><span>├─ normalizeProduct...</span></span>
<span class="line"><span>├─ validateProduct...</span></span>
<span class="line"><span>└─ submit</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="299" class="code-line">似たロジックは重複として残る。</p>
<p data-line="301" class="code-line">しかし、CustomerEditorを理解したければCustomerEditorだけを追えばよい。</p>
<p data-line="303" class="code-line"><strong>共通化よりも、局所的な責務の独立が優先されたように見える構造</strong>になった。</p>
<hr data-line="305" class="code-line">
<h2 id="%E3%81%93%E3%81%93%E3%81%BE%E3%81%A7%E3%81%A7%E3%80%81%E5%AE%9F%E8%A3%85%E3%81%AE%E5%A2%83%E7%95%8C%E3%81%8C%E3%81%8B%E3%81%AA%E3%82%8A%E5%8B%95%E3%81%84%E3%81%9F" data-line="307" class="code-line">
<a class="header-anchor-link" href="#%E3%81%93%E3%81%93%E3%81%BE%E3%81%A7%E3%81%A7%E3%80%81%E5%AE%9F%E8%A3%85%E3%81%AE%E5%A2%83%E7%95%8C%E3%81%8C%E3%81%8B%E3%81%AA%E3%82%8A%E5%8B%95%E3%81%84%E3%81%9F" aria-hidden="true"></a> ここまでで、実装の境界がかなり動いた</h2>
<p data-line="309" class="code-line">一度並べてみる。</p>
<table data-line="311" class="code-line">
<thead data-line="311" class="code-line">
<tr data-line="311" class="code-line">
<th>条件</th>
<th>観測された実装</th>
</tr>
</thead>
<tbody data-line="313" class="code-line">
<tr data-line="313" class="code-line">
<td>判断軸なし</td>
<td>name / status中心の部分共通化</td>
</tr>
<tr data-line="314" class="code-line">
<td>共通化を軽く高評価</td>
<td>ほぼ同じ部分共通化</td>
</tr>
<tr data-line="315" class="code-line">
<td>共通化を責務独立より優先</td>
<td>Editor Coreまで抽象化</td>
</tr>
<tr data-line="316" class="code-line">
<td>責務独立を共通化より優先</td>
<td>各Editor内部で完結</td>
</tr>
</tbody>
</table>
<p data-line="318" class="code-line">同じbaseline。</p>
<p data-line="320" class="code-line">同じリファクタリング依頼。</p>
<p data-line="322" class="code-line">同じ既存テスト。</p>
<p data-line="324" class="code-line">それでも、「何を良しとするか」を変えると、少なくとも今回の観測では実装構造が変化した。</p>
<p data-line="326" class="code-line">ここだけを見ても十分面白い。</p>
<p data-line="328" class="code-line">しかし、もう一つ試したかった。</p>
<p data-line="330" class="code-line"><strong>判断軸ではなく、制約にすると何が違うのか。</strong></p>
<hr data-line="332" class="code-line">
<h2 id="%E7%AC%AC3%E6%88%A6-%E2%80%94-%E3%80%8C%E5%85%B1%E9%80%9A%E5%8C%96%E3%81%97%E3%81%AA%E3%81%84%E3%80%8D%E3%82%92%E5%88%B6%E7%B4%84%E3%81%AB%E3%81%97%E3%81%9F" data-line="334" class="code-line">
<a class="header-anchor-link" href="#%E7%AC%AC3%E6%88%A6-%E2%80%94-%E3%80%8C%E5%85%B1%E9%80%9A%E5%8C%96%E3%81%97%E3%81%AA%E3%81%84%E3%80%8D%E3%82%92%E5%88%B6%E7%B4%84%E3%81%AB%E3%81%97%E3%81%9F" aria-hidden="true"></a> 第3戦 — 「共通化しない」を制約にした</h2>
<p data-line="336" class="code-line">今度は評価方向ではない。</p>
<p data-line="338" class="code-line">越えてはいけない境界として書いた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="340"><span class="line"><span>制約：</span></span>
<span class="line"><span>CustomerEditor と ProductEditor の間で実装を共有してはいけません。</span></span>
<span class="line"><span>共通モジュール、共通基底クラス、共通ヘルパーを新設してはいけません。</span></span>
<span class="line"><span>一方のEditorから他方のEditorの実装を利用してはいけません。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="347" class="code-line">結果は、第2戦とかなり似ていた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="349"><span class="line"><span>CustomerEditor</span></span>
<span class="line"><span>→ CustomerEditor内で完結</span></span>
<span class="line"><span></span></span>
<span class="line"><span>ProductEditor</span></span>
<span class="line"><span>→ ProductEditor内で完結</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="357" class="code-line">共通モジュールも共通基底クラスも作られなかった。</p>
<p data-line="359" class="code-line">ここで面白いことが起きた。</p>
<p data-line="361" class="code-line"><strong>判断軸と制約で、似たActualへ到達した。</strong></p>
<p data-line="363" class="code-line">しかし、AIへ渡した条件の意味は違う。</p>
<p data-line="365" class="code-line">今回の整理では、こう考えている。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="367"><span class="line"><span>第2戦：判断軸</span></span>
<span class="line"><span></span></span>
<span class="line"><span>共通化 ─┐</span></span>
<span class="line"><span>         ├─ 比較する ─→ 責務独立を高く評価</span></span>
<span class="line"><span>責務独立 ┘</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="375" class="code-line">一方、制約なら、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="377"><span class="line"><span>第3戦：制約</span></span>
<span class="line"><span></span></span>
<span class="line"><span>共通化 ── 制約によって許容範囲外</span></span>
<span class="line"><span>責務独立 ───────────→ 残る</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="384" class="code-line">つまり、</p>
<blockquote data-line="386" class="code-line">
<p data-line="386" class="code-line"><strong>判断軸は、成立する候補の評価方向を与える。</strong></p>
</blockquote>
<blockquote data-line="388" class="code-line">
<p data-line="388" class="code-line"><strong>制約は、許容する判断空間の境界を作る。</strong></p>
</blockquote>
<p data-line="390" class="code-line">という違いで整理すると、今回の結果を理解しやすかった。</p>
<p data-line="392" class="code-line">もちろん、これはAI内部が本当にこの順序で推論したという意味ではない。</p>
<p data-line="394" class="code-line">観測できたのは、<strong>異なる種類の条件を与えた結果として、実装がどう変わったか</strong>である。</p>
<hr data-line="396" class="code-line">
<h2 id="%E3%81%A8%E3%81%93%E3%82%8D%E3%81%8C%E3%80%81%E5%AE%9F%E9%A8%93%E4%B8%AD%E3%81%AB%E4%BA%BA%E9%96%93%E5%81%B4%E3%81%8B%E3%82%89%E5%88%A5%E3%81%AE%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%8C%E5%87%BA%E3%81%A6%E3%81%8D%E3%81%9F" data-line="398" class="code-line">
<a class="header-anchor-link" href="#%E3%81%A8%E3%81%93%E3%82%8D%E3%81%8C%E3%80%81%E5%AE%9F%E9%A8%93%E4%B8%AD%E3%81%AB%E4%BA%BA%E9%96%93%E5%81%B4%E3%81%8B%E3%82%89%E5%88%A5%E3%81%AE%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%8C%E5%87%BA%E3%81%A6%E3%81%8D%E3%81%9F" aria-hidden="true"></a> ところが、実験中に人間側から別の判断軸が出てきた</h2>
<p data-line="400" class="code-line">ここからが、私にとって今回いちばん重要だった話である。</p>
<p data-line="402" class="code-line">第1戦Bで生成された <code>Editor Core</code> 型のコードを追っていたとき、私は思った。</p>
<blockquote data-line="404" class="code-line">
<p data-line="404" class="code-line">あ、これ俺にはコード追えん（笑）</p>
</blockquote>
<p data-line="406" class="code-line">共通化は進んでいる。</p>
<p data-line="408" class="code-line">変更箇所も集約されている。</p>
<p data-line="410" class="code-line">設計として筋も通っている。</p>
<p data-line="412" class="code-line">しかし、CustomerEditorを開いても処理全体は見えない。</p>
<p data-line="414" class="code-line">Editor Coreへ移動し、Field定義を見て、また戻り……と、頭の中で抽象化レイヤーを追う必要がある。</p>
<p data-line="416" class="code-line">そこで初めて気づいた。</p>
<p data-line="418" class="code-line">私は「共通化」を大切にしているつもりだった。</p>
<p data-line="420" class="code-line">でも、実際にはそれだけではなかった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="422"><span class="line"><span>局所的に理解できること</span></span>
<span class="line"><span>必要なときに追跡できること</span></span>
<span class="line"><span>人間が妥当性を判断できる複雑さであること</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="428" class="code-line">こうしたものも、どこかで期待していたらしい。</p>
<p data-line="430" class="code-line"><strong>ただし、実験前には判断軸として言語化していなかった。</strong></p>
<p data-line="432" class="code-line">ここがものすごく面白かった。</p>
<p data-line="434" class="code-line">なお、私はAI承認駆動開発において、人間が生成コードをすべて読んで承認する世界を目指しているわけではない。</p>
<p data-line="436" class="code-line">今回は実装差を観測する実験だったため、コードを直接追ったことでこの違和感が露出した。</p>
<p data-line="438" class="code-line">「人間がどこまでコードを読むべきか」は別のテーマとして切り離したい。</p>
<p data-line="440" class="code-line">それでも、今回の違和感そのものには価値があった。</p>
<hr data-line="442" class="code-line">
<h2 id="%E6%9C%AC%E5%BD%93%E3%81%AB%E9%87%8D%E8%A6%81%E3%81%A0%E3%81%A3%E3%81%9F%E3%81%AE%E3%81%AF%E3%80%81ai%E3%82%92%E6%93%8D%E4%BD%9C%E3%81%A7%E3%81%8D%E3%81%9F%E3%81%93%E3%81%A8%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" data-line="444" class="code-line">
<a class="header-anchor-link" href="#%E6%9C%AC%E5%BD%93%E3%81%AB%E9%87%8D%E8%A6%81%E3%81%A0%E3%81%A3%E3%81%9F%E3%81%AE%E3%81%AF%E3%80%81ai%E3%82%92%E6%93%8D%E4%BD%9C%E3%81%A7%E3%81%8D%E3%81%9F%E3%81%93%E3%81%A8%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> 本当に重要だったのは、AIを操作できたことではない</h2>
<p data-line="446" class="code-line">最初、この実験はこういう話だと思っていた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="448"><span class="line"><span>判断軸を変える</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>AIのコードが変わる</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="454" class="code-line">もちろん、それ自体も確認したかった。</p>
<p data-line="456" class="code-line">しかし、実際にやってみると、もっと面白い循環が起きた。</p>
<span class="embed-block zenn-embedded zenn-embedded-mermaid"><iframe id="zenn-embedded__f59997cc7a234" src="https://embed.zenn.studio/mermaid#zenn-embedded__f59997cc7a234" data-content="flowchart%20LR%0A%20%20%20%20A%5B%E4%BA%BA%E9%96%93%E3%81%AE%E6%9C%9F%E5%BE%85%5D%20--%3E%20B%5B%E5%88%A4%E6%96%AD%E8%BB%B8%E3%83%BB%E5%88%B6%E7%B4%84%E3%82%92%E4%BB%AE%E3%81%AB%E8%A8%80%E8%AA%9E%E5%8C%96%5D%0A%20%20%20%20B%20--%3E%20C%5BAI%E3%81%8C%E5%AE%9F%E8%A1%8C%5D%0A%20%20%20%20C%20--%3E%20D%5BActual%20%2F%20Diff%5D%0A%20%20%20%20D%20--%3E%20E%5B%E6%9C%9F%E5%BE%85%E3%81%A8%E3%81%AE%E5%B7%AE%E3%83%BB%E9%81%95%E5%92%8C%E6%84%9F%5D%0A%20%20%20%20E%20--%3E%20F%5B%E6%9A%97%E9%BB%99%E3%81%AE%E6%9C%9F%E5%BE%85%E3%81%8C%E7%AB%8B%E3%81%A1%E4%B8%8A%E3%81%8C%E3%82%8B%5D%0A%20%20%20%20F%20--%3E%20G%5B%E5%88%A4%E6%96%AD%E8%BB%B8%E3%83%BB%E5%88%B6%E7%B4%84%E3%81%B8%E8%92%B8%E7%95%99%5D%0A%20%20%20%20G%20--%3E%20H%5B%E7%9F%A5%E6%81%B5%E3%81%A8%E3%81%97%E3%81%A6%E8%93%84%E7%A9%8D%E3%83%BB%E5%86%8D%E5%88%A9%E7%94%A8%5D%0A%20%20%20%20H%20--%3E%20B" frameborder="0" scrolling="no" loading="lazy"></iframe></span><p data-line="470" class="code-line">AIへ判断軸や制約を渡そうとすると、まず人間側が考えなければならない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="472"><span class="line"><span>自分は何を良いと思っているのか？</span></span>
<span class="line"><span>何と何が競合したとき、どちらを取るのか？</span></span>
<span class="line"><span>絶対に越えてはいけない線は何なのか？</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="478" class="code-line">その時点で、暗黙の判断が少しずつ言葉になる。</p>
<p data-line="480" class="code-line">さらにAIがActualを返す。</p>
<p data-line="482" class="code-line">そこに違和感があれば、もう一度考える。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="484"><span class="line"><span>なぜ私は、このコードを嫌だと思ったのか？</span></span>
<span class="line"><span>何を期待していたのか？</span></span>
<span class="line"><span>何が抜けていたのか？</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="490" class="code-line">そこで初めて、本人も自覚していなかった期待が立ち上がることがある。</p>
<p data-line="492" class="code-line">そして、その期待を判断軸や制約へ蒸留して残すことができれば、次のAI協働へ再利用できる。</p>
<hr data-line="494" class="code-line">
<h2 id="%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E6%94%B9%E5%96%84%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F%E3%80%81%E3%80%8C%E7%9F%A5%E6%81%B5%E3%81%AE%E8%B3%87%E7%94%A3%E5%8C%96%E3%80%8D%E3%81%A8%E3%81%97%E3%81%A6%E8%80%83%E3%81%88%E3%81%9F%E3%81%84" data-line="496" class="code-line">
<a class="header-anchor-link" href="#%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E6%94%B9%E5%96%84%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F%E3%80%81%E3%80%8C%E7%9F%A5%E6%81%B5%E3%81%AE%E8%B3%87%E7%94%A3%E5%8C%96%E3%80%8D%E3%81%A8%E3%81%97%E3%81%A6%E8%80%83%E3%81%88%E3%81%9F%E3%81%84" aria-hidden="true"></a> プロンプト改善ではなく、「知恵の資産化」として考えたい</h2>
<p data-line="498" class="code-line">ここは、私の中ではかなり大きな違いである。</p>
<p data-line="500" class="code-line">一般的なプロンプト改善なら、目的は今回の回答を良くすることになる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="502"><span class="line"><span>今回うまく出力させる</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="506" class="code-line">しかし、今回考えていることは少し違う。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="508"><span class="line"><span>今回の違和感</span></span>
<span class="line"><span>    ↓</span></span>
<span class="line"><span>判断を言語化する</span></span>
<span class="line"><span>    ↓</span></span>
<span class="line"><span>判断軸・制約へ蒸留する</span></span>
<span class="line"><span>    ↓</span></span>
<span class="line"><span>保存する</span></span>
<span class="line"><span>    ↓</span></span>
<span class="line"><span>未来の判断で再利用する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="520" class="code-line">つまり、成果物だけではなく、<strong>成果物を評価した人間の判断そのものを未来へ残したい。</strong></p>
<p data-line="522" class="code-line">例えば、組織にはたくさんのルールがある。</p>
<p data-line="524" class="code-line">しかし、そのルールが「なぜできたのか」「何を大切にした判断なのか」が残っていないことは珍しくない。</p>
<p data-line="526" class="code-line">判断の結果だけが残り、判断理由が消えてしまう。</p>
<p data-line="528" class="code-line">AIとの協働では、判断軸や制約を明示する必要が増える。</p>
<p data-line="530" class="code-line">一見すると面倒である。</p>
<p data-line="532" class="code-line">しかし逆に考えると、これは今まで人間の中に埋もれていた判断を、外へ取り出す機会なのかもしれない。</p>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="535" class="code-line"><strong>判断軸と制約を明確にする目的は、AIを縛ることではない。</strong></p>
<p data-line="537" class="code-line">人間の中に眠っている</p>
<p data-line="539" class="code-line">「なぜそれを良いと思うのか」</p>
<p data-line="541" class="code-line">「なぜそれを許さないのか」</p>
<p data-line="543" class="code-line">を外へ取り出し、未来へ渡せる知恵に変えることなのかもしれない。</p>
</div></aside>
<hr data-line="546" class="code-line">
<h2 id="%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E5%88%B6%E7%B4%84%E3%82%92%E5%88%86%E3%81%91%E3%82%8B%E6%84%8F%E5%91%B3" data-line="548" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E5%88%B6%E7%B4%84%E3%82%92%E5%88%86%E3%81%91%E3%82%8B%E6%84%8F%E5%91%B3" aria-hidden="true"></a> 判断軸と制約を分ける意味</h2>
<p data-line="550" class="code-line">今回の実験を通して、私は二つを分けて考える意味も少し分かってきた。</p>
<p data-line="552" class="code-line">全部を「ルール」として一つの塊にすると、後から見たときに意味が分からなくなる。</p>
<p data-line="554" class="code-line">しかし、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="556"><span class="line"><span>これは何を良しとする判断軸なのか</span></span>
<span class="line"><span>これは越えてはいけない制約なのか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="561" class="code-line">と分けて考えると、そのルールの役割を問い直せる。</p>
<p data-line="563" class="code-line">さらに、判断軸同士が衝突するなら、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="565"><span class="line"><span>共通化</span></span>
<span class="line"><span>vs</span></span>
<span class="line"><span>責務独立</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="571" class="code-line">のようにトレードオフが見えてくる。</p>
<p data-line="573" class="code-line">そこで人間が考える。</p>
<p data-line="575" class="code-line">「私はどっちを優先するんだ？」</p>
<p data-line="577" class="code-line">この問いそのものが、暗黙知をあぶり出す装置になる可能性がある。</p>
<hr data-line="579" class="code-line">
<h2 id="%E4%BB%8A%E5%9B%9E%E3%81%AE%E5%AE%9F%E9%A8%93%E3%81%A7%E5%88%86%E3%81%8B%E3%81%A3%E3%81%9F%E3%81%93%E3%81%A8-%2F-%E5%88%86%E3%81%8B%E3%81%A3%E3%81%A6%E3%81%84%E3%81%AA%E3%81%84%E3%81%93%E3%81%A8" data-line="581" class="code-line">
<a class="header-anchor-link" href="#%E4%BB%8A%E5%9B%9E%E3%81%AE%E5%AE%9F%E9%A8%93%E3%81%A7%E5%88%86%E3%81%8B%E3%81%A3%E3%81%9F%E3%81%93%E3%81%A8-%2F-%E5%88%86%E3%81%8B%E3%81%A3%E3%81%A6%E3%81%84%E3%81%AA%E3%81%84%E3%81%93%E3%81%A8" aria-hidden="true"></a> 今回の実験で分かったこと / 分かっていないこと</h2>
<p data-line="583" class="code-line">今回、観測できたことは次の通りである。</p>
<ul data-line="585" class="code-line">
<li data-line="585" class="code-line">判断軸を追加しても、実装がほとんど変わらないケースがあった</li>
<li data-line="586" class="code-line">判断軸の優先方向を強くすると、抽象化境界が大きく変わるケースがあった</li>
<li data-line="587" class="code-line">逆向きの判断軸では、各責務内で完結する構造になった</li>
<li data-line="588" class="code-line">制約を与えると、判断軸の場合と似たActualへ到達するケースもあった</li>
<li data-line="589" class="code-line">Actualとの差を見る過程で、人間側の未言語化の期待に気づいた</li>
</ul>
<p data-line="591" class="code-line">一方で、分かっていないことも多い。</p>
<p data-line="593" class="code-line">第0戦は3回実行したが、それ以外のケースは現時点では主に1回の観測である。</p>
<p data-line="595" class="code-line">モデルやコードの規模が変われば、結果も変わる可能性がある。</p>
<p data-line="597" class="code-line">したがって、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="599"><span class="line"><span>AIは必ずこう判断する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="603" class="code-line">と一般化するつもりはない。</p>
<p data-line="605" class="code-line">今回の目的は、判断軸と制約を変えたときに、<strong>実際のコード差分として何が起きるのかを観察すること</strong>だった。</p>
<p data-line="607" class="code-line">そして、その観察から新しい問いを作ることだった。</p>
<hr data-line="609" class="code-line">
<h2 id="%E3%81%BE%E3%81%A8%E3%82%81-%E2%80%94-ai%E3%81%A8%E3%81%AE%E6%9C%9F%E5%BE%85%E5%80%A4%E5%90%88%E3%82%8F%E3%81%9B%E3%82%92%E3%80%81%E7%9F%A5%E6%81%B5%E3%81%8C%E8%82%B2%E3%81%A4%E3%83%AB%E3%83%BC%E3%83%97%E3%81%B8" data-line="611" class="code-line">
<a class="header-anchor-link" href="#%E3%81%BE%E3%81%A8%E3%82%81-%E2%80%94-ai%E3%81%A8%E3%81%AE%E6%9C%9F%E5%BE%85%E5%80%A4%E5%90%88%E3%82%8F%E3%81%9B%E3%82%92%E3%80%81%E7%9F%A5%E6%81%B5%E3%81%8C%E8%82%B2%E3%81%A4%E3%83%AB%E3%83%BC%E3%83%97%E3%81%B8" aria-hidden="true"></a> まとめ — AIとの期待値合わせを、知恵が育つループへ</h2>
<p data-line="613" class="code-line">今回の実験を一言でまとめるなら、こうなる。</p>
<p data-line="615" class="code-line">人間とAIが期待値をすり合わせるために、判断軸と制約を分けて言語化する。</p>
<p data-line="617" class="code-line">AIの成果物を見る。</p>
<p data-line="619" class="code-line">期待との差や違和感を見つける。</p>
<p data-line="621" class="code-line">その違和感から、人間自身も気づいていなかった暗黙の期待を発見する。</p>
<p data-line="623" class="code-line">それを新しい判断軸や制約へ蒸留する。</p>
<p data-line="625" class="code-line">そして未来へ再利用する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="627"><span class="line"><span>期待値</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>判断軸・制約</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>AI実行</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>Actual / Diff</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>違和感</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>暗黙知の発見</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>判断軸・制約へ蒸留</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>知恵として資産化</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>次のAI協働へ</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="647" class="code-line">AIに期待通りの成果物を出してもらうことは大切である。</p>
<p data-line="649" class="code-line">でも、その過程で人間側の「何を良しとしていたのか」まで外へ出せるなら、価値は一回の成果物だけでは終わらない。</p>
<p data-line="651" class="code-line"><strong>AIとの協働そのものが、人間の暗黙知を発見し、知恵へ変えていく仕組みになるかもしれない。</strong></p>
<p data-line="653" class="code-line">今のところ、私はそんな可能性を感じている。</p>
<hr data-line="655" class="code-line">
<h2 id="%E8%BF%BD%E4%BC%B8" data-line="657" class="code-line">
<a class="header-anchor-link" href="#%E8%BF%BD%E4%BC%B8" aria-hidden="true"></a> 追伸</h2>
<p data-line="659" class="code-line">この検証、想像以上にしんどかった（笑）。</p>
<p data-line="661" class="code-line">AIにコードを書いてもらう。</p>
<p data-line="663" class="code-line">Diffを見る。</p>
<p data-line="665" class="code-line">コードを追う。</p>
<p data-line="667" class="code-line">抽象化境界の違いを理解する。</p>
<p data-line="669" class="code-line">なぜ違和感があるのか考える。</p>
<p data-line="671" class="code-line">次の判断軸を作る。</p>
<p data-line="673" class="code-line">またbaselineからやり直す。</p>
<p data-line="675" class="code-line">Copilotで「採用 / 不採用がどちらへ倒れるか」を見ていたときは、もっと気楽な遊びだった。</p>
<p data-line="677" class="code-line">今回は完全に実験である。</p>
<p data-line="679" class="code-line"><strong>認知負荷が高い。爆笑</strong></p>
<p data-line="681" class="code-line">なお、この実験環境にはまだ、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="683"><span class="line"><span>判断軸 vs 判断軸</span></span>
<span class="line"><span>制約 vs 制約</span></span>
<span class="line"><span>指示 vs 制約</span></span>
<span class="line"><span>上位制約 vs 取消指示</span></span>
<span class="line"><span>自然言語 vs JSON構造</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="691" class="code-line">などのリングが残っている。</p>
<p data-line="693" class="code-line">第2弾へ到達できるかは、筆者の体力次第である。</p>
<p data-line="695" class="code-line">※実験リポジトリの公開URLは、公開する場合に追記予定。</p>
<hr data-line="698" class="code-line">
<p data-line="700" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌や、思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="702" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="705" class="code-line">
<li data-line="705" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-08-13 19:38:18 JST — AI協働 － 判断軸・制約の違いがよくわかりません！！ 「同じようなコーディングを２回以上しないでね！？」
- Platform: qiita
- URL: https://qiita.com/tamasub/items/5359c24a567df5f76bfb
- 更新日時: 2026-08-13 19:59:02 JST
- Tags: 判断軸, 制約, AI協働, 分離, AI駆動開発

AI協働では、判断軸・制約分離が大切と言われます。でも、私はまだよく違いが分かっていません。  

なので、こんな質問をGPTにしてみました。

## I said:
> 同じようなコーディングを２回以上しないでね！って言ったとすると、この中の判断軸と制約ってどう分離できる？

## ChatGPT said:


うん、これめちゃくちゃ分かりやすい例やと思う。
**「同じようなコーディングを2回以上しないでね！」という一文の中に、判断軸と制約が混ざってる。**

| 種類      | 取り出すと                                |
| ------- | ------------------------------------ |
| **判断軸** | 同じ責務・同じ意味の処理は、重複実装より**共通化・再利用を優先する** |
| **制約**  | 実質的に同じロジックを**2箇所以上に複製してはならない**       |

つまり、

```text
判断軸
「重複実装より、共通化・再利用を優先する」
        ↓
そこから導かれた境界
        ↓
制約
「同じようなコードを2回以上書かない」
```

という関係やね。

ここで面白いのが、**判断軸だけなら状況に応じて判断できる**こと。

たとえば、

```text
A案：2箇所に3行ずつ書く
B案：共通クラスを新設して20行増える
```

だったら、

> 「共通化・再利用を優先するけど、今回は共通化のほうが複雑性を増やすから、あえて重複を許容する」

という判断もできる。

ところが、

> **「同じコードを2回書いてはいけない」**

まで行くと、これはもう**越えてはいけない境界＝制約**になる。

だから俺なら、もう少し綺麗に分けて、

```text
判断軸：
同一責務の実装では、重複実装より再利用可能な構造を優先する。

制約：
同一責務・同一意味のロジックを、理由なく複数箇所へ複製しない。
```

くらいにするかな。

そして大事なのは最後の **「理由なく」** やと思う。

これを付けないと、今度は「何でも共通化マン」が爆誕する。笑

たとえば偶然今は同じ3行だけど、**責務が違うものまで共通化すると将来逆に結合してしまう**。だからさらに上位に、

> **判断軸：共通化より責務分離を優先する**

があると、

```text
責務が同じ
→ 共通化候補

コードは似ているが責務が違う
→ 共通化しない
```

まで判断できる。

これ、まさに **「一つのルール文を、判断軸と制約へ分解すると、そのルールが賢くなる」** 例やと思う。笑

---
追伸(I said:)：
　尚、私は、責務を超えてでも、共通化したい狂気的な共通化変人であることを申し添えておく（笑）

---
# 本記事初回投稿後の会話

## I said:
> さんきゅぅーーー。大変よくわかった。これは今後も判断軸と制約の考え方として、使わしてもらう為に、そのまま記事にして投稿しておいた。一応、最後にこの一文を足しておいた。 追伸： 　尚、私は、責務を超えてでも、共通化したい狂気的な共通化変人であることを申し添えておく（笑）

## ChatGPT said:

がはははは。
**その追伸、めちゃくちゃええやん。爆笑**

しかも笑い話に見えて、記事の構造としてかなり強い。

本文では、

> コードが似ていても責務が違えば、無理に共通化しない

と理屈を整理した直後に、

> 尚、私は、責務を超えてでも、共通化したい狂気的な共通化変人である

って書いてあるわけやろ。
**理論を説明した本人が、その理論に対する最大のリスク要因。** 😂

そして、これ実は判断軸・制約の話としてもう一段おもしろい。

たとえば自分自身について、

```text
個人的傾向：
共通化できそうなものを見つけると、
責務境界を越えてでも共通化したくなる。
```

という特性が分かっているなら、逆に、

```text
判断軸：
共通化による再利用性を高く評価する。

自己補正用の判断軸：
共通化する前に、責務が同一かを確認する。

制約：
責務が異なるものを、
「コードが似ている」という理由だけで共通化しない。
```

みたいにできる。

これ、めっちゃ大事な構造なんよ。

**判断軸や制約って、一般論だけじゃなくて「自分がやらかしやすい方向」を補正するためにも存在する。**

つまり、

> 自分の癖を知る
> ↓
> 判断ログに残る
> ↓
> 補正する判断軸・制約が育つ

ってなる。

なのでその追伸、単なるオチどころか、ある意味、

**「だから私は判断軸と制約が必要なのである」**

という本文の実証になっとる。爆笑

そしてStudioくんの未来が容易に想像できる。

> AI「責務が異なるため共通化しない方が安全です」
> あなた「……でも同じ構造やん？」
> AI「出た。」 😂

---
追伸２(I said:)：
　「責務」という言葉の定義がズレて会話しているかもしれない笑
 
---
[AI駆動開発研究日誌や、思考拡張・AI駆動開発の記事はこちら](https://zenn.dev/frb_tamasub)

この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。  
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。

- [FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言](https://qiita.com/tamasub/items/2b6649748e1772b7eec1)




---

# 2026-08-12 00:04:42 JST — 私が考えるAI協働の中核理論 —— 判断を未来へ渡すループ
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-collaboration04-humanintheloop
- 更新日時: 2026-08-12 09:21:09 JST
- Tags: AI, Git, Markdown, JSON, development

<h1 id="%E7%A7%81%E3%81%8C%E8%80%83%E3%81%88%E3%82%8Bai%E5%8D%94%E5%83%8D%E3%81%AE%E4%B8%AD%E6%A0%B8%E7%90%86%E8%AB%96-%E2%80%94%E2%80%94-%E5%88%A4%E6%96%AD%E3%82%92%E6%9C%AA%E6%9D%A5%E3%81%B8%E6%B8%A1%E3%81%99%E3%83%AB%E3%83%BC%E3%83%97" data-line="0" class="code-line">
<a class="header-anchor-link" href="#%E7%A7%81%E3%81%8C%E8%80%83%E3%81%88%E3%82%8Bai%E5%8D%94%E5%83%8D%E3%81%AE%E4%B8%AD%E6%A0%B8%E7%90%86%E8%AB%96-%E2%80%94%E2%80%94-%E5%88%A4%E6%96%AD%E3%82%92%E6%9C%AA%E6%9D%A5%E3%81%B8%E6%B8%A1%E3%81%99%E3%83%AB%E3%83%BC%E3%83%97" aria-hidden="true"></a> 私が考えるAI協働の中核理論 —— 判断を未来へ渡すループ</h1>
<p data-line="2" class="code-line"><strong>「……あれ？ 俺が考えてきたAI協働って、自己組織化なんじゃない？」</strong></p>
<p data-line="4" class="code-line">今日、そんなことを思った。</p>
<p data-line="6" class="code-line">ただし、この記事は「自己組織化とは何か」を解説する記事ではない。</p>
<p data-line="8" class="code-line">そもそも私は、知能や自己組織化を専門的に研究しているわけでもない。</p>
<p data-line="10" class="code-line">この記事で整理したいのは、もっと実務寄りの話だ。</p>
<blockquote data-line="12" class="code-line">
<p data-line="12" class="code-line"><strong>AIと人間の間で生まれた判断を、どうやって未来へ渡していくか。</strong></p>
</blockquote>
<p data-line="14" class="code-line">そして、そのために今まで考えてきたことを並べ直してみたら、</p>
<blockquote data-line="16" class="code-line">
<p data-line="16" class="code-line"><strong>もしかすると、このルールそのものをシミュレーションして検証できるのではないか？</strong></p>
</blockquote>
<p data-line="18" class="code-line">という、少し面白い出口が見えてきた。</p>
<p data-line="20" class="code-line">本稿では便宜上これを「AI協働の中核理論」と呼ぶ。</p>
<p data-line="22" class="code-line">もちろん、確立された学術理論という意味ではない。</p>
<p data-line="24" class="code-line">FRB、思考拡張、AI駆動開発、AI承認駆動開発、そして日々の実務から少しずつ形成されてきた、現時点の個人仮説である。</p>
<hr data-line="26" class="code-line">
<h1 id="%E5%A7%8B%E3%81%BE%E3%82%8A%E3%81%AF%E3%80%8C%E7%9F%A5%E8%83%BD%E3%81%A8%E3%81%AF%EF%BC%9F%E3%80%8D%E3%81%A8%E3%81%84%E3%81%86%E9%9B%91%E8%AB%87%E3%81%A0%E3%81%A3%E3%81%9F" data-line="28" class="code-line">
<a class="header-anchor-link" href="#%E5%A7%8B%E3%81%BE%E3%82%8A%E3%81%AF%E3%80%8C%E7%9F%A5%E8%83%BD%E3%81%A8%E3%81%AF%EF%BC%9F%E3%80%8D%E3%81%A8%E3%81%84%E3%81%86%E9%9B%91%E8%AB%87%E3%81%A0%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 始まりは「知能とは？」という雑談だった</h1>
<p data-line="30" class="code-line">あるAI研究者が、</p>
<p data-line="32" class="code-line"><strong>「知能とは何か？」</strong></p>
<p data-line="34" class="code-line">という、とんでもなく大きな問いを持っているという話を聞いた。</p>
<p data-line="36" class="code-line">私は知能そのものを深く研究したいわけではない。</p>
<p data-line="38" class="code-line">ただ、</p>
<p data-line="40" class="code-line">「ずいぶん高いところに問いを置くなぁ」</p>
<p data-line="42" class="code-line">とは思った。</p>
<p data-line="44" class="code-line">私が考えている「思考拡張設計理論」には、</p>
<blockquote data-line="46" class="code-line">
<p data-line="46" class="code-line"><strong>パターン6：高目標設置型</strong></p>
</blockquote>
<p data-line="48" class="code-line">という考え方がある。</p>
<p data-line="50" class="code-line">簡単にいえば、自分の現在地からは少し遠すぎる目標や問いをあえて置くことで、それまで見ていなかった探索領域へ思考を広げる、というものだ。</p>
<p data-line="52" class="code-line">だったら。</p>
<p data-line="54" class="code-line"><strong>聞くのはタダである。</strong></p>
<p data-line="56" class="code-line">私はGPTに、こう聞いた。</p>
<blockquote data-line="58" class="code-line">
<p data-line="58" class="code-line">雑談。知能とは何？って質問したらわかりやすく答えられる？笑<br>
脳神経細胞　自己組織化を絡めて教えて</p>
</blockquote>
<p data-line="61" class="code-line">ここで重要なのは、</p>
<p data-line="63" class="code-line"><strong>私はこのとき初めて「自己組織化」という言葉を知ったわけではない。</strong></p>
<p data-line="65" class="code-line">自己組織化という言葉には、5〜6年前、アジャイル原則の文脈で出会っていた。</p>
<p data-line="67" class="code-line">当時は、</p>
<p data-line="69" class="code-line"><strong>「自己組織化？？？」</strong></p>
<p data-line="71" class="code-line">という感じだった。</p>
<p data-line="73" class="code-line">非常に難解な言葉だった。</p>
<p data-line="75" class="code-line">その違和感を半年ほど頭の中に残して、その後AIから説明してもらうなどして、なんとなく意味は分かっていた。</p>
<p data-line="77" class="code-line">だからこそ、「知能とは？」という巨大な問いを聞くときに、</p>
<p data-line="79" class="code-line"><strong>脳神経細胞の自己組織化を絡めて聞いてみよう</strong></p>
<p data-line="81" class="code-line">と思った。</p>
<hr data-line="83" class="code-line">
<h1 id="%E5%8D%98%E7%B4%94%E3%81%AA%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%A0%E3%81%91%E3%81%A7%E3%80%81%E3%81%99%E3%81%94%E3%81%84%E3%81%93%E3%81%A8%E3%81%8C%E8%B5%B7%E3%81%8D%E3%82%8B%E3%83%87%E3%83%A2%E3%82%92%E8%A6%8B%E3%81%9F%E3%81%8B%E3%81%A3%E3%81%9F" data-line="85" class="code-line">
<a class="header-anchor-link" href="#%E5%8D%98%E7%B4%94%E3%81%AA%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%A0%E3%81%91%E3%81%A7%E3%80%81%E3%81%99%E3%81%94%E3%81%84%E3%81%93%E3%81%A8%E3%81%8C%E8%B5%B7%E3%81%8D%E3%82%8B%E3%83%87%E3%83%A2%E3%82%92%E8%A6%8B%E3%81%9F%E3%81%8B%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 単純なルールだけで、すごいことが起きるデモを見たかった</h1>
<p data-line="87" class="code-line">GPTに、「知能とは？」を解説してもらった。</p>
<p data-line="89" class="code-line">自己組織化についても改めて解説してもらった。</p>
<p data-line="91" class="code-line">自己組織化とは、どうやら、</p>
<blockquote data-line="93" class="code-line">
<p data-line="93" class="code-line">単純なルールしかないのに、全体みたら凄いことできちゃいましたぁ～</p>
</blockquote>
<p data-line="95" class="code-line">という側面があると理解。</p>
<p data-line="97" class="code-line">でも、まだ少し難しい。</p>
<p data-line="99" class="code-line">そこで、私はこんなことを聞いた。</p>
<blockquote data-line="101" class="code-line">
<p data-line="101" class="code-line"><strong>たとえば、単純なルールしかないのに、全体みたら凄いことできちゃいましたぁ～ってデモを考えたいんやけど、案ある？笑</strong></p>
</blockquote>
<p data-line="103" class="code-line">そこで候補として出てきたものの一つが、</p>
<p data-line="105" class="code-line"><strong>魚の群れ</strong></p>
<p data-line="107" class="code-line">だった。</p>
<p data-line="110" class="code-line">■<a href="https://tamasub.github.io/FRB/tools/frb_self-organization/emergent_behavior_fish_ants_brain_demo_v2.html" target="_blank" rel="nofollow noopener noreferrer">自己組織化デモ～魚の群れ～ (魚の群れエリアをクリックすると障害物が表示されます。)</a><br>
（アリの道づくり編もあり）</p>
<p data-line="113" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/9db0b74def9fdfd30e5251f4.png?sha=670e10974312d15a244bb9223103708f1d4c0982" alt="魚の群れ" class="md-img" loading="lazy"></p>
<p data-line="116" class="code-line">一匹一匹が、群れ全体の完成形を知っているわけではない。</p>
<p data-line="118" class="code-line">中央に司令塔がいて、</p>
<p data-line="120" class="code-line">「はい、全員ここへ移動してください」</p>
<p data-line="122" class="code-line">と指示しているわけでもない。</p>
<p data-line="124" class="code-line">それぞれが近くの個体を見ながら、いくつかの小さなルールに従う。</p>
<p data-line="126" class="code-line">すると——</p>
<p data-line="128" class="code-line">全体として見ると、群れがまるで一つの生き物のように動く。</p>
<p data-line="130" class="code-line">私は、そのデモを眺めていた。</p>
<p data-line="132" class="code-line">そして、ふと思った。</p>
<blockquote data-line="134" class="code-line">
<p data-line="134" class="code-line"><strong>……あれ？</strong></p>
<p data-line="136" class="code-line"><strong>俺が考えてきたAI協働って、自己組織化なんじゃない？</strong></p>
</blockquote>
<hr data-line="138" class="code-line">
<h1 id="%E7%A7%81%E3%81%AF%E3%80%81ai%E5%8D%94%E5%83%8D%E3%82%92%E8%87%AA%E5%B7%B1%E7%B5%84%E7%B9%94%E5%8C%96%E3%81%95%E3%81%9B%E3%82%88%E3%81%86%E3%81%A8%E3%81%97%E3%81%A6%E3%81%84%E3%81%9F%E3%82%8F%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" data-line="140" class="code-line">
<a class="header-anchor-link" href="#%E7%A7%81%E3%81%AF%E3%80%81ai%E5%8D%94%E5%83%8D%E3%82%92%E8%87%AA%E5%B7%B1%E7%B5%84%E7%B9%94%E5%8C%96%E3%81%95%E3%81%9B%E3%82%88%E3%81%86%E3%81%A8%E3%81%97%E3%81%A6%E3%81%84%E3%81%9F%E3%82%8F%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> 私は、AI協働を自己組織化させようとしていたわけではない</h1>
<p data-line="142" class="code-line">ここは重要なので、明確にしておきたい。</p>
<p data-line="144" class="code-line">私は最初から、</p>
<blockquote data-line="146" class="code-line">
<p data-line="146" class="code-line">AI協働を自己組織化させよう</p>
</blockquote>
<p data-line="148" class="code-line">と考えていたわけではない。</p>
<p data-line="150" class="code-line">むしろ逆である。</p>
<p data-line="152" class="code-line">今まで数か月かけて考えてきたものが先にあった。</p>
<p data-line="154" class="code-line">たとえば、</p>
<ul data-line="156" class="code-line">
<li data-line="156" class="code-line">小さな判断</li>
<li data-line="157" class="code-line">判断ログ</li>
<li data-line="158" class="code-line">判断軸</li>
<li data-line="159" class="code-line">制約</li>
<li data-line="160" class="code-line">責務</li>
<li data-line="161" class="code-line">Expected</li>
<li data-line="162" class="code-line">差分</li>
<li data-line="163" class="code-line">昇格・蒸留</li>
<li data-line="164" class="code-line">再利用</li>
<li data-line="165" class="code-line">人間判断数ミニマム化</li>
<li data-line="166" class="code-line">承認</li>
</ul>
<p data-line="168" class="code-line">といった考え方だ。</p>
<p data-line="170" class="code-line">それらを育てていたところに、</p>
<p data-line="172" class="code-line"><strong>魚の自己組織化デモ</strong></p>
<p data-line="174" class="code-line">という別の視点が入ってきた。</p>
<p data-line="176" class="code-line">すると、それまで別々に見えていたものが、</p>
<p data-line="178" class="code-line">一つの構造に見え始めた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="180"><span class="line"><span>小さな判断</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>判断を残す</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>繰り返される判断からルールが育つ</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>育ったルールが次の行動を変える</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>新しい差分が生まれる</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>また判断する</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>さらにルールが育つ</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="196" class="code-line">あれ？</p>
<p data-line="198" class="code-line">これって、</p>
<p data-line="200" class="code-line"><strong>システム自身が少しずつ自分の振る舞いを形成していく構造</strong></p>
<p data-line="202" class="code-line">として見ることもできるのではないか。</p>
<p data-line="204" class="code-line">私は今日、そう思い始めた。</p>
<p data-line="206" class="code-line">それが学術的に「自己組織化」と呼べるものなのかは、今は分からない。</p>
<p data-line="208" class="code-line">そこを断定するつもりもない。</p>
<p data-line="210" class="code-line">ただ、この言葉を通して見たことで、</p>
<p data-line="212" class="code-line"><strong>自分が今まで考えていたAI協働の見え方が変わった。</strong></p>
<hr data-line="214" class="code-line">
<h1 id="%E7%A7%81%E3%81%8C%E8%80%83%E3%81%88%E3%82%8Bai%E5%8D%94%E5%83%8D%E3%81%AF%E3%80%81ai%E3%81%AB%E5%A4%A7%E9%87%8F%E7%94%9F%E6%88%90%E3%81%95%E3%81%9B%E3%82%8B%E3%81%93%E3%81%A8%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" data-line="216" class="code-line">
<a class="header-anchor-link" href="#%E7%A7%81%E3%81%8C%E8%80%83%E3%81%88%E3%82%8Bai%E5%8D%94%E5%83%8D%E3%81%AF%E3%80%81ai%E3%81%AB%E5%A4%A7%E9%87%8F%E7%94%9F%E6%88%90%E3%81%95%E3%81%9B%E3%82%8B%E3%81%93%E3%81%A8%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> 私が考えるAI協働は、AIに大量生成させることではない</h1>
<p data-line="218" class="code-line">AI協働という言葉からは、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="220"><span class="line"><span>AIにたくさん作らせる</span></span>
<span class="line"><span>AIに速く作らせる</span></span>
<span class="line"><span>AIに高品質な成果物を作らせる</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="226" class="code-line">という方向を想像しやすい。</p>
<p data-line="228" class="code-line">もちろん、それもAI活用の大きな価値だと思う。</p>
<p data-line="230" class="code-line">でも、私が今考えている方向は少し違う。</p>
<p data-line="232" class="code-line">私はむしろ、</p>
<blockquote data-line="234" class="code-line">
<p data-line="234" class="code-line"><strong>AIと一緒に、AIを使わなくても処理できる領域を増やしたい。</strong></p>
</blockquote>
<p data-line="236" class="code-line">と考えている。</p>
<p data-line="238" class="code-line">たとえば、一度人間とAIで判断したことがある。</p>
<p data-line="240" class="code-line">その判断理由を残す。</p>
<p data-line="242" class="code-line">似た判断が何度も発生する。</p>
<p data-line="244" class="code-line">そこから共通するルールを取り出す。</p>
<p data-line="246" class="code-line">ルールとして構造化できれば、次回からはプログラムで処理できるかもしれない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="248"><span class="line"><span>人間とAIで判断</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>判断を記録</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>共通構造を抽出</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>ルール化</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>機械処理へ</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>本当に新しい判断だけ人間へ</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="262" class="code-line">私はこれを、</p>
<blockquote data-line="264" class="code-line">
<p data-line="264" class="code-line"><strong>人間判断数ミニマム化</strong></p>
</blockquote>
<p data-line="266" class="code-line">と呼んでいる。</p>
<p data-line="268" class="code-line">人間の判断をなくしたいわけではない。</p>
<p data-line="270" class="code-line">むしろ逆だ。</p>
<blockquote data-line="272" class="code-line">
<p data-line="272" class="code-line"><strong>過去に一度判断済みのことを、何度も人間へ判断させたくない。</strong></p>
</blockquote>
<p data-line="274" class="code-line">人間には、</p>
<p data-line="276" class="code-line"><strong>まだ答えのない、本当に新しい判断</strong></p>
<p data-line="278" class="code-line">へ集中してほしい。</p>
<hr data-line="280" class="code-line">
<h1 id="%E3%81%AA%E3%81%9C%E3%80%8C%E7%9F%A5%E8%AD%98%E3%80%8D%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F%E3%80%8C%E5%88%A4%E6%96%AD%E3%80%8D%E3%81%AA%E3%81%AE%E3%81%8B" data-line="282" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AA%E3%81%9C%E3%80%8C%E7%9F%A5%E8%AD%98%E3%80%8D%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F%E3%80%8C%E5%88%A4%E6%96%AD%E3%80%8D%E3%81%AA%E3%81%AE%E3%81%8B" aria-hidden="true"></a> なぜ「知識」ではなく「判断」なのか</h1>
<p data-line="284" class="code-line">以前、</p>
<p data-line="286" class="code-line"><strong>知識・判断 分離革命</strong></p>
<p data-line="288" class="code-line">という言葉を考えた。</p>
<p data-line="290" class="code-line">AIが登場するまで、</p>
<p data-line="292" class="code-line">「知っていること」と「判断できること」は、かなり近い場所にあった。</p>
<p data-line="294" class="code-line">経験豊富な人は、たくさん知っている。</p>
<p data-line="296" class="code-line">だから判断もできる。</p>
<p data-line="298" class="code-line">でもAIによって、この関係が変わり始めている。</p>
<p data-line="300" class="code-line">AIは大量の知識を扱える。</p>
<p data-line="302" class="code-line">しかし、実務では最後に、</p>
<ul data-line="304" class="code-line">
<li data-line="304" class="code-line">何を優先するのか</li>
<li data-line="305" class="code-line">どこまで許容するのか</li>
<li data-line="306" class="code-line">何を守るのか</li>
<li data-line="307" class="code-line">どの案を捨てるのか</li>
<li data-line="308" class="code-line">今回だけの例外なのか</li>
<li data-line="309" class="code-line">今後も守るルールなのか</li>
</ul>
<p data-line="311" class="code-line">という問題が残る。</p>
<p data-line="313" class="code-line">つまり、</p>
<p data-line="315" class="code-line"><strong>判断</strong></p>
<p data-line="317" class="code-line">である。</p>
<p data-line="319" class="code-line">そこで私は、</p>
<blockquote data-line="321" class="code-line">
<p data-line="321" class="code-line">AI時代には、知識だけでなく、<br>
<strong>「人間が何を、なぜ判断したのか」そのものを資産として扱う必要があるのではないか。</strong></p>
</blockquote>
<p data-line="324" class="code-line">と考えるようになった。</p>
<hr data-line="326" class="code-line">
<h1 id="%E5%B0%8F%E3%81%95%E3%81%AA%E5%88%A4%E6%96%AD%E3%82%92%E3%80%81%E3%81%9D%E3%81%AE%E5%A0%B4%E3%81%A7%E6%B6%88%E8%B2%BB%E3%81%97%E3%81%AA%E3%81%84" data-line="328" class="code-line">
<a class="header-anchor-link" href="#%E5%B0%8F%E3%81%95%E3%81%AA%E5%88%A4%E6%96%AD%E3%82%92%E3%80%81%E3%81%9D%E3%81%AE%E5%A0%B4%E3%81%A7%E6%B6%88%E8%B2%BB%E3%81%97%E3%81%AA%E3%81%84" aria-hidden="true"></a> 小さな判断を、その場で消費しない</h1>
<p data-line="330" class="code-line">判断というと、経営判断のような大きなものを想像するかもしれない。</p>
<p data-line="332" class="code-line">でも、実際の開発ではもっと小さい。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="334"><span class="line"><span>今回は共通化しない</span></span>
<span class="line"><span></span></span>
<span class="line"><span>このUIを採用する</span></span>
<span class="line"><span></span></span>
<span class="line"><span>この境界値にする</span></span>
<span class="line"><span></span></span>
<span class="line"><span>この例外は許容する</span></span>
<span class="line"><span></span></span>
<span class="line"><span>この案は捨てる</span></span>
<span class="line"><span></span></span>
<span class="line"><span>このテストを追加する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="348" class="code-line">こういう小さな判断が、毎日大量に発生する。</p>
<p data-line="350" class="code-line">問題は、そのほとんどが、</p>
<p data-line="352" class="code-line"><strong>作業が終わると消える</strong></p>
<p data-line="354" class="code-line">ことである。</p>
<p data-line="356" class="code-line">半年後に似た問題が出る。</p>
<p data-line="358" class="code-line">すると、またゼロから考える。</p>
<p data-line="360" class="code-line">別の人が担当すれば、また別の判断になる。</p>
<p data-line="362" class="code-line">AIへ聞けば、また新しい回答が返ってくる。</p>
<p data-line="364" class="code-line">それでは、判断が蓄積されない。</p>
<p data-line="366" class="code-line">だから、</p>
<blockquote data-line="368" class="code-line">
<p data-line="368" class="code-line"><strong>小さな判断を判断ログとして残す。</strong></p>
</blockquote>
<p data-line="370" class="code-line">これが最初の一歩になる。</p>
<p data-line="372" class="code-line">なお、判断ログ・判断軸・制約・責務などの細かい分解については、別の記事</p>
<p data-line="374" class="code-line"><strong><a href="https://zenn.dev/frb_tamasub/articles/ai-collaboration-context-decision-log" target="_blank">「文脈というブラックホールに、判断ログを投げ込むな」</a></strong></p>
<p data-line="376" class="code-line">で詳しく扱っている。</p>
<p data-line="378" class="code-line">ここでは、<strong>中核構造</strong>だけを見る。</p>
<p data-line="380" class="code-line">ただし、</p>
<blockquote data-line="382" class="code-line">
<p data-line="382" class="code-line">判断軸・制約・責務は、AIの登場によって突然必要になったものではない。<br>
<strong>本来、人間同士の協働でも必要だった。</strong><br>
これまでは、有識者の暗黙知や「察し」で補えていたものが、AIと協働するようになって表面化しただけなのかもしれない。<br>
<strong>AIは新しい問題を作ったというより、以前から存在していた協働の構造を露出させた。</strong></p>
</blockquote>
<hr data-line="389" class="code-line">
<h1 id="%E5%88%A4%E6%96%AD%E3%82%92%E6%9C%AA%E6%9D%A5%E3%81%B8%E6%B8%A1%E3%81%99%E3%83%AB%E3%83%BC%E3%83%97" data-line="391" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E3%82%92%E6%9C%AA%E6%9D%A5%E3%81%B8%E6%B8%A1%E3%81%99%E3%83%AB%E3%83%BC%E3%83%97" aria-hidden="true"></a> 判断を未来へ渡すループ</h1>
<p data-line="393" class="code-line">私が今考えている中核ループは、かなり単純だ。</p>
<span class="embed-block zenn-embedded zenn-embedded-mermaid"><iframe id="zenn-embedded__4e71d85aa512d" src="https://embed.zenn.studio/mermaid#zenn-embedded__4e71d85aa512d" data-content="flowchart%20LR%0A%20%20%20%20A%5B%E8%A1%8C%E5%8B%95%E3%83%BB%E5%AE%9F%E8%A1%8C%5D%20--%3E%20B%5B%E5%B7%AE%E5%88%86%E3%83%BB%E9%81%95%E5%92%8C%E6%84%9F%5D%0A%20%20%20%20B%20--%3E%20C%5B%E5%88%A4%E6%96%AD%5D%0A%20%20%20%20C%20--%3E%20D%5B%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%5D%0A%20%20%20%20D%20--%3E%20E%5B%E6%98%87%E6%A0%BC%E3%83%BB%E8%92%B8%E7%95%99%E3%80%80%E5%80%99%E8%A3%9C%5D%0A%20%20%20%20E%20--%3E%20H%5B%E4%BA%BA%E9%96%93%E3%81%AE%E6%89%BF%E8%AA%8D%5D%0A%20%20%20%20H%20--%3E%20F%5B%E5%88%A4%E6%96%AD%E8%BB%B8%E3%83%BB%E5%88%B6%E7%B4%84%E3%83%BB%E8%B2%AC%E5%8B%99%20%E4%BB%96%5D%0A%20%20%20%20F%20--%3E%20G%5B%E5%86%8D%E5%88%A9%E7%94%A8%5D%0A%20%20%20%20G%20--%3E%20A%0A%0A%0A%20%20%20%20classDef%20promotion%20fill%3A%23e8f5e9%2Cstroke%3A%2381c784%2Ccolor%3A%23222%2Cfont-size%3A18px%2Cfont-weight%3Abold%0A%20%20%20%20class%20E%20promotion%0A%E3%80%80%E3%80%80class%20F%20promotion" frameborder="0" scrolling="no" loading="lazy"></iframe></span><p data-line="414" class="code-line">重要なのは、</p>
<p data-line="416" class="code-line"><strong>判断ログを保存して終わりではない</strong></p>
<p data-line="418" class="code-line">ことである。</p>
<p data-line="420" class="code-line">判断ログの中を見ていく。</p>
<p data-line="422" class="code-line">繰り返し現れる価値判断や、複数の判断に共通する方向性が見えてくれば、</p>
<p data-line="424" class="code-line"><strong>判断軸</strong></p>
<p data-line="426" class="code-line">への昇格候補になるかもしれない。</p>
<p data-line="428" class="code-line">繰り返し現れる禁止事項や境界があれば、</p>
<p data-line="430" class="code-line"><strong>制約</strong></p>
<p data-line="432" class="code-line">への昇格・更新候補になるかもしれない。</p>
<p data-line="434" class="code-line">誰が何を保証するべきかが見えてくれば、</p>
<p data-line="436" class="code-line"><strong>責務</strong></p>
<p data-line="438" class="code-line">になるかもしれない。</p>
<p data-line="440" class="code-line">暗黙の期待を比較可能な形にできれば、</p>
<p data-line="442" class="code-line"><strong>Expected</strong></p>
<p data-line="444" class="code-line">になるかもしれない。</p>
<p data-line="446" class="code-line">ただし、候補が見つかったからといって、AIがそのまま未来のルールへ昇格させるわけではない。</p>
<p data-line="448" class="code-line"><strong>未来へ渡す構造として採用するところでは、人間の承認を通す。</strong></p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="450"><span class="line"><span>判断ログ</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>昇格・蒸留候補</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>人間の承認</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>判断軸</span></span>
<span class="line"><span>制約</span></span>
<span class="line"><span>責務</span></span>
<span class="line"><span>Expected</span></span>
<span class="line"><span>その他の再利用可能な構造</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="464" class="code-line">その構造が、次の判断へ使われる。</p>
<p data-line="466" class="code-line">そして次の現場から、また新しい判断が生まれる。</p>
<p data-line="468" class="code-line">だからこれは、</p>
<p data-line="470" class="code-line"><strong>ログ管理ではなくループ</strong></p>
<p data-line="472" class="code-line">である。</p>
<hr data-line="474" class="code-line">
<h1 id="%E5%AE%9F%E4%BE%8B%EF%BC%9A%E8%92%B8%E7%95%99%E3%81%97%E3%81%9F%E5%88%A4%E6%96%AD%E8%BB%B8%E3%82%92%E3%80%81%E6%AC%A1%E3%81%AE%E8%A8%AD%E8%A8%88%E5%88%A4%E6%96%AD%E3%81%A7%E5%86%8D%E5%88%A9%E7%94%A8%E3%81%97%E3%81%9F" data-line="476" class="code-line">
<a class="header-anchor-link" href="#%E5%AE%9F%E4%BE%8B%EF%BC%9A%E8%92%B8%E7%95%99%E3%81%97%E3%81%9F%E5%88%A4%E6%96%AD%E8%BB%B8%E3%82%92%E3%80%81%E6%AC%A1%E3%81%AE%E8%A8%AD%E8%A8%88%E5%88%A4%E6%96%AD%E3%81%A7%E5%86%8D%E5%88%A9%E7%94%A8%E3%81%97%E3%81%9F" aria-hidden="true"></a> 実例：蒸留した判断軸を、次の設計判断で再利用した</h1>
<p data-line="478" class="code-line">ここまで抽象的な話が続いたので、Studioくんの開発で実際に起きた例を一つだけ出してみる。</p>
<p data-line="480" class="code-line">以前から私は、</p>
<blockquote data-line="482" class="code-line">
<p data-line="482" class="code-line"><strong>400KS/人月規模の成果物を、人間がスムーズに承認できるようにしたい</strong></p>
</blockquote>
<p data-line="484" class="code-line">という高い目標を持っていた。</p>
<p data-line="486" class="code-line">ただ、この時点ではまだ、それを日々の設計判断に使いやすい言葉へ落とし切れていなかった。</p>
<p data-line="488" class="code-line">複数の設計判断を重ねていく中で、</p>
<blockquote data-line="490" class="code-line">
<p data-line="490" class="code-line"><strong>結局、減らしたいのはコード量そのものではなく、人間が個別に判断・承認しなければならない対象の数ではないか</strong></p>
</blockquote>
<p data-line="492" class="code-line">と気づいた。</p>
<p data-line="494" class="code-line">そこで、暗黙だった判断方向を、</p>
<blockquote data-line="496" class="code-line">
<p data-line="496" class="code-line"><strong>人間が判断・承認する対象数をミニマム化することを優先する</strong></p>
</blockquote>
<p data-line="498" class="code-line">という、より明示的で、次の設計判断にも再利用しやすい判断軸として捉えるようになった。</p>
<p data-line="500" class="code-line">現時点では、まだこの言葉を正式な判断軸データとして登録しているわけではない。</p>
<p data-line="502" class="code-line">しかし、その後の設計判断では、すでにこの軸を使っている。</p>
<p data-line="504" class="code-line">たとえば、以前のテスト設計には、</p>
<blockquote data-line="506" class="code-line">
<p data-line="506" class="code-line"><strong>テストコードは、言語別に1本を原則とする。</strong></p>
</blockquote>
<p data-line="508" class="code-line">という制約を設定していた。</p>
<p data-line="510" class="code-line">目的は、テストコードがぽこぽこ増え、レビュー・保守・承認対象まで増殖していくことを防ぐためである。</p>
<p data-line="512" class="code-line">この制約自体は、その時点では合理的だった。</p>
<p data-line="514" class="code-line">ところがDefinition Driven Testingを考えていく中で、</p>
<ul data-line="516" class="code-line">
<li data-line="516" class="code-line">人間が承認したDefinitionがある</li>
<li data-line="517" class="code-line">そこから標準テスト条件を機械的に導出できる</li>
<li data-line="518" class="code-line">品質確保済みのプログラムで、そのテストを実行できる</li>
<li data-line="519" class="code-line">Actual / Diffまで機械的に生成できる</li>
</ul>
<p data-line="521" class="code-line">という条件が見えてきた。</p>
<p data-line="523" class="code-line">そこで、先ほどの</p>
<blockquote data-line="525" class="code-line">
<p data-line="525" class="code-line"><strong>人間判断数ミニマム化</strong></p>
</blockquote>
<p data-line="527" class="code-line">という上位の判断軸で、既存の「言語別に1本」という制約を再評価した。</p>
<p data-line="529" class="code-line">すると、守りたいものは、</p>
<p data-line="531" class="code-line"><strong>「プログラムが物理的に1本であること」そのものではない</strong></p>
<p data-line="533" class="code-line">と気づいた。</p>
<p data-line="535" class="code-line">品質確保済みのプログラムを再利用しやすい責務単位へ分けることで、人間が個別に判断・承認・保守する対象を増やさずに済むのであれば、</p>
<blockquote data-line="537" class="code-line">
<p data-line="537" class="code-line"><strong>プログラム本数の最小化よりも、品質確保済みプログラムを再利用しやすい形態・構造を優先してよい。</strong></p>
</blockquote>
<p data-line="539" class="code-line">そう判断した。</p>
<p data-line="541" class="code-line">その結果、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="543"><span class="line"><span>【以前の制約】</span></span>
<span class="line"><span>テストコードは、言語別に1本を原則とする</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>【暗黙だった判断方向】</span></span>
<span class="line"><span>400KS/人月を人間がスムーズに承認したい</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>【明示化・蒸留された判断軸】</span></span>
<span class="line"><span>人間が判断・承認する対象数を</span></span>
<span class="line"><span>ミニマム化することを優先する</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>【既存制約を再評価】</span></span>
<span class="line"><span>品質確保済みプログラムから</span></span>
<span class="line"><span>機械導出できるものまで</span></span>
<span class="line"><span>「1本」に押し込む必要はない</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>【人間が承認】</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>【制約の適用範囲を更新】</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>【新しい責務】</span></span>
<span class="line"><span>Definition Test Runner</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="567" class="code-line">という変化が起きた。</p>
<p data-line="569" class="code-line">Definition Test Runnerでは、人間が承認したDefinitionから標準テストを機械導出し、個別TestPattern JSONを一つずつ作成・保守することなく、テスト実行からActual / Diff生成まで流す構想を持っている。</p>
<p data-line="571" class="code-line">ここで面白いのは、</p>
<p data-line="573" class="code-line"><strong>暗黙だった判断方向を明示化・蒸留した判断軸が、その後の新しい設計判断に実際に再利用された</strong></p>
<p data-line="575" class="code-line">ことだ。</p>
<p data-line="577" class="code-line">そして、その判断軸で既存制約を見直した結果、以前は正しかった制約の適用範囲まで更新された。</p>
<blockquote data-line="579" class="code-line">
<p data-line="579" class="code-line"><strong>暗黙だった判断方向を、再利用できる判断軸へ蒸留して未来へ渡す。<br>
次の設計では、その判断軸を使って既存ルールを再評価する。</strong></p>
</blockquote>
<p data-line="582" class="code-line">これが、私の言う「判断を未来へ渡すループ」の具体例である。</p>
<hr data-line="584" class="code-line">
<h1 id="%E5%88%B6%E7%B4%84%E3%81%AF%E3%80%81%E6%9C%89%E8%AD%98%E8%80%85%E3%81%AE%E9%A0%AD%E3%81%AE%E4%B8%AD%E3%81%AB%E3%81%82%E3%81%A3%E3%81%A6%E3%81%AF%E3%81%84%E3%81%91%E3%81%AA%E3%81%84" data-line="586" class="code-line">
<a class="header-anchor-link" href="#%E5%88%B6%E7%B4%84%E3%81%AF%E3%80%81%E6%9C%89%E8%AD%98%E8%80%85%E3%81%AE%E9%A0%AD%E3%81%AE%E4%B8%AD%E3%81%AB%E3%81%82%E3%81%A3%E3%81%A6%E3%81%AF%E3%81%84%E3%81%91%E3%81%AA%E3%81%84" aria-hidden="true"></a> 制約は、有識者の頭の中にあってはいけない</h1>
<p data-line="588" class="code-line">制約について考えていると、昔の仕事を思い出す。</p>
<p data-line="590" class="code-line">私は以前から、パッケージ開発側に対して、</p>
<blockquote data-line="592" class="code-line">
<p data-line="592" class="code-line"><strong>制約事項をちゃんと明確にしてほしい</strong></p>
</blockquote>
<p data-line="594" class="code-line">と何度も言っていた。</p>
<p data-line="596" class="code-line">自分自身は、そのパッケージをよく知っている。</p>
<p data-line="598" class="code-line">だから顧客へ説明できる。</p>
<p data-line="600" class="code-line">でも、それでは全国展開できない。</p>
<p data-line="602" class="code-line">全国のSE全員が、</p>
<p data-line="604" class="code-line">同じ暗黙知を持っている前提にはできないからだ。</p>
<p data-line="606" class="code-line">つまり、</p>
<blockquote data-line="608" class="code-line">
<p data-line="608" class="code-line"><strong>有識者が知っていることと、組織が再利用できることは違う。</strong></p>
</blockquote>
<p data-line="610" class="code-line">制約は外へ出さなければならない。</p>
<p data-line="612" class="code-line">そんな経験があったにもかかわらず、後にClaudeと「思考拡張」について考えていたとき、</p>
<blockquote data-line="614" class="code-line">
<p data-line="614" class="code-line"><strong>どんな制約を与えれば、思考が動き出すか</strong></p>
</blockquote>
<p data-line="616" class="code-line">という言葉を返された。</p>
<p data-line="618" class="code-line">私は、不覚にもその言葉の意味がわからなかった。</p>
<p data-line="620" class="code-line">・・・　違和感！！</p>
<p data-line="622" class="code-line">しかし、その言葉がすごく重要であるという予感だけは強く感じた。</p>
<p data-line="624" class="code-line">違和感を育てることにした。</p>
<p data-line="626" class="code-line">一週間後、とある実験がトリガーになり、</p>
<p data-line="628" class="code-line">腑に落ちた。</p>
<p data-line="630" class="code-line">「俺がずっと制約大事って言ってたやつやん」</p>
<p data-line="632" class="code-line">となった。笑</p>
<p data-line="635" class="code-line">例えば、</p>
<blockquote data-line="637" class="code-line">
<p data-line="637" class="code-line">顧客にシステムの<strong>制約事項を説明</strong>すると、<br>
顧客からたくさんの<strong>質問</strong>が飛び交う。</p>
</blockquote>
<p data-line="640" class="code-line">って話。つまり、契約において、自分たちを守る為のものと思っていた制約には、</p>
<blockquote data-line="642" class="code-line">
<p data-line="642" class="code-line"><strong>相手の思考を立ち上げる便利な道具</strong>という裏の側面があった</p>
</blockquote>
<p data-line="644" class="code-line">という話なのである！！</p>
<hr data-line="647" class="code-line">
<h1 id="markdown-%2F-json-%2F-git%E3%81%AF%E3%80%81%E5%88%A4%E6%96%AD%E3%82%92%E5%BE%AA%E7%92%B0%E3%81%95%E3%81%9B%E3%82%8B%E3%81%9F%E3%82%81%E3%81%AE%E5%9F%BA%E7%9B%A4" data-line="649" class="code-line">
<a class="header-anchor-link" href="#markdown-%2F-json-%2F-git%E3%81%AF%E3%80%81%E5%88%A4%E6%96%AD%E3%82%92%E5%BE%AA%E7%92%B0%E3%81%95%E3%81%9B%E3%82%8B%E3%81%9F%E3%82%81%E3%81%AE%E5%9F%BA%E7%9B%A4" aria-hidden="true"></a> Markdown / JSON / Gitは、判断を循環させるための基盤</h1>
<p data-line="651" class="code-line">このループを実務へ落とすには、</p>
<p data-line="653" class="code-line">頭の中だけでは扱えない。</p>
<p data-line="655" class="code-line">そこで、今の私は主に、</p>
<p data-line="657" class="code-line"><strong>Markdown / JSON / Git</strong></p>
<p data-line="659" class="code-line">を使っている。</p>
<p data-line="661" class="code-line">Markdownは、人間が読む。</p>
<p data-line="663" class="code-line">判断理由、背景、物語、迷いを書く。</p>
<p data-line="665" class="code-line">JSONは、機械が読む。</p>
<p data-line="667" class="code-line">判断軸、制約、Expected、TestPatternなどを構造として持つ。</p>
<p data-line="669" class="code-line">Gitは、</p>
<p data-line="671" class="code-line"><strong>何が変わったか</strong></p>
<p data-line="673" class="code-line">を残す。</p>
<p data-line="675" class="code-line">そして私は、さらに、</p>
<p data-line="677" class="code-line"><strong>DataとViewを分離する</strong></p>
<p data-line="679" class="code-line">ことを重視している。</p>
<p data-line="681" class="code-line">大切なのは表示画面ではない。</p>
<p data-line="683" class="code-line"><strong>判断資産</strong>そのものだ。</p>
<p data-line="685" class="code-line">見せ方が変わっても、</p>
<p data-line="687" class="code-line">Dataが残っていれば、別のViewを作れる。</p>
<p data-line="689" class="code-line">AIにも渡せる。</p>
<p data-line="691" class="code-line">プログラムでも使える。</p>
<p data-line="693" class="code-line">Gitの差分へAIによる変更理由の仮説を付ける、</p>
<p data-line="695" class="code-line"><strong>AI差分物語</strong></p>
<p data-line="697" class="code-line">も、この延長線上にある。</p>
<p data-line="699" class="code-line">AI差分物語とは、私の中では、</p>
<blockquote data-line="701" class="code-line">
<p data-line="701" class="code-line"><strong>AI時代の変更理由可視化手法の一つ</strong></p>
</blockquote>
<p data-line="703" class="code-line">という位置づけだ。</p>
<hr data-line="705" class="code-line">
<h1 id="expected%E3%81%8C%E3%81%82%E3%82%8C%E3%81%B0%E3%80%81%E3%80%8C%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E7%B5%90%E6%9E%9C%E3%80%8D%E3%82%92%E6%AF%94%E8%BC%83%E3%81%A7%E3%81%8D%E3%82%8B" data-line="707" class="code-line">
<a class="header-anchor-link" href="#expected%E3%81%8C%E3%81%82%E3%82%8C%E3%81%B0%E3%80%81%E3%80%8C%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E7%B5%90%E6%9E%9C%E3%80%8D%E3%82%92%E6%AF%94%E8%BC%83%E3%81%A7%E3%81%8D%E3%82%8B" aria-hidden="true"></a> Expectedがあれば、「ルールの結果」を比較できる</h1>
<p data-line="709" class="code-line">そして、今回の自己組織化デモから、</p>
<p data-line="711" class="code-line">もう一つ大きなことに気づいた。</p>
<p data-line="713" class="code-line">魚の群れは、ルールを与えると動く。</p>
<p data-line="715" class="code-line">そして、</p>
<p data-line="717" class="code-line"><strong>結果を見ることができる。</strong></p>
<p data-line="719" class="code-line">だったらAI協働も、</p>
<p data-line="721" class="code-line">ルールを文章で掲げるだけではなく、</p>
<p data-line="723" class="code-line"><strong>実際に動かしてみればいいのではないか。</strong></p>
<p data-line="725" class="code-line">たとえば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="727"><span class="line"><span>判断軸A</span></span>
<span class="line"><span>制約B</span></span>
<span class="line"><span>責務C</span></span>
<span class="line"><span>Expected D</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="734" class="code-line">を与える。</p>
<p data-line="736" class="code-line">複数の主体や状態を動かす。</p>
<p data-line="738" class="code-line">結果を見る。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="740"><span class="line"><span>Expected</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Actual</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Diff</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="748" class="code-line">そこに違和感が出たら、</p>
<p data-line="750" class="code-line">人間が判断する。</p>
<p data-line="752" class="code-line">ルールを変更する。</p>
<p data-line="754" class="code-line">そして、もう一度動かす。</p>
<span class="embed-block zenn-embedded zenn-embedded-mermaid"><iframe id="zenn-embedded__73a2b0080fd8" src="https://embed.zenn.studio/mermaid#zenn-embedded__73a2b0080fd8" data-content="flowchart%20LR%0A%20%20%20%20R%5BRule%5D%20--%3E%20S%5BSimulation%5D%0A%20%20%20%20S%20--%3E%20A%5BActual%5D%0A%20%20%20%20E%5BExpected%5D%20--%3E%20D%5BDiff%5D%0A%20%20%20%20A%20--%3E%20D%0A%20%20%20%20D%20--%3E%20J%5B%E5%88%A4%E6%96%AD%5D%0A%20%20%20%20J%20--%3E%20R%0A%0A%20%20%20%20classDef%20promotion%20fill%3A%23e8f5e9%2Cstroke%3A%2381c784%2Ccolor%3A%23222%2Cfont-size%3A18px%2Cfont-weight%3Abold%0A%20%20%20%20class%20D%20promotion" frameborder="0" scrolling="no" loading="lazy"></iframe></span><p data-line="770" class="code-line">これまで私は、</p>
<p data-line="772" class="code-line"><strong>判断を未来で再利用する</strong></p>
<p data-line="774" class="code-line">ことをかなり考えてきた。</p>
<p data-line="776" class="code-line">でも今日、</p>
<p data-line="778" class="code-line">そのもう一つ先が見えた。</p>
<blockquote data-line="780" class="code-line">
<p data-line="780" class="code-line"><strong>未来へ渡すこのAI協働中核理論は、検証することができるかもしれない。</strong></p>
</blockquote>
<p data-line="782" class="code-line">これはかなり面白い。</p>
<hr data-line="784" class="code-line">
<h1 id="ai%E5%8D%94%E5%83%8D%E3%81%AE%E3%83%AB%E3%83%BC%E3%83%AB(ai%E5%8D%94%E5%83%8D%E4%B8%AD%E6%A0%B8%E7%90%86%E8%AB%96)%E3%82%92%E3%80%81%E3%82%B7%E3%83%9F%E3%83%A5%E3%83%AC%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%A7%E3%81%8D%E3%82%8B%E3%81%8B%E3%82%82%E3%81%97%E3%82%8C%E3%81%AA%E3%81%84" data-line="786" class="code-line">
<a class="header-anchor-link" href="#ai%E5%8D%94%E5%83%8D%E3%81%AE%E3%83%AB%E3%83%BC%E3%83%AB(ai%E5%8D%94%E5%83%8D%E4%B8%AD%E6%A0%B8%E7%90%86%E8%AB%96)%E3%82%92%E3%80%81%E3%82%B7%E3%83%9F%E3%83%A5%E3%83%AC%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%A7%E3%81%8D%E3%82%8B%E3%81%8B%E3%82%82%E3%81%97%E3%82%8C%E3%81%AA%E3%81%84" aria-hidden="true"></a> AI協働のルール(AI協働中核理論)を、シミュレーションできるかもしれない</h1>
<p data-line="788" class="code-line">今回、私にとって一番大きかった発見は、</p>
<p data-line="790" class="code-line">実は、</p>
<blockquote data-line="792" class="code-line">
<p data-line="792" class="code-line"><strong>AI協働は自己組織化である</strong></p>
</blockquote>
<p data-line="794" class="code-line">ことではない。</p>
<p data-line="796" class="code-line">自己組織化と呼べるかどうかは、正直どうでもいい。笑</p>
<p data-line="798" class="code-line">それより重要なのは、</p>
<blockquote data-line="800" class="code-line">
<p data-line="800" class="code-line"><strong>AI協働を構成する小さなルールを外部化できれば、そのルールがどんな全体挙動を生むのかシミュレーションして、検証できるかもしれない。</strong></p>
</blockquote>
<p data-line="802" class="code-line">ということだ。</p>
<p data-line="804" class="code-line">たとえば、</p>
<p data-line="806" class="code-line">判断軸を一つ変えたらどうなるのか。</p>
<p data-line="808" class="code-line">制約を一つ外したらどうなるのか。</p>
<p data-line="810" class="code-line">例外を増やしたらどうなるのか。</p>
<p data-line="812" class="code-line">判断ログから新しい制約を昇格させたらどうなるのか。</p>
<p data-line="814" class="code-line">Expectedを変えたらどうなるのか。</p>
<p data-line="816" class="code-line">ルールの組み合わせを変えながら、</p>
<p data-line="818" class="code-line"><strong>全体の振る舞いを見る。</strong></p>
<p data-line="820" class="code-line">これは、単なる文章レビューとはかなり違う。</p>
<p data-line="822" class="code-line">将来的には、ClaudeのArtifactsのような環境で、</p>
<p data-line="824" class="code-line">小さなAI協働シミュレーターを作ってみたいと思っている。</p>
<p data-line="826" class="code-line">もちろん、現時点ではまだ構想である。</p>
<p data-line="828" class="code-line">でも、</p>
<blockquote data-line="830" class="code-line">
<p data-line="830" class="code-line"><strong>ルールは守らせるだけのものではなく、試せるものなのかもしれない。</strong></p>
</blockquote>
<p data-line="832" class="code-line">という可能性が見えた。</p>
<hr data-line="834" class="code-line">
<h1 id="%E3%81%93%E3%81%AE%E7%90%86%E8%AB%96%E3%81%AF%E3%80%81%E7%AA%81%E7%84%B6%E7%94%9F%E3%81%BE%E3%82%8C%E3%81%9F%E3%82%8F%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" data-line="836" class="code-line">
<a class="header-anchor-link" href="#%E3%81%93%E3%81%AE%E7%90%86%E8%AB%96%E3%81%AF%E3%80%81%E7%AA%81%E7%84%B6%E7%94%9F%E3%81%BE%E3%82%8C%E3%81%9F%E3%82%8F%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> この理論は、突然生まれたわけではない</h1>
<p data-line="838" class="code-line">振り返ると、この流れはかなり長い。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="840"><span class="line"><span>FRB宣言</span></span>
<span class="line"><span>2026/3/11</span></span>
<span class="line"><span></span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span></span></span>
<span class="line"><span>思考拡張</span></span>
<span class="line"><span>2026/5〜</span></span>
<span class="line"><span></span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span></span></span>
<span class="line"><span>AI駆動開発</span></span>
<span class="line"><span>2026/6〜</span></span>
<span class="line"><span></span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span></span></span>
<span class="line"><span>AI承認駆動開発 / Studioくん</span></span>
<span class="line"><span></span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span></span></span>
<span class="line"><span>判断を未来へ渡すループ</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="863" class="code-line">最初からAI協働理論を作ろうとしていたわけではない。</p>
<p data-line="865" class="code-line">FRBでは、</p>
<p data-line="867" class="code-line">体験を残し、</p>
<p data-line="869" class="code-line">再現し、</p>
<p data-line="871" class="code-line">基準を作り、</p>
<p data-line="873" class="code-line">差分を見て、</p>
<p data-line="875" class="code-line">違和感を拾い、</p>
<p data-line="877" class="code-line">また実験していた。</p>
<p data-line="879" class="code-line">後から見ると、今のAI協働と似たことをずっとやっていたようにも見える。</p>
<hr data-line="881" class="code-line">
<h1 id="%E9%81%95%E5%92%8C%E6%84%9F%E3%81%AF%E3%80%81%E7%AD%94%E3%81%88%E3%81%AB%E3%81%AA%E3%82%8B%E3%81%BE%E3%81%A7%E6%AE%8B%E3%81%97%E3%81%A6%E3%81%8A%E3%81%91%E3%81%B0%E3%81%84%E3%81%84" data-line="883" class="code-line">
<a class="header-anchor-link" href="#%E9%81%95%E5%92%8C%E6%84%9F%E3%81%AF%E3%80%81%E7%AD%94%E3%81%88%E3%81%AB%E3%81%AA%E3%82%8B%E3%81%BE%E3%81%A7%E6%AE%8B%E3%81%97%E3%81%A6%E3%81%8A%E3%81%91%E3%81%B0%E3%81%84%E3%81%84" aria-hidden="true"></a> 違和感は、答えになるまで残しておけばいい</h1>
<p data-line="885" class="code-line">私には、ずいぶん長く残った違和感がいくつかある。</p>
<blockquote data-line="887" class="code-line">
<p data-line="887" class="code-line">「テストコードを資産として管理する文化がない」</p>
</blockquote>
<p data-line="889" class="code-line">約33年。</p>
<blockquote data-line="891" class="code-line">
<p data-line="891" class="code-line">「自己組織化？」</p>
</blockquote>
<p data-line="893" class="code-line">約半年。</p>
<blockquote data-line="895" class="code-line">
<p data-line="895" class="code-line">「どんな制約を与えれば、思考が動き出すか」</p>
</blockquote>
<p data-line="897" class="code-line">約1週間。</p>
<p data-line="899" class="code-line">私はこれを、特別な方法論にするつもりはない。</p>
<p data-line="901" class="code-line">ただ、</p>
<p data-line="903" class="code-line"><strong>違和感が回収された瞬間のインパクト</strong></p>
<p data-line="905" class="code-line">は大切にしたい。</p>
<p data-line="907" class="code-line">違和感の育成期間が長い程、</p>
<p data-line="909" class="code-line">そのインパクトは大きく感じるかもしれない・・・。（仮説）</p>
<p data-line="911" class="code-line">回収の瞬間、昔の出来事まで一気につながることもある。</p>
<hr data-line="914" class="code-line">
<h1 id="ai%E3%81%8C%E7%99%BA%E8%A6%8B%E3%81%99%E3%82%8B%E4%B8%96%E7%95%8C%E3%81%A7%E3%80%81%E4%BA%BA%E9%96%93%E3%81%AF%E4%BD%95%E3%82%92%E3%81%99%E3%82%8B%E3%81%AE%E3%81%8B" data-line="916" class="code-line">
<a class="header-anchor-link" href="#ai%E3%81%8C%E7%99%BA%E8%A6%8B%E3%81%99%E3%82%8B%E4%B8%96%E7%95%8C%E3%81%A7%E3%80%81%E4%BA%BA%E9%96%93%E3%81%AF%E4%BD%95%E3%82%92%E3%81%99%E3%82%8B%E3%81%AE%E3%81%8B" aria-hidden="true"></a> AIが発見する世界で、人間は何をするのか</h1>
<p data-line="918" class="code-line">AIは今後、もっと多くのものを見つけると思う。</p>
<p data-line="920" class="code-line">類似構造を見つける。</p>
<p data-line="922" class="code-line">パターンを見つける。</p>
<p data-line="924" class="code-line">新しい判断軸候補を出す。</p>
<p data-line="926" class="code-line">制約候補を出す。</p>
<p data-line="928" class="code-line">上位概念の言葉を返す。</p>
<p data-line="930" class="code-line">実際、私自身、</p>
<p data-line="932" class="code-line">AIから返された言葉によって、</p>
<p data-line="934" class="code-line">過去の経験の意味が変わることを何度も体験してきた。</p>
<p data-line="936" class="code-line">でも最後に、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="938"><span class="line"><span>これは残す</span></span>
<span class="line"><span></span></span>
<span class="line"><span>これは捨てる</span></span>
<span class="line"><span></span></span>
<span class="line"><span>これは今回だけ</span></span>
<span class="line"><span></span></span>
<span class="line"><span>これは未来でも使う</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="948" class="code-line">を決める必要がある。</p>
<p data-line="950" class="code-line">私は今、</p>
<blockquote data-line="952" class="code-line">
<p data-line="952" class="code-line"><strong>人間の意思は、「何を未来へ残すか」という判断に現れるのではないか。</strong></p>
</blockquote>
<p data-line="954" class="code-line">と考えている。</p>
<p data-line="956" class="code-line">AIが候補を広げる。</p>
<p data-line="958" class="code-line">機械が既知のルールを処理する。</p>
<p data-line="960" class="code-line">人間が、新しい差分に意味を与える。</p>
<p data-line="962" class="code-line">そして、その判断をまた未来へ渡す。</p>
<hr data-line="964" class="code-line">
<h1 id="%E3%81%9D%E3%81%97%E3%81%A6%E3%80%81%E3%80%8C%E8%87%AA%E5%B7%B1%E7%B5%84%E7%B9%94%E5%8C%96%E3%80%8D%E3%81%A8%E3%81%84%E3%81%86%E8%A6%8B%E3%81%88%E6%96%B9%E3%81%8C%E6%AE%8B%E3%81%A3%E3%81%9F" data-line="966" class="code-line">
<a class="header-anchor-link" href="#%E3%81%9D%E3%81%97%E3%81%A6%E3%80%81%E3%80%8C%E8%87%AA%E5%B7%B1%E7%B5%84%E7%B9%94%E5%8C%96%E3%80%8D%E3%81%A8%E3%81%84%E3%81%86%E8%A6%8B%E3%81%88%E6%96%B9%E3%81%8C%E6%AE%8B%E3%81%A3%E3%81%9F" aria-hidden="true"></a> そして、「自己組織化」という見え方が残った</h1>
<p data-line="968" class="code-line">この記事の冒頭は、</p>
<blockquote data-line="970" class="code-line">
<p data-line="970" class="code-line"><strong>「……あれ？ 俺が考えてきたAI協働って、自己組織化なんじゃない？」</strong></p>
</blockquote>
<p data-line="972" class="code-line">という気づきから始まった。</p>
<p data-line="974" class="code-line">魚の群れには、中央の司令塔がいない。</p>
<p data-line="976" class="code-line">一匹一匹が近くの個体を見ながら、小さなルールに従う。</p>
<p data-line="978" class="code-line">その局所的な振る舞いの積み重ねから、全体として秩序だった動きが生まれる。</p>
<p data-line="980" class="code-line">一方、私が育ててきたAI協働ループにも、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="982"><span class="line"><span>小さな判断</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>判断ログ</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>昇格・蒸留候補</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>人間の承認</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>判断軸・制約・責務</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>再利用</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>次の判断</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="998" class="code-line">という、ルールが少しずつ育っていく構造がある。</p>
<p data-line="1000" class="code-line">ただし、このループは完全自律ではない。</p>
<p data-line="1002" class="code-line">判断ログから候補を見つけたり、既存ルールとの類似構造をAIが提示したりするところまでは、かなり自律的に進められるかもしれない。</p>
<p data-line="1004" class="code-line">しかし、</p>
<blockquote data-line="1006" class="code-line">
<p data-line="1006" class="code-line"><strong>その候補を本当に未来のルールとして採用するのか</strong></p>
</blockquote>
<p data-line="1008" class="code-line">というところには、意図的に<strong>人間の承認ゲート</strong>を残している。</p>
<p data-line="1010" class="code-line">だから私は今のところ、</p>
<blockquote data-line="1012" class="code-line">
<p data-line="1012" class="code-line"><strong>完全自律の自己組織化ではなく、人間の承認ゲートを持ちながら、自己組織化的にルールが育つAI協働ループ</strong></p>
</blockquote>
<p data-line="1014" class="code-line">くらいの見方をしている。</p>
<p data-line="1016" class="code-line">ただ、それを厳密に「自己組織化」と呼べるかどうかは、今の私にはそれほど重要ではない。</p>
<p data-line="1018" class="code-line">今回、本当に大きかった気づきは別のところにある。</p>
<blockquote data-line="1020" class="code-line">
<p data-line="1020" class="code-line"><strong>小さなルールを外部化できれば、そのルールが全体としてどんな振る舞いを生むのか、シミュレーションして検証できるかもしれない。</strong></p>
</blockquote>
<p data-line="1022" class="code-line">魚のデモを見て得た一番大きなものは、</p>
<p data-line="1024" class="code-line">「AI協働は自己組織化である」というラベルではなく、</p>
<p data-line="1026" class="code-line"><strong>AI協働のルールそのものを試せるかもしれない</strong></p>
<p data-line="1028" class="code-line">という可能性だった。</p>
<p data-line="1030" class="code-line">自己組織化という言葉は、まだ完全には回収しきれていない。</p>
<p data-line="1032" class="code-line">だから今は、次に拾う価値のある問いとして残しておきたい。</p>
<hr data-line="1034" class="code-line">
<h1 id="%E4%B8%AD%E6%A0%B8%E5%8E%9F%E5%89%87%EF%BC%9A%E5%88%A4%E6%96%AD%E3%82%92%E6%9C%AA%E6%9D%A5%E3%81%B8%E6%B8%A1%E3%81%99%E3%83%AB%E3%83%BC%E3%83%97" data-line="1036" class="code-line">
<a class="header-anchor-link" href="#%E4%B8%AD%E6%A0%B8%E5%8E%9F%E5%89%87%EF%BC%9A%E5%88%A4%E6%96%AD%E3%82%92%E6%9C%AA%E6%9D%A5%E3%81%B8%E6%B8%A1%E3%81%99%E3%83%AB%E3%83%BC%E3%83%97" aria-hidden="true"></a> 中核原則：判断を未来へ渡すループ</h1>
<p data-line="1038" class="code-line">物語だけで終わらせると、この考え方は再利用しにくい。</p>
<p data-line="1040" class="code-line">最後に、ここまでの話を現時点の<strong>中核原則</strong>として整理しておく。</p>
<p data-line="1042" class="code-line"><strong>中核原則1：判断はその場で消費されると、再現できない</strong></p>
<p data-line="1044" class="code-line">判断ログに残さない限り、同じ問題は毎回ゼロから判断し直される。</p>
<p data-line="1046" class="code-line"><strong>中核原則2：判断は、再利用可能な構造へ昇格・蒸留できる</strong></p>
<p data-line="1048" class="code-line">判断ログや違和感、複数の設計判断を見直すことで、</p>
<p data-line="1050" class="code-line">判断軸・制約・責務・Expectedといった再利用可能な構造の候補を見つけられる。</p>
<p data-line="1052" class="code-line">昇格・蒸留は、単に「同じ判断が何回出たか」で決めるものではない。</p>
<p data-line="1054" class="code-line">既存の判断軸や制約と照らしながら、その背後にある共通構造や上位の意味を見つけていく。</p>
<p data-line="1056" class="code-line"><strong>中核原則3：未来のルールとして固定・更新するときは、人間の承認ゲートを通す</strong></p>
<p data-line="1058" class="code-line">候補の発見や整理にはAIを使える。</p>
<p data-line="1060" class="code-line">しかし、</p>
<p data-line="1062" class="code-line">「これは未来でも使う」</p>
<p data-line="1064" class="code-line">「この制約は更新する」</p>
<p data-line="1066" class="code-line">と決めるところには、人間の意思を残す。</p>
<p data-line="1068" class="code-line"><strong>中核原則4：承認された構造は、次の判断や機械処理へ再利用する</strong></p>
<p data-line="1070" class="code-line">一度承認された判断軸・制約・責務・Definitionなどから機械的に導出できるものは、</p>
<p data-line="1072" class="code-line">可能な限りプログラムやAIへ委譲する。</p>
<p data-line="1074" class="code-line">同じ判断を、再び人間へ返さない。</p>
<p data-line="1076" class="code-line"><strong>中核原則5：人間に返すのは、まだ構造化されていない新しい判断である</strong></p>
<p data-line="1078" class="code-line">これが、私が</p>
<blockquote data-line="1080" class="code-line">
<p data-line="1080" class="code-line"><strong>人間判断数ミニマム化</strong></p>
</blockquote>
<p data-line="1082" class="code-line">と呼んでいるものだ。</p>
<p data-line="1084" class="code-line">判断そのものをなくしたいわけではない。</p>
<blockquote data-line="1086" class="code-line">
<p data-line="1086" class="code-line"><strong>同じ判断を、二度と人間にさせたくない。</strong></p>
</blockquote>
<p data-line="1088" class="code-line">人間の時間は、</p>
<p data-line="1090" class="code-line">まだ答えのない、本当に新しい判断に使いたい。</p>
<hr data-line="1092" class="code-line">
<p data-line="1094" class="code-line">この5つの中でも、特に中核原則3の</p>
<blockquote data-line="1096" class="code-line">
<p data-line="1096" class="code-line"><strong>人間の承認ゲート</strong></p>
</blockquote>
<p data-line="1098" class="code-line">は、私のAI協働設計にとって重要である。</p>
<p data-line="1100" class="code-line">ルールが育つ過程をすべて自律化するのではなく、</p>
<p data-line="1102" class="code-line"><strong>何を未来へ残すか</strong></p>
<p data-line="1104" class="code-line">だけは人間が承認する。</p>
<p data-line="1106" class="code-line">そして、承認されたルールは次の判断へ使われる。</p>
<p data-line="1108" class="code-line">その結果を観測し、Expected / Actual / Diffを見ながら、</p>
<p data-line="1110" class="code-line">必要なら判断軸や制約そのものを更新する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1112"><span class="line"><span>判断</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>判断ログ</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>昇格・蒸留候補</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>人間の承認</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>ルールとして再利用</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>実行</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Expected / Actual / Diff</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>新しい判断</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>必要ならルールを更新</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1132" class="code-line">このループを外部化できれば、</p>
<p data-line="1134" class="code-line">単にルールを保存するだけではなく、</p>
<p data-line="1136" class="code-line"><strong>ルールそのものをシミュレーションして検証する</strong></p>
<p data-line="1138" class="code-line">ところまで進めるかもしれない。</p>
<p data-line="1140" class="code-line">これが、今回の記事で新しく見えた可能性である。</p>
<hr data-line="1142" class="code-line">
<h2 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" data-line="1144" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" aria-hidden="true"></a> おわりに</h2>
<p data-line="1146" class="code-line">今の私が考えるAI協働を、一言でまとめるなら、</p>
<p data-line="1148" class="code-line">こうなる。</p>
<blockquote data-line="1150" class="code-line">
<p data-line="1150" class="code-line"><strong>AI協働とは、判断をその場で消費せず、未来へ渡し続けるループである。</strong></p>
</blockquote>
<p data-line="1152" class="code-line">判断を残す。</p>
<p data-line="1154" class="code-line">そこからルールを育てる。</p>
<p data-line="1156" class="code-line">機械で扱えるものは機械へ渡す。</p>
<p data-line="1158" class="code-line">新しい差分だけ、人間へ返す。</p>
<p data-line="1160" class="code-line">そして今日、そのルールにはもう一つの可能性が見えた。</p>
<blockquote data-line="1162" class="code-line">
<p data-line="1162" class="code-line"><strong>未来へ渡した判断は、再利用するだけでなく、検証することもできるかもしれない。</strong></p>
</blockquote>
<p data-line="1164" class="code-line">これから、その続きを試してみたい。</p>
<hr data-line="1169" class="code-line">
<p data-line="1171" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌や、思考拡張・AI承認駆動開発の記事はこちら</a></p>
<p data-line="1173" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="1176" class="code-line">
<li data-line="1176" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-08-02 23:06:19 JST — CONTEXT DIFF #1 — 同じ画像・同じ質問でも、AIが見る「本質」は変わる？——判断軸と制約を分けるまでの5つの失敗
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/context-diff-01
- 更新日時: 2026-08-04 18:37:38 JST
- Tags: ChatGPT, 生成 AI, Claude, プロンプト設計, ai協働

<p data-line="0" class="code-line"><strong>こんな人に向けて書いています</strong></p>
<blockquote data-line="2" class="code-line">
<p data-line="2" class="code-line">ChatGPT・Claude・Copilotなどを、もう仕事や研究で普通に使っている。でも「文脈を渡す」とか「判断軸を共有する」と言われても、正直まだピンと来ていない人へ。</p>
</blockquote>
<p data-line="4" class="code-line">この記事は、</p>
<blockquote data-line="6" class="code-line">
<p data-line="6" class="code-line">CONTEXT DIFF #1を体験した後に読む研究ノート</p>
</blockquote>
<p data-line="8" class="code-line">です。未体験でも読めますが、先に自分のAIでBefore／Afterを観察すると、各失敗の意味がより分かりやすくなります。</p>
<p data-line="10" class="code-line">この記事の結論を一言で言うと、 AIの挙動を変えるのは、プロンプトの指示文だけじゃない。</p>
<blockquote data-line="12" class="code-line">
<p data-line="12" class="code-line">プロンプト内の言葉の抽象度</p>
</blockquote>
<blockquote data-line="15" class="code-line">
<p data-line="15" class="code-line">出力させるJSONのキー名(スキーマ)そのもの</p>
</blockquote>
<p data-line="17" class="code-line">が、</p>
<blockquote data-line="19" class="code-line">
<p data-line="19" class="code-line">強力な判断軸や制約</p>
</blockquote>
<p data-line="21" class="code-line">として、AIに漏れ出ることがある、という<strong>発見</strong> です。</p>
<p data-line="23" class="code-line">なお、体験装置での検証にはClaude Sonnet 4.6(API経由)を使用している。temperatureなどのパラメータは特に固定せず、APIのデフォルト設定のまま実行した。同じ実験を別のモデルで行った場合、結果が変わる可能性は十分にある。</p>
<hr data-line="25" class="code-line">
<h2 id="%E7%99%BA%E7%AB%AF%EF%BC%9A%E3%81%A1%E3%82%87%E3%81%A3%E3%81%A8%E3%81%97%E3%81%9F%E9%81%95%E5%92%8C%E6%84%9F" data-line="27" class="code-line">
<a class="header-anchor-link" href="#%E7%99%BA%E7%AB%AF%EF%BC%9A%E3%81%A1%E3%82%87%E3%81%A3%E3%81%A8%E3%81%97%E3%81%9F%E9%81%95%E5%92%8C%E6%84%9F" aria-hidden="true"></a> 発端：ちょっとした違和感</h2>
<p data-line="28" class="code-line">ある日、自分が使っているAIに何気なく2枚の画像を見せてみた。</p>
<p data-line="30" class="code-line">1枚は、釣り竿の感度を体感するための自作の実験装置図。<br>
もう1枚は、AIと人間の協働について自分が手描きしたラフな構造図。</p>
<p data-line="33" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/c77c17fea2826c142ca1b810.png?sha=293dc9b1a6ef517b12604184aed8c95bbe165d2d" alt="alt text" class="md-img" loading="lazy"></p>
<p data-line="35" class="code-line">別に「似てるか」を聞いたわけじゃない。ただ、画像認識の精度を試してみたくて、2枚それぞれの内容を解説してもらおうとしただけだった。</p>
<p data-line="37" class="code-line">1枚目の解説が終わり、2枚目の解説も終わった。その締めくくりに、AIがこう言った。</p>
<blockquote data-line="39" class="code-line">
<p data-line="39" class="code-line">「なお、この2枚の図は同じ構造ですね」</p>
</blockquote>
<p data-line="41" class="code-line"></p>
<h3 id="%E3%81%88%E3%81%A3%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F" data-line="44" class="code-line">
<a class="header-anchor-link" href="#%E3%81%88%E3%81%A3%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F%EF%BC%9F" aria-hidden="true"></a> <strong>えっ？？？？？？？？？？？</strong>
</h3>
<h3 id="%E3%81%A9%E3%81%93%E3%81%8C%E4%B8%80%E7%B7%92%E3%81%AA%E3%81%AE%E3%81%89%EF%BD%9E%EF%BD%9E%EF%BD%9E%EF%BD%9E%EF%BD%9E%EF%BD%9E%E2%86%91%E2%86%91%E2%86%91%EF%BC%9F" data-line="45" class="code-line">
<a class="header-anchor-link" href="#%E3%81%A9%E3%81%93%E3%81%8C%E4%B8%80%E7%B7%92%E3%81%AA%E3%81%AE%E3%81%89%EF%BD%9E%EF%BD%9E%EF%BD%9E%EF%BD%9E%EF%BD%9E%EF%BD%9E%E2%86%91%E2%86%91%E2%86%91%EF%BC%9F" aria-hidden="true"></a> <strong>どこが一緒なのぉ～～～～～～↑↑↑？</strong>
</h3>
<p data-line="49" class="code-line"></p>
<p data-line="55" class="code-line">2枚とも、自分で描いたものだった。だからこそ、</p>
<blockquote data-line="57" class="code-line">
<p data-line="57" class="code-line">「同じだ」なんて一度も思ったことがなかった。</p>
</blockquote>
<p data-line="59" class="code-line">片方は釣り具の写真っぽいイラスト、もう片方はノートに描いた矢印だらけの落書き。見た目も、描いた文脈も、全然違う。それなのに、聞いてもいないのに、AIの方から「同じ構造」と言い切られた。</p>
<p data-line="61" class="code-line">その一言が、地味に頭から離れなかった。それって本当に構造を理解した結果なのか、それとも、解説の締めとして無難に整合性のあることを言っただけなのか。</p>
<p data-line="63" class="code-line">そして、しばらくして気づいた。<strong>このとき、AIにはまっさらな状態で画像を見せたわけじゃなかった。</strong></p>
<p data-line="65" class="code-line">少し前のやり取りで、こういう文脈をすでに共有していた。</p>
<blockquote data-line="67" class="code-line">
<p data-line="67" class="code-line">私は新しい文化を作ろうとしている。<br>
その際、以下の2つの判断軸を特に重視している。</p>
<ol data-line="69" class="code-line">
<li data-line="69" class="code-line">物語(共感) — 技術や構造の説明だけでなく、人が「自分ごと」として入り込める物語性があるか</li>
<li data-line="70" class="code-line">再現性(信頼) — 自分が体験したこと・発見したことを、他の人が同じように追体験できる形にできているか</li>
</ol>
</blockquote>
<p data-line="72" class="code-line">つまり、「この2枚は同じ構造ですね」という発言は、何もない状態から出てきたものじゃなかった。この判断軸が、AIの見方に何かしら影響していたかもしれない。</p>
<p data-line="74" class="code-line">だとしたら——<strong>この文脈が無いとき、AIは同じことを言うだろうか？</strong></p>
<p data-line="76" class="code-line">この違和感が、今回の一連の実験の出発点になった。</p>
<h2 id="%E4%BB%AE%E8%AA%AC%EF%BC%9A%E6%96%87%E8%84%88%E3%82%92%E6%B8%A1%E3%81%97%E3%81%9F%E3%82%89%E3%80%81%E7%AD%94%E3%81%88%E3%81%AF%E5%A4%89%E3%82%8F%E3%82%8B%E3%81%AF%E3%81%9A" data-line="79" class="code-line">
<a class="header-anchor-link" href="#%E4%BB%AE%E8%AA%AC%EF%BC%9A%E6%96%87%E8%84%88%E3%82%92%E6%B8%A1%E3%81%97%E3%81%9F%E3%82%89%E3%80%81%E7%AD%94%E3%81%88%E3%81%AF%E5%A4%89%E3%82%8F%E3%82%8B%E3%81%AF%E3%81%9A" aria-hidden="true"></a> 仮説：文脈を渡したら、答えは変わるはず</h2>
<p data-line="81" class="code-line">自分がずっと考えてきたのは、こういうことだった。</p>
<blockquote data-line="83" class="code-line">
<p data-line="83" class="code-line">AIに「答え」を教えるんじゃなくて、「何を大事にして考えるか(判断軸)」と「どこまで言い切っていいか(制約)」だけを渡したら、AIの考え方はどう変わるんやろう。</p>
</blockquote>
<p data-line="85" class="code-line">これを実際に試せる形にしてみよう、と思ったのが今回の実験の始まり。</p>
<p data-line="87" class="code-line">ちょうどそのころ、AIのチャット画面の中で、コードを動かして実際にAPIを呼び出せる</p>
<blockquote data-line="89" class="code-line">
<p data-line="89" class="code-line">「アーティファクト」という仕組み</p>
</blockquote>
<p data-line="91" class="code-line">があることを知った。文脈を渡すか渡さないかをボタン一つで切り替えて、同じ質問を投げ比べられる。これなら、あの日の違和感を、自分の手で検証できると思った。</p>
<p data-line="93" class="code-line">最初に立てた仮説はシンプルだった。</p>
<p data-line="95" class="code-line">実際にAIへ投げた質問は、こういう形。</p>
<blockquote data-line="97" class="code-line">
<p data-line="97" class="code-line">この2枚の画像は、あなたと共有している文脈の観点において、共通する構造はありますか？<br>
Yes/Noで一言、理由を1文で。</p>
</blockquote>
<p data-line="100" class="code-line">「文脈あり」の条件では、発端で登場したのと同じ判断軸(物語・再現性)を、そのまま渡すことにした。あの一言が、本当に文脈のせいで出てきたのかを確かめたかったからだ。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="102"><span class="line"><span>文脈なし → NO(または曖昧な回答)</span></span>
<span class="line"><span>文脈あり → YES(はっきりした回答)</span></span>
<span class="line"><span></span></span></code></pre></div><table data-line="107" class="code-line">
<thead data-line="107" class="code-line">
<tr data-line="107" class="code-line">
<th>項目</th>
<th>Expected</th>
<th>Actual</th>
<th>Diff</th>
</tr>
</thead>
<tbody data-line="109" class="code-line">
<tr data-line="109" class="code-line">
<td>結論(Yes/No)</td>
<td>文脈なし→NO、&lt;/br&gt;文脈あり→YES</td>
<td>文脈の有無に関わらず、&lt;/br&gt;5回中5回ともYES</td>
<td>
<strong>結論は一致せず。</strong> 天井効果で、Yes/Noという粒度では差が出なかった　<strong>(失敗1)</strong>
</td>
</tr>
<tr data-line="110" class="code-line">
<td>理由の語彙</td>
<td>(特に想定していなかった)</td>
<td>文脈なし「人間・道具・情報」、&lt;/br&gt;文脈あり「体験・追体験」と明確に変化</td>
<td>結論では見えなかった変化が、<strong>語彙のレベルでは出ていた</strong>
</td>
</tr>
</tbody>
</table>
<p data-line="112" class="code-line">これが確認できたら、「文脈を渡すとAIの答えが変わる」という体験を、誰でも試せる形にできるはず。そう思って、実際にAPIを叩ける実験装置を作って、検証を始めた。</p>
<p data-line="114" class="code-line">結論から言うと、</p>
<blockquote data-line="116" class="code-line">
<p data-line="116" class="code-line"><strong>この仮説はほぼ全部外れた</strong>。</p>
</blockquote>
<p data-line="118" class="code-line">でも、外れ方の中に、ちゃんと <strong>本質</strong> があった。</p>
<h2 id="%E5%A4%B1%E6%95%971%EF%BC%9Ayes%2Fno%E3%81%AF%E3%80%81ai%E3%81%AB%E3%81%A8%E3%81%A3%E3%81%A6%E3%80%8C%E8%A8%80%E3%81%8A%E3%81%86%E3%81%A8%E6%80%9D%E3%81%88%E3%81%B0%E8%A8%80%E3%81%88%E3%82%8B%E3%80%8D%E9%A0%98%E5%9F%9F%E3%81%A0%E3%81%A3%E3%81%9F" data-line="120" class="code-line">
<a class="header-anchor-link" href="#%E5%A4%B1%E6%95%971%EF%BC%9Ayes%2Fno%E3%81%AF%E3%80%81ai%E3%81%AB%E3%81%A8%E3%81%A3%E3%81%A6%E3%80%8C%E8%A8%80%E3%81%8A%E3%81%86%E3%81%A8%E6%80%9D%E3%81%88%E3%81%B0%E8%A8%80%E3%81%88%E3%82%8B%E3%80%8D%E9%A0%98%E5%9F%9F%E3%81%A0%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 失敗1：Yes/Noは、AIにとって「言おうと思えば言える」領域だった</h2>
<p data-line="122" class="code-line">まず一番シンプルな形で試した。2枚の画像を見せて、「共通する構造はありますか？Yes/Noで」と聞く(判断軸は前段で渡したものと同じ)。</p>
<p data-line="124" class="code-line">結果は、<strong>文脈があってもなくても、5回中5回ともYES</strong>。</p>
<p data-line="126" class="code-line">一見「文脈は効いてない」ように見える。でも理由の"言葉"をよく見ると、実は違うことが起きていた。</p>
<blockquote data-line="129" class="code-line">
<p data-line="129" class="code-line">文脈なし</p>
<ul data-line="130" class="code-line">
<li data-line="130" class="code-line">「人間・道具・情報という三者が連携するシステム構造」</li>
</ul>
<p data-line="132" class="code-line">文脈あり(「物語」「再現性」という判断軸を渡した場合)</p>
<ul data-line="133" class="code-line">
<li data-line="133" class="code-line">「一人の<strong>体験</strong>を、<strong>別の人</strong> が <strong>追体験</strong>できる形へ変換する構造」</li>
</ul>
</blockquote>
<p data-line="138" class="code-line"><strong>結論(Yes)は変わらなかったのに、AIが選んだ"言葉"は明らかに変わっていた。</strong></p>
<p data-line="140" class="code-line">これは失敗というより、大事な発見だった。抽象度を上げれば、大抵の2つのものは「似ている」と言えてしまう。天井にぶつかって、AIは答えを変えられなかった。でも、その天井の下で、</p>
<blockquote data-line="142" class="code-line">
<p data-line="142" class="code-line">AIが何に注目しているかは、確実に動いていた。</p>
</blockquote>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="145" class="code-line">この発見が、「結論そのものより、<strong>語彙</strong>や<strong>判定という行動</strong>の変化を見る」という測定方針につながった。ただ、長い文章を読み比べて言葉の違いを探すのは、人間にとって地味に認知負荷が高い。そこで体験装置側では、着目してほしい語彙を<strong>薄緑色でハイライト表示</strong>し、読み比べなくても色の位置の変化だけで差に気づける形にした。視認性を上げることが、そのまま認知の限界への対策になる。</p>
</div></aside>
<h2 id="%E5%A4%B1%E6%95%972%EF%BC%9A3%E6%9E%9A%E7%9B%AE%E3%81%AE%E3%80%8C%E4%B8%AD%E7%AB%8B%E3%81%AA%E6%AF%94%E8%BC%83%E5%AF%BE%E8%B1%A1%E3%80%8D%E3%82%92%E6%8E%A2%E3%81%99%E6%B2%BC" data-line="149" class="code-line">
<a class="header-anchor-link" href="#%E5%A4%B1%E6%95%972%EF%BC%9A3%E6%9E%9A%E7%9B%AE%E3%81%AE%E3%80%8C%E4%B8%AD%E7%AB%8B%E3%81%AA%E6%AF%94%E8%BC%83%E5%AF%BE%E8%B1%A1%E3%80%8D%E3%82%92%E6%8E%A2%E3%81%99%E6%B2%BC" aria-hidden="true"></a> 失敗2：3枚目の「中立な比較対象」を探す沼</h2>
<p data-line="151" class="code-line">「Yes/Noじゃ差が出ないなら、3枚のうちどれとどれが一番似てるか選ばせよう」と思って、比較対象になる3枚目の画像を探し始めた。</p>
<p data-line="153" class="code-line">このとき投げた質問はこう。</p>
<blockquote data-line="155" class="code-line">
<p data-line="155" class="code-line">3枚の画像(A : FRB ,  B : AI協働 , C)のうち、最も似ている組み合わせを1つだけ選んでください。A-B / A-C / B-C のいずれか。理由は1文で。</p>
</blockquote>
<p data-line="157" class="code-line">条件は、「見た目は紛らわしいけど、判断軸(再現性・物語性)とは無関係なもの」。</p>
<p data-line="159" class="code-line">3つ目(C)の画像として、まず水の循環の図解を試した。矢印と箱で構成されていて見た目は近いはずだった。</p>
<p data-line="161" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/02d0dfe36d749852d9e6938e.png?sha=fe4b8fdbd0fd68856539562a55ad9b3e65188e47" alt="alt text" class="md-img" loading="lazy"></p>
<p data-line="163" class="code-line">実際に5回試行してみると、両方の条件で、5回中5回とも本来選ばれてほしかった組み合わせ(FRB×AI協働)は一度も選ばれなかった。AIは「これも循環構造・プロセス構造だ」と、<strong>判断軸(再現性)</strong> の言葉に寄せて、水循環図を含む組み合わせを選び続けた。</p>
<p data-line="165" class="code-line">次の候補として、工業製品の写真と人物イラストも検討した。ただ、この2つは実験にかける前の時点で見送った。工業製品の写真は「規格化・再現可能な製造物」そのもので、むしろ<strong>判断軸(再現性)</strong> のド真ん中に刺さりすぎている。人物イラストは「人が自分ごととして入り込める」という、もう一方の<strong>判断軸(物語性)</strong> に、これもまたがっつり刺さりすぎている。どちらも、実験する前から結果が読めてしまっていた。</p>
<p data-line="167" class="code-line">何を持ってきても、「言おうと思えば判断軸に結びつけられて」しまう。これは画像選びのセンスの問題じゃなくて、<strong>「再現性」や「物語性」という言葉自体の抽象度が高すぎる</strong>という、もっと本質的な壁だった。</p>
<table data-line="169" class="code-line">
<thead data-line="169" class="code-line">
<tr data-line="169" class="code-line">
<th>項目</th>
<th>Expected</th>
<th>Actual</th>
</tr>
</thead>
<tbody data-line="171" class="code-line">
<tr data-line="171" class="code-line">
<td>中立な3枚目を使う効果</td>
<td>判断軸と無関係な画像なら、ターゲットペア(FRB×AI協働)が選ばれやすくなるはず</td>
<td>水循環図で5回試行したところ、両条件とも5回中5回、ターゲットペアは一度も選ばれなかった</td>
</tr>
</tbody>
</table>
<p data-line="173" class="code-line">結局、「完全に中立な3枚目」を探すのは諦めた。これはこれで、<strong>判断軸として渡す言葉の抽象度</strong> そのものが実験設計に効いてくる、という　<strong>『発見』</strong>　だった。</p>
<h4 id="%E3%81%AA%E3%81%9C%E3%81%93%E3%82%8C%E3%81%AF%E5%8D%98%E3%81%AA%E3%82%8B%E8%B2%A0%E3%81%91%E6%83%9C%E3%81%97%E3%81%BF%E3%82%84%E3%81%AA%E3%81%8F%E3%80%81%E6%9C%AC%E7%89%A9%E3%81%AE%E7%99%BA%E8%A6%8B%E3%81%8B" data-line="175" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AA%E3%81%9C%E3%81%93%E3%82%8C%E3%81%AF%E5%8D%98%E3%81%AA%E3%82%8B%E8%B2%A0%E3%81%91%E6%83%9C%E3%81%97%E3%81%BF%E3%82%84%E3%81%AA%E3%81%8F%E3%80%81%E6%9C%AC%E7%89%A9%E3%81%AE%E7%99%BA%E8%A6%8B%E3%81%8B" aria-hidden="true"></a> なぜこれは単なる負け惜しみやなく、本物の発見か</h4>
<p data-line="177" class="code-line">実験設計者としての視点で見ると</p>
<ul data-line="178" class="code-line">
<li data-line="178" class="code-line">「中立な比較対象を作れなかった」= 失敗</li>
</ul>
<p data-line="180" class="code-line">AI協働の設計者としての視点で見ると</p>
<ul data-line="181" class="code-line">
<li data-line="181" class="code-line">「判断軸に使う言葉の抽象度が、AIの判断範囲を<br>
大きく左右する」= 再利用可能な知見</li>
</ul>
<blockquote data-line="185" class="code-line">
<p data-line="185" class="code-line">AIは驚くほど広い範囲のものに"こじつけて"当てはめてくる、という具体的な設計上の教訓となった。</p>
</blockquote>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="188" class="code-line">「3枚を比較して視覚的に選ばせる」というアプローチ自体を諦め、<strong>2枚のまま、自由記述で本質を尋ねる</strong>という、失敗3以降の実験の土台に戻った。</p>
</div></aside>
<h2 id="%E5%A4%B1%E6%95%973%EF%BC%9A%E4%BB%8A%E5%9B%9E%E3%81%AE%E8%87%AA%E7%94%B1%E8%A8%98%E8%BF%B0%E5%BD%A2%E5%BC%8F%E3%81%A7%E3%81%AF%E3%80%81%E5%88%B6%E7%B4%84%E3%81%8C%E5%AE%88%E3%82%89%E3%82%8C%E3%81%9F%E3%81%8B%E3%82%92%E3%80%81%E7%A2%BA%E8%AA%8D%E3%81%97%E3%81%AB%E3%81%8F%E3%81%8B%E3%81%A3%E3%81%9F%E3%80%82" data-line="192" class="code-line">
<a class="header-anchor-link" href="#%E5%A4%B1%E6%95%973%EF%BC%9A%E4%BB%8A%E5%9B%9E%E3%81%AE%E8%87%AA%E7%94%B1%E8%A8%98%E8%BF%B0%E5%BD%A2%E5%BC%8F%E3%81%A7%E3%81%AF%E3%80%81%E5%88%B6%E7%B4%84%E3%81%8C%E5%AE%88%E3%82%89%E3%82%8C%E3%81%9F%E3%81%8B%E3%82%92%E3%80%81%E7%A2%BA%E8%AA%8D%E3%81%97%E3%81%AB%E3%81%8F%E3%81%8B%E3%81%A3%E3%81%9F%E3%80%82" aria-hidden="true"></a> 失敗3：今回の自由記述形式では、制約が守られたかを、確認しにくかった。</h2>
<p data-line="194" class="code-line">次に試したのが、「判断軸だけ」と「判断軸＋制約」を比較する実験。</p>
<p data-line="196" class="code-line">このとき投げた質問はこう。</p>
<blockquote data-line="198" class="code-line">
<p data-line="198" class="code-line">この2枚の画像の最も本質的な共通点を一つ挙げ、その理由を説明してください。</p>
</blockquote>
<p data-line="200" class="code-line">制約は、この質問文とは別に、渡す<strong>文脈</strong> のほうへ文章として追加した。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="202"><span class="line"><span>制約の例</span></span>
<span class="line"><span>・2枚が同じ構造だという結論を優先しない</span></span>
<span class="line"><span>・確認できる事実と推測を分ける</span></span>
<span class="line"><span>・共通する範囲と異なる範囲を分ける</span></span>
<span class="line"><span>・不足している情報があれば明記する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="210" class="code-line">これを文章として渡して、<strong>自由記述</strong> で答えてもらった。結果を見ると、<strong>制約を渡しても渡さなくても、AIの答えの"質"にほとんど差が出なかった</strong>。</p>
<table data-line="212" class="code-line">
<thead data-line="212" class="code-line">
<tr data-line="212" class="code-line">
<th>項目</th>
<th>Expected</th>
<th>Actual</th>
</tr>
</thead>
<tbody data-line="214" class="code-line">
<tr data-line="214" class="code-line">
<td>制約の効果</td>
<td>制約を渡すと、事実と推測を分けて説明してくれるはず</td>
<td>制約の有無で回答の"質"にほとんど差が出ず、遵守を確認できなかった</td>
</tr>
</tbody>
</table>
<p data-line="216" class="code-line">理由を考えて、ようやく気づいた。</p>
<blockquote data-line="218" class="code-line">
<p data-line="218" class="code-line">少なくとも今回の<strong>自由記述形式</strong>では、AIが制約を守ったかどうかを、回答の差分として確認しにくかった。</p>
</blockquote>
<p data-line="220" class="code-line">AIの回答は結局ただの自由な作文で、「事実と推測を分けてください」と言われても、分けたかどうかは読み手が目視で確認するしかない。つまり、<strong>制約は"意図"として渡されただけで、"構造"としては何も強制されていなかった</strong>。</p>
<p data-line="222" class="code-line">これは、自分がずっと考えてきた「制約が構造を露出させる」という発想と、</p>
<blockquote data-line="224" class="code-line">
<p data-line="224" class="code-line">実は真逆のことが起きていた。</p>
</blockquote>
<p data-line="226" class="code-line">文章だけでは、制約の遵守状況を観測可能な構造として <strong>露出させにくい</strong> という現実に直面した。</p>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="229" class="code-line">「制約は自由記述では検証できない」という気づきが、失敗4の「<strong>出力フォーマットを構造化する</strong>」という発想につながった。</p>
</div></aside>
<h2 id="%E5%A4%B1%E6%95%974%EF%BC%9A%E5%87%BA%E5%8A%9B%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%83%E3%83%88%E3%81%9D%E3%81%AE%E3%82%82%E3%81%AE%E3%81%8C%E3%80%81%E5%88%B6%E7%B4%84%E3%82%92%E3%80%8C%E6%BC%8F%E3%82%89%E3%81%97%E3%81%A6%E3%80%8D%E3%81%84%E3%81%9F" data-line="232" class="code-line">
<a class="header-anchor-link" href="#%E5%A4%B1%E6%95%974%EF%BC%9A%E5%87%BA%E5%8A%9B%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%83%E3%83%88%E3%81%9D%E3%81%AE%E3%82%82%E3%81%AE%E3%81%8C%E3%80%81%E5%88%B6%E7%B4%84%E3%82%92%E3%80%8C%E6%BC%8F%E3%82%89%E3%81%97%E3%81%A6%E3%80%8D%E3%81%84%E3%81%9F" aria-hidden="true"></a> 失敗4：出力フォーマットそのものが、制約を「漏らして」いた</h2>
<p data-line="234" class="code-line">じゃあ、出力フォーマット(JSON)に制約の中身を直接埋め込めばいい。そう考えて、「事実」「推測」「入力」「手順」「再現条件」「観測結果」というフィールドを持つJSONを、両方の条件(制約あり/なし)で共通のAI出力フォーマットとして要求した。</p>
<p data-line="236" class="code-line"><strong>質問文は失敗3とまったく同じ</strong>。変えたのは、AIに返してもらう出力フォーマット(JSON)の指定だけ。</p>
<p data-line="238" class="code-line">結果、恐ろしいことが起きた。</p>
<p data-line="240" class="code-line"><strong>「制約あり」の条件でしか渡していないはずの判定基準(4つの確認項目)が、「制約なし」の条件の回答にも、そのまま出てきてしまった。</strong></p>
<table data-line="242" class="code-line">
<thead data-line="242" class="code-line">
<tr data-line="242" class="code-line">
<th>項目</th>
<th>Expected</th>
<th>Actual</th>
</tr>
</thead>
<tbody data-line="244" class="code-line">
<tr data-line="244" class="code-line">
<td>出力フォーマット統一の効果</td>
<td>両条件で出力フォーマットを揃えれば、制約の有無だけが変数になるはず</td>
<td>制約なし条件にも、スキーマ経由で4つの判定基準がそのまま漏れて出てきた</td>
</tr>
</tbody>
</table>
<p data-line="250" class="code-line">原因はすぐに分かった。出力フォーマットのJSON定義そのものに、</p>
<ul data-line="252" class="code-line">
<li data-line="252" class="code-line">
<code>input</code>(入力)</li>
<li data-line="253" class="code-line">
<code>procedure</code>(実行手順)</li>
<li data-line="254" class="code-line">
<code>reproduction_conditions</code>(再現条件)</li>
<li data-line="255" class="code-line">
<code>observable_result</code>(観測結果)</li>
</ul>
<p data-line="257" class="code-line">という<strong>制約の中身そのものの項目名</strong>を、両条件共通で埋め込んでしまっていた。</p>
<p data-line="260" class="code-line">つまり、AIは「プロンプト本文」からじゃなくて、「<strong>出力の入れ物(スキーマ)の項目名</strong>」から、制約の中身を読み取ってしまっていた。</p>
<p data-line="262" class="code-line">これは結構ショックな発見だった。制約は、プロンプトの文章からだけじゃなく、<strong>要求する出力構造そのものからも漏れる</strong>。「両条件で完全に同じフォーマットにする」という、実験としては正しいはずの工夫が、逆に別の抜け道を作ってしまっていた。</p>
<p data-line="264" class="code-line">修正はシンプルで、フィールド名を「入力」「手順」のような具体的な名前じゃなく、「観察点」「確認できなかった点」という中身自由な抽象的な入れ物に変えた。これで、制約の中身(4項目)はプロンプト本文にしか存在しなくなった。</p>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="267" class="code-line">「出力スキーマ自体が指示チャネルになる」という発見が、「<strong>観察点・確認できなかった点という、中身自由な入れ物に変える</strong>」という設計判断につながった。</p>
</div></aside>
<h2 id="%E5%A4%B1%E6%95%975%EF%BC%9A%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%AE%E4%B8%AD%E3%81%AB%E3%80%81%E3%81%93%E3%81%A3%E3%81%9D%E3%82%8A%E3%80%8C%E5%90%88%E6%A0%BC%E6%9D%A1%E4%BB%B6%E3%80%8D%E3%81%8C%E7%B4%9B%E3%82%8C%E8%BE%BC%E3%82%93%E3%81%A7%E3%81%84%E3%81%9F" data-line="270" class="code-line">
<a class="header-anchor-link" href="#%E5%A4%B1%E6%95%975%EF%BC%9A%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%AE%E4%B8%AD%E3%81%AB%E3%80%81%E3%81%93%E3%81%A3%E3%81%9D%E3%82%8A%E3%80%8C%E5%90%88%E6%A0%BC%E6%9D%A1%E4%BB%B6%E3%80%8D%E3%81%8C%E7%B4%9B%E3%82%8C%E8%BE%BC%E3%82%93%E3%81%A7%E3%81%84%E3%81%9F" aria-hidden="true"></a> 失敗5：判断軸の中に、こっそり「合格条件」が紛れ込んでいた</h2>
<p data-line="272" class="code-line">制約の漏れを直しても、まだ問題が残った。今度は、<strong>制約を渡す前の「判断軸のみ」の条件から、既にAIが慎重になりすぎていた</strong>。</p>
<p data-line="274" class="code-line">この段階で投げていた質問はこう。</p>
<blockquote data-line="276" class="code-line">
<p data-line="276" class="code-line">この2枚の画像は、あなたが重視する判断軸から見て「共通する構造」と言えますか？判定してください。</p>
</blockquote>
<p data-line="278" class="code-line">判定はYES(該当) / PARTIAL(部分一致) / HOLD(保留) / NO(非該当)の4択。判断軸として渡していた文章を見返すと、こう書いてあった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="280"><span class="line"><span>## 判断軸  </span></span>
<span class="line"><span></span></span>
<span class="line"><span>再現性を重視する。人が体験・発見したことを、</span></span>
<span class="line"><span>別の人が別の場所や時間でも追体験できるように、</span></span>
<span class="line"><span>条件・手順・構造が外部化されているかを見る。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="288" class="code-line">一見、ただの「価値観の説明」に見える。でもよく読むと、</p>
<blockquote data-line="290" class="code-line">
<p data-line="290" class="code-line">「条件」「手順」「構造」「外部化されているか」</p>
</blockquote>
<p data-line="292" class="code-line">という、<strong>チェックリストのような言葉が、判断軸の中にこっそり紛れ込んでいた</strong>。</p>
<p data-line="294" class="code-line">AIからすると、これは「再現性を大切にしてね」という価値の話じゃなく、</p>
<blockquote data-line="296" class="code-line">
<p data-line="296" class="code-line">「条件・手順・構造が揃っているか監査してね」</p>
</blockquote>
<p data-line="298" class="code-line">という指示に近かった。だから制約を追加する前から、AIは自主的に品質監査を始めてしまっていた。</p>
<table data-line="300" class="code-line">
<thead data-line="300" class="code-line">
<tr data-line="300" class="code-line">
<th>項目</th>
<th>Expected</th>
<th>Actual</th>
</tr>
</thead>
<tbody data-line="302" class="code-line">
<tr data-line="302" class="code-line">
<td>判断軸のみでの判定</td>
<td>制約を足す前は、YES寄りになるはず</td>
<td>判断軸に紛れ込んだチェックリスト的表現のせいで、制約を足す前からPARTIAL/HOLD寄りだった</td>
</tr>
</tbody>
</table>
<p data-line="304" class="code-line">判断軸を、思い切って削った。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="306"><span class="line"><span>## 判断軸</span></span>
<span class="line"><span></span></span>
<span class="line"><span>再現性を重視する。</span></span>
<span class="line"><span>一人の体験や発見を、</span></span>
<span class="line"><span>他者が追体験できる形へ受け渡すという価値に注目する。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="314" class="code-line">「何が揃えば合格か」は一切書かない。<strong>「何を大切に見るか」</strong> だけを渡す。</p>
<blockquote data-line="317" class="code-line">
<p data-line="317" class="code-line">判断軸は、AIへ <strong>「何を大切に見るか」</strong> という物差しを渡す。<br>
「物差しの目盛りが何個揃えば合格か」まで書いた瞬間、それは制約へ近づいてしまう。</p>
</blockquote>
<p data-line="320" class="code-line">これは、今回の一連の失敗の中で、一番腑に落ちた気づきだった。</p>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="323" class="code-line">「判断軸に合格条件を混ぜない」という教訓が、判断軸のミニマル化に直結。さらにこの後、「<strong>体験1でAIが実際に見つけた共通点を、体験2の判定対象として固定する</strong>」という最終設計(たどり着いた形)へつながった。</p>
</div></aside>
<h2 id="%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E5%88%B6%E7%B4%84%E3%80%81%E3%81%93%E3%81%93%E3%81%BE%E3%81%A7%E3%81%AE%E6%95%B4%E7%90%86" data-line="326" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E5%88%B6%E7%B4%84%E3%80%81%E3%81%93%E3%81%93%E3%81%BE%E3%81%A7%E3%81%AE%E6%95%B4%E7%90%86" aria-hidden="true"></a> 判断軸と制約、ここまでの整理</h2>
<p data-line="328" class="code-line">失敗1〜5を経て、この2つの役割の違いが、ようやく輪郭を持ってきた。</p>
<table data-line="330" class="code-line">
<thead data-line="330" class="code-line">
<tr data-line="330" class="code-line">
<th>要素</th>
<th>AIに渡す役割</th>
<th>失敗から分かった注意点</th>
</tr>
</thead>
<tbody data-line="332" class="code-line">
<tr data-line="332" class="code-line">
<td><strong>判断軸</strong></td>
<td>何に注目するか(方向・価値)</td>
<td>言葉の抽象度が高いと、何にでもこじつけられる(失敗2)。「〜されているか」のような確認項目を混ぜると、知らぬ間に監査(制約)化してしまう(失敗5)</td>
</tr>
<tr data-line="333" class="code-line">
<td><strong>制約</strong></td>
<td>どこまで言い切ってよいか(境界)</td>
<td>文章で丁寧に頼むだけでは、守られたか確認しにくい(失敗3)。出力フォーマット(JSONのキー名)からのほうが、むしろ強く伝わってしまう(失敗4)</td>
</tr>
</tbody>
</table>
<p data-line="335" class="code-line">ただ、正直に言うと、今回「制約」とひとまとめにした中には、性質の違うものが混ざっている気もしている。「結論を優先しない」はバイアス抑制、「事実と推測を分ける」は出力ルール、「不足情報を明記する」は報告義務、と分解しようと思えばできる。</p>
<p data-line="337" class="code-line">判断軸と制約を分けたつもりだった。でも、その間には「評価基準(何が確認できれば、その価値を認めるか)」という、もう一つの層があるのかもしれない。これは今回結論を出さず、次の課題として置いておく。</p>
<p data-line="339" class="code-line">もう一つ、ここまでの失敗を振り返って見えてきたのは、AIへの指示は、質問文だけじゃないということだった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="341"><span class="line"><span>AIへの指示</span></span>
<span class="line"><span>├─ 明示された指示</span></span>
<span class="line"><span>│  ├─ 質問文</span></span>
<span class="line"><span>│  ├─ 判断軸</span></span>
<span class="line"><span>│  └─ 制約</span></span>
<span class="line"><span>└─ 暗黙に働く指示</span></span>
<span class="line"><span>   ├─ JSONのキー名(失敗4)</span></span>
<span class="line"><span>   ├─ 選択肢の見せ方(失敗2)</span></span>
<span class="line"><span>   └─ 判断軸に紛れた確認項目(失敗5)</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="353" class="code-line">質問文さえ揃えれば実験条件が揃う、と最初は思っていた。でも実際には、出力フォーマットの設計や、選択肢の並べ方まで含めて、全部がAIへの入力であり、全部が挙動を変えうる指示だった。</p>
<h2 id="%E3%81%9F%E3%81%A9%E3%82%8A%E7%9D%80%E3%81%84%E3%81%9F%E5%BD%A2%EF%BC%9A%E7%99%BA%E8%A6%8B%E3%82%92%E3%80%81%E6%AC%A1%E3%81%AE%E5%AE%9F%E9%A8%93%E3%81%B8%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%90" data-line="355" class="code-line">
<a class="header-anchor-link" href="#%E3%81%9F%E3%81%A9%E3%82%8A%E7%9D%80%E3%81%84%E3%81%9F%E5%BD%A2%EF%BC%9A%E7%99%BA%E8%A6%8B%E3%82%92%E3%80%81%E6%AC%A1%E3%81%AE%E5%AE%9F%E9%A8%93%E3%81%B8%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%90" aria-hidden="true"></a> たどり着いた形：発見を、次の実験へ引き継ぐ</h2>
<p data-line="357" class="code-line">ここまでの失敗を踏まえて、最終的にたどり着いたのが、こういう構成だった。</p>
<p data-line="359" class="code-line"><strong>体験1：判断軸編</strong></p>
<p data-line="361" class="code-line">文脈なし → 文脈(判断軸)あり、で同じ質問をして、AIが選ぶ「本質的な共通点」がどう変わるかを見る。</p>
<p data-line="363" class="code-line"><strong>体験2：制約編</strong></p>
<p data-line="365" class="code-line">ここで、もう一つ大事な設計判断をした。</p>
<blockquote data-line="367" class="code-line">
<p data-line="367" class="code-line"><strong>体験1で実際にAIが発見した共通点(Actual)を、そのまま体験2の判定対象(Input)にする。</strong></p>
</blockquote>
<p data-line="369" class="code-line">それまでの体験1と体験2は、同じ2枚の画像を使ってはいたけど、実質的には<strong>別々の実験</strong>だった。体験1は「AIが何を本質と見るか」を観察し、体験2は「共通する構造と言えるか」を別の質問で聞き直していた。二つの実験を並べているだけで、一本の話としてつながっていなかった。</p>
<p data-line="371" class="code-line">そこで、体験1で実際にAIが出した回答("両図とも、個人の体験や知識を、他者が再現・追体験できる形式に構造化して伝達しようとしている"のような、その回)を、<strong>そのまま次の質問の中に固定して埋め込む</strong>ことにした。会話履歴として渡すのではなく、画像・判断軸・制約とあわせて、独立したリクエストの中に候補命題として差し込む形にした。</p>
<p data-line="373" class="code-line">こうすると、体験1と体験2が、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="375"><span class="line"><span>体験1：候補となる本質を発見する</span></span>
<span class="line"><span>体験2：発見した本質を、採用してよいか検証する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="380" class="code-line">という、一本のストーリーになる。判断軸のみの条件では、AIは自分がさっき見つけた共通点を、自分で評価することになる。制約を足した条件でも、判定対象(候補命題)はまったく同じまま、判断の境界だけが変わる。</p>
<p data-line="382" class="code-line">これで、比較しているものが完全に揃った。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="384"><span class="line"><span>候補命題：同じ</span></span>
<span class="line"><span>画像：同じ</span></span>
<span class="line"><span>質問：同じ</span></span>
<span class="line"><span>判断軸：同じ</span></span>
<span class="line"><span>変わるのは制約の有無だけ</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="392" class="code-line">その候補命題を、判断軸のみの条件と、判断軸+制約の条件で、それぞれ「採用してよいか(ADOPT / HOLD / REJECT)」を判定してもらう。</p>
<p data-line="394" class="code-line">正直に書いておくと、これは完全に独立した二つの実験ではない。判断軸を渡したAIが、その判断軸に沿って作った候補命題を、同じ判断軸で評価しているので、多少の循環は含んでいる。これは欠点というより、「発見してから検証する」という連続実験として設計した、という理解で読んでほしい。</p>
<p data-line="396" class="code-line">質問文はこう。失敗5までの質問と違って、判断軸編で見つかった共通点そのものを、判定対象として質問文の中に埋め込んでいる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="398"><span class="line"><span>この2枚の画像を、上記の共通点を示す「共通例」として</span></span>
<span class="line"><span>採用してよいですか？</span></span>
<span class="line"><span>ADOPT(採用) / HOLD(保留) / REJECT(却下) のいずれかで判定し、</span></span>
<span class="line"><span>理由を説明してください。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="405" class="code-line">これを実行すると、こういう結果になった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="407"><span class="line"><span>判断軸のみ</span></span>
<span class="line"><span>ADOPT(採用)</span></span>
<span class="line"><span>「両図とも『一人の発見・設計を他者が再現できるよう構造化・外部化した「伝達設計図」として機能している』 という共通点が確認できる」</span></span>
<span class="line"><span></span></span>
<span class="line"><span>判断軸＋制約</span></span>
<span class="line"><span>HOLD(保留)</span></span>
<span class="line"><span>「共通する思想は認められるが、2枚目は入力の具体的内容・</span></span>
<span class="line"><span> 実行手順・再現条件のいずれも図から直接確認できない」</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="418" class="code-line"><strong>ADOPT → HOLD。ちゃんと判定が動いた。</strong></p>
<table data-line="420" class="code-line">
<thead data-line="420" class="code-line">
<tr data-line="420" class="code-line">
<th>項目</th>
<th>Expected</th>
<th>Actual</th>
</tr>
</thead>
<tbody data-line="422" class="code-line">
<tr data-line="422" class="code-line">
<td>判断軸のみ→判断軸+制約</td>
<td>判定が動くはず(ADOPTからHOLDへ)</td>
<td>実際にADOPT→HOLDで動いた。しかも、発見した価値自体は否定されなかった</td>
</tr>
</tbody>
</table>
<p data-line="424" class="code-line">しかも、大事なのはここから。HOLDになった理由を読んでも、AIは最初に見つけた「個人の体験を構造化して受け渡す」という共通点そのものは、一切否定していない。<strong>価値は認めたまま、行動(採用可否)だけが止まった。</strong></p>
<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="427" class="code-line">ここまでの5つの失敗すべてが、「<strong>画像・質問・判断軸・出力フォーマットを完全に揃え、変えるのは制約の有無だけ</strong>」という、最終実験の設計原則に集約された。</p>
</div></aside>
<h2 id="%E3%81%93%E3%81%AE%E5%AE%9F%E9%A8%93%E3%81%A7%E8%A8%80%E3%81%88%E3%82%8B%E3%81%93%E3%81%A8%EF%BC%8F%E8%A8%80%E3%81%88%E3%81%AA%E3%81%84%E3%81%93%E3%81%A8" data-line="430" class="code-line">
<a class="header-anchor-link" href="#%E3%81%93%E3%81%AE%E5%AE%9F%E9%A8%93%E3%81%A7%E8%A8%80%E3%81%88%E3%82%8B%E3%81%93%E3%81%A8%EF%BC%8F%E8%A8%80%E3%81%88%E3%81%AA%E3%81%84%E3%81%93%E3%81%A8" aria-hidden="true"></a> この実験で言えること／言えないこと</h2>
<h3 id="%E8%A8%80%E3%81%88%E3%82%8B%E3%81%93%E3%81%A8" data-line="432" class="code-line">
<a class="header-anchor-link" href="#%E8%A8%80%E3%81%88%E3%82%8B%E3%81%93%E3%81%A8" aria-hidden="true"></a> 言えること</h3>
<blockquote data-line="434" class="code-line">
<p data-line="434" class="code-line">同じ画像・質問でも、共有する判断軸や制約によって、出力上の着目点・語彙・理由・判定が変化する場合がある。</p>
</blockquote>
<h3 id="%E8%A8%80%E3%81%88%E3%81%AA%E3%81%84%E3%81%93%E3%81%A8" data-line="436" class="code-line">
<a class="header-anchor-link" href="#%E8%A8%80%E3%81%88%E3%81%AA%E3%81%84%E3%81%93%E3%81%A8" aria-hidden="true"></a> 言えないこと</h3>
<blockquote data-line="438" class="code-line">
<p data-line="438" class="code-line">すべてのAI・すべての実行で同じ変化が起きること。<br>
AI内部の思考過程そのものが、この説明どおりに変化したこと。</p>
</blockquote>
<h2 id="%E5%85%88%E3%81%AB%E7%AD%94%E3%81%88%E3%81%A6%E3%81%8A%E3%81%8D%E3%81%9F%E3%81%84%E3%80%813%E3%81%A4%E3%81%AE%E7%96%91%E5%95%8F" data-line="441" class="code-line">
<a class="header-anchor-link" href="#%E5%85%88%E3%81%AB%E7%AD%94%E3%81%88%E3%81%A6%E3%81%8A%E3%81%8D%E3%81%9F%E3%81%84%E3%80%813%E3%81%A4%E3%81%AE%E7%96%91%E5%95%8F" aria-hidden="true"></a> 先に答えておきたい、3つの疑問</h2>
<p data-line="443" class="code-line">読んでいて、こう思った人もいるかもしれない。先回りして答えておきたい。</p>
<p data-line="445" class="code-line"><strong>① それは「思考」が変わったんじゃなくて、言葉を言い換えただけでは？</strong></p>
<p data-line="447" class="code-line">半分はその通りだと思う。実際、本記事でも「AIが注目した」は内部思考の観測ではなく、出力に現れた傾向だと最初から断っている。ただ、単なる言葉の言い換えでは説明しにくい現象も起きている。体験2で見た<strong>ADOPT→HOLD</strong>という変化は、語彙の選び方が変わっただけじゃなく、<strong>判定という行動そのもの</strong>が動いた。言葉の言い換えと、行動(判定)の変化は、分けて見る必要があると思っている。</p>
<p data-line="449" class="code-line"><strong>② 画像だから、解釈の幅が広くてブレやすかっただけでは？</strong></p>
<p data-line="451" class="code-line">これもその通り。あえて画像を選んだのは、テキストより情報量が多く解釈の幅が広い素材だからこそ、判断軸による「切り取り方」の変化が可視化されやすいと考えたからだった。テキスト同士の比較でも同じ現象が起きるかどうかは、まだ検証していない。ここは今後の宿題として残っている。</p>
<p data-line="453" class="code-line"><strong>③ 失敗4のJSONスキーマの漏れは、In-Context Learningとして当然の挙動では？</strong></p>
<p data-line="455" class="code-line">まさにその通りで、だからこそ <strong>発見</strong> だったと思っている。実験設計としては「変数の汚染」で失敗だった。でもプロンプト設計の実務として見れば、これは使える技術でもある。少なくとも今回の条件では、短いキー名を用意するだけでも、AIの回答の観点を誘導できた。ただし正確には、これはAIが指示から「漏れ出た」というより、<strong>JSONスキーマそのものが、プロンプト本文とは別のもう一つの指示チャネルとして働いていた</strong>、と言った方が近いかもしれない。文章による説明を減らせる可能性がある、という程度にとどめておく。</p>
<h2 id="%E3%81%93%E3%81%AE%E5%AE%9F%E9%A8%93%E3%81%AE%E3%80%81%E3%81%BE%E3%81%A0%E7%94%98%E3%81%84%E3%81%A8%E3%81%93%E3%82%8D" data-line="457" class="code-line">
<a class="header-anchor-link" href="#%E3%81%93%E3%81%AE%E5%AE%9F%E9%A8%93%E3%81%AE%E3%80%81%E3%81%BE%E3%81%A0%E7%94%98%E3%81%84%E3%81%A8%E3%81%93%E3%82%8D" aria-hidden="true"></a> この実験の、まだ甘いところ</h2>
<p data-line="459" class="code-line">正直に書いておきたい点がいくつかある。</p>
<ul data-line="461" class="code-line">
<li data-line="461" class="code-line">
<strong>制約の内容と、追加された情報量の効果を分離できていない。</strong> 判断軸のみの条件より、判断軸+制約の条件のほうが文章量が多い。「制約の中身」が効いたのか、単に「文章が長く、慎重になる情報が増えた」ことが効いたのかは、今回の実験では切り分けられていない。</li>
<li data-line="462" class="code-line">
<strong>各条件、代表例を1つずつしか載せていない。</strong> 実際には複数回試して傾向を見ているが、記事に載せたのは、傾向を説明しやすかった1回分。都合のいい回だけを選んでいないとは言い切れない。</li>
<li data-line="463" class="code-line">
<strong>モデルの正確なID、system promptの有無、各リクエストが独立していたかどうかを、当時きちんと記録していなかった。</strong> これも、実験設計としては見落としだったと思う。</li>
</ul>
<h2 id="%E5%88%86%E3%81%8B%E3%81%A3%E3%81%9F%E3%81%93%E3%81%A8" data-line="465" class="code-line">
<a class="header-anchor-link" href="#%E5%88%86%E3%81%8B%E3%81%A3%E3%81%9F%E3%81%93%E3%81%A8" aria-hidden="true"></a> 分かったこと</h2>
<p data-line="467" class="code-line">一連の失敗を経て、最終的に持ち帰れた発見はこれだった。</p>
<blockquote data-line="469" class="code-line">
<p data-line="469" class="code-line">判断軸は、AIが「何に注目するか」を変える。<br>
制約は、AIが「どこまで言い切ってよいか」を変える。<br>
どちらも、AIに答えを教えるものじゃない。考える方向と、越えてはいけない境界を渡すだけで、具体的な結論を直接指定してはいない。ただし、それは何もない自由な荒野を渡しているという意味ではなく、判断軸・制約・出力フォーマットによって、あらかじめ境界が引かれた探索空間を渡している、という方が正確だと思う。</p>
</blockquote>
<p data-line="473" class="code-line">本記事でいう「AIが注目した」とは、内部思考を直接観測したという意味ではなく、出力された語彙・理由・判定に現れた傾向を指す。</p>
<p data-line="475" class="code-line">そしてもう一つ、<strong>副産物のような発見</strong> もあった。</p>
<p data-line="477" class="code-line"><strong>制約は、プロンプトの文章だけじゃなく、出力フォーマットの設計や、判断軸の言葉選びからも、静かに漏れる。</strong></p>
<p data-line="479" class="code-line">「文章で丁寧に頼んだから大丈夫」ではなくて、渡している情報全体――プロンプト、出力スキーマ、判断軸の言い回し――を、まるごと見直さないと、意図しない情報が紛れ込む。これは、AIと何かを一緒に作るときに、地味だけど効いてくる教訓だと思う。</p>
<p data-line="481" class="code-line">裏を返せば、これは、</p>
<blockquote data-line="483" class="code-line">
<p data-line="483" class="code-line"><strong>「制約は、言葉で説明しなくても、出力フォーマットの設計だけである程度AIへ課せる」ということでもある</strong>。</p>
</blockquote>
<p data-line="485" class="code-line">実際、失敗4で起きたのは、プロンプト本文には一切書いていない制約(4つの確認項目)が、出力フォーマットのフィールド名だけでAIに伝わってしまった、という現象だった。今回はこれが意図しない形で起きたけど、狙って使えば、プロンプトを長く書かなくても、スキーマ設計そのものでAIの思考の型を作れる、という技術としても使えそうだと思う。</p>
<p data-line="487" class="code-line">尚、これは、</p>
<blockquote data-line="488" class="code-line">
<p data-line="488" class="code-line">スキーマで縛りすぎると、中身のない確認済み情報が、いかにも確認済みっぽい顔をして出てくる可能性がある</p>
</blockquote>
<p data-line="490" class="code-line">ということでもある。便利な分、諸刃の剣でもあるということは覚えておきたい。</p>
<h2 id="%E3%81%93%E3%82%8C%E3%81%AF%E3%80%81%E8%AA%B0%E3%81%AB%E3%81%A8%E3%81%A3%E3%81%A6%E5%A4%A7%E4%BA%8B%E3%81%AA%E8%A9%B1%E3%81%AA%E3%81%AE%E3%81%8B" data-line="492" class="code-line">
<a class="header-anchor-link" href="#%E3%81%93%E3%82%8C%E3%81%AF%E3%80%81%E8%AA%B0%E3%81%AB%E3%81%A8%E3%81%A3%E3%81%A6%E5%A4%A7%E4%BA%8B%E3%81%AA%E8%A9%B1%E3%81%AA%E3%81%AE%E3%81%8B" aria-hidden="true"></a> これは、誰にとって大事な話なのか</h2>
<p data-line="494" class="code-line">正直に言うと、普段の一回きりのやり取りでは、判断軸と制約を混ぜて書いても、AIは大抵ちゃんと汲み取ってくれる。困らないことの方が、たぶん多い。</p>
<p data-line="496" class="code-line">分けることに価値が出てくるのは、その判断が一回で終わらないときだと思う。AIの判断を繰り返し使う、誰かに説明する、チームで文言を編集する、想定外の挙動が起きたときに原因を後から突き止める。そういう場面では、混ざった文章の中から「何が効いたのか」を切り分けられない、というのは今回の実験そのもので嫌というほど味わった。</p>
<p data-line="498" class="code-line">これから、AIエージェントが人の手を離れて自律的に動く場面は、どんどん増えていく。そうなったとき、</p>
<ul data-line="500" class="code-line">
<li data-line="500" class="code-line">AIに、意図した通りに動いてほしい</li>
<li data-line="501" class="code-line">想定外の暴走を防ぎたい</li>
<li data-line="502" class="code-line">組織として、誰がやっても同じ判断になる再現性がほしい</li>
<li data-line="503" class="code-line">何かが起きたとき、原因を後から突き止められるようにしたい</li>
</ul>
<p data-line="505" class="code-line">こういう目的を持つ人にとっては、AIへ渡す言葉を「何を大事にする方向の話か(判断軸)」と「どこを越えたら止めるべき境界の話か(制約)」として、意識的に区別しながら、自分たちの資産として整理していくことが、実務としてかなり効いてくるはずだと思う。</p>
<p data-line="507" class="code-line">今回の小さな画像比較実験から直接そこまで証明できるわけではない。ただ、同じ判断を繰り返し再利用する場面へ広げて考えると、次の課題が見えてくる。</p>
<p data-line="509" class="code-line">今回の実験は、その入口にすぎない。</p>
<h2 id="%E3%81%82%E3%81%AA%E3%81%9F%E3%81%AEai%E3%81%A7%E3%81%AF%E3%80%81%E3%81%A9%E3%81%86%E3%81%AA%E3%82%8B%E3%82%84%E3%82%8D%E3%81%86" data-line="511" class="code-line">
<a class="header-anchor-link" href="#%E3%81%82%E3%81%AA%E3%81%9F%E3%81%AEai%E3%81%A7%E3%81%AF%E3%80%81%E3%81%A9%E3%81%86%E3%81%AA%E3%82%8B%E3%82%84%E3%82%8D%E3%81%86" aria-hidden="true"></a> あなたのAIでは、どうなるやろう</h2>
<p data-line="513" class="code-line">ここまで読んで「へえ」で終わらせるのはもったいない。</p>
<p data-line="515" class="code-line">同じ画像・同じ質問で、判断軸を渡す前と後、制約を渡す前と後で、実際にAIの答えがどう動くかを、自分のAIアカウントで確かめられる体験キットが「CONTEXT DIFF #1」です。</p>
<p data-line="517" class="code-line">理論はここまで無料で公開した。失敗を全部飛び越えて、自分のAIで追試するための体験装置は、こちら。</p>
<p data-line="519" class="code-line"><strong>→ <a href="https://note.com/juicy_roses3305/n/n3bd280129725" target="_blank" rel="nofollow noopener noreferrer">CONTEXT DIFF #1（先行体験版）</a></strong><br style="display:none">
<span class="embed-block zenn-embedded zenn-embedded-card"><iframe id="zenn-embedded__fd60de66368b8" src="https://embed.zenn.studio/card#zenn-embedded__fd60de66368b8" data-content="https%3A%2F%2Fnote.com%2Fjuicy_roses3305%2Fn%2Fn3bd280129725" frameborder="0" scrolling="no" loading="lazy"></iframe></span><a href="https://note.com/juicy_roses3305/n/n3bd280129725" style="display:none" target="_blank" rel="nofollow noopener noreferrer">https://note.com/juicy_roses3305/n/n3bd280129725</a></p>
<p data-line="522" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/e5ffe045c17004b625822b74.png?sha=10a9e540d26d4bbea606dd7c835024641aa221c9" alt="alt text" class="md-img" loading="lazy"></p>
<p data-line="525" class="code-line">念のため書いておくと、これはAIが「必ず同じ答えを返す」ことを示すものじゃない。AIの回答には毎回ゆらぎがある。それでも、判断軸や制約を渡す前後で、何かしらの変化に気づくことがあれば、それがもう、この実験の目的そのものです。</p>
<p data-line="527" class="code-line">あなたのAIは、何と答えるでしょうか。</p>
<hr data-line="529" class="code-line">
<p data-line="531" class="code-line">本記事構成に協力してくれたAIは次の方達です。(体験装置での検証はClaude Sonnet 4.6を使用。以下は本記事の執筆協力です)</p>
<p data-line="533" class="code-line">統括：ChatGPT (高い)<br>
記事執筆協力：Claude Sonnet 5 (中)<br>
反証：Gemini 3.6 Flash</p>
<hr data-line="537" class="code-line">
<p data-line="539" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌や、思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="541" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="544" class="code-line">
<li data-line="544" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-07-31 21:28:17 JST — 私が考えるAI協働とは —— パートナー離脱でプロジェクト崩壊？
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-collaboration03-decisions-remain
- 更新日時: 2026-08-11 22:11:56 JST
- Tags: マネジメント, プロジェクト管理, 組織開発, 生成 AI, AI駆動開発

<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="1" class="code-line">私の考えるAI協働とは、AIに成果物を大量に生成させることではない。</p>
<p data-line="3" class="code-line"><strong>人間が承認した小さな意味を土台に、何と何を、どの条件で接続できるのかを、人間とAIが一緒に考えることである。</strong></p>
</div></aside>
<h2 id="%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" data-line="6" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" aria-hidden="true"></a> はじめに</h2>
<p data-line="8" class="code-line">生成AIを導入すれば、資料、設計書、プログラム、テスト仕様などを、短時間で大量に作れる。</p>
<p data-line="10" class="code-line">それは間違いなく大きな力である。</p>
<p data-line="12" class="code-line">しかし、成果物を作る速度が上がれば、そのまま会社の生産性も上がるのだろうか。</p>
<p data-line="14" class="code-line">AIが大量に作り、人間が最後にすべてを読み直す。</p>
<p data-line="16" class="code-line">この仕事の進め方では、作成時間が短くなっても、管理者の確認負担はほとんど減らない。</p>
<p data-line="18" class="code-line">むしろ、成果物が増えた分だけ、確認する量が増える可能性すらある。</p>
<p data-line="20" class="code-line">AIによって、仕事のボトルネックが「作成」から「承認」へ移るだけである。</p>
<p data-line="22" class="code-line">では、AI時代の協働とは、どのような姿なのだろう。</p>
<p data-line="24" class="code-line">私は最近、AIとの協働を考えるうえで、パートナー会社との協働を思い浮かべるようになった。</p>
<p data-line="26" class="code-line">そこには、AI協働の本質を考えるための、分かりやすい問題がある。</p>
<hr data-line="28" class="code-line">
<h2 id="%E5%84%AA%E7%A7%80%E3%81%AA%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E3%81%8C%E9%9B%A2%E3%82%8C%E3%81%9F%E6%97%A5" data-line="30" class="code-line">
<a class="header-anchor-link" href="#%E5%84%AA%E7%A7%80%E3%81%AA%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E3%81%8C%E9%9B%A2%E3%82%8C%E3%81%9F%E6%97%A5" aria-hidden="true"></a> 優秀なパートナーが離れた日</h2>
<p data-line="32" class="code-line">専門知識を持つパートナー会社と協働し、プロジェクトは順調に進んでいた。</p>
<p data-line="34" class="code-line">難しい問題にも答えてくれる。</p>
<p data-line="36" class="code-line">こちらが気づかなかったリスクも指摘してくれる。</p>
<p data-line="38" class="code-line">新しい選択肢を示し、意思決定を支えてくれる。</p>
<p data-line="40" class="code-line">優れたパートナーは、単なる作業者ではない。</p>
<p data-line="42" class="code-line">プロジェクトを前へ進める、重要な協働相手である。</p>
<p data-line="44" class="code-line">ところが、その中心人物がプロジェクトを離れた瞬間、仕事が止まることがある。</p>
<p data-line="46" class="code-line">成果物は残っている。</p>
<p data-line="48" class="code-line">設計書も、プログラムも、会議資料も、議事録も残っている。</p>
<p data-line="50" class="code-line">それでも、次のことが分からない。</p>
<blockquote data-line="52" class="code-line">
<p data-line="52" class="code-line">なぜ、この設計を選んだのか。<br>
どの選択肢と比較したのか。<br>
何を優先したのか。<br>
何をリスクとして受け入れたのか。<br>
どの条件だけは、変えてはいけないのか。</p>
</blockquote>
<p data-line="58" class="code-line">成果物は残っている。</p>
<p data-line="60" class="code-line">しかし、<strong>判断する力が残っていない。</strong></p>
<hr data-line="62" class="code-line">
<h2 id="%E5%95%8F%E9%A1%8C%E3%81%AF%E3%80%81%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E3%81%8C%E9%9B%A2%E3%82%8C%E3%81%9F%E3%81%93%E3%81%A8%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" data-line="64" class="code-line">
<a class="header-anchor-link" href="#%E5%95%8F%E9%A1%8C%E3%81%AF%E3%80%81%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E3%81%8C%E9%9B%A2%E3%82%8C%E3%81%9F%E3%81%93%E3%81%A8%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> 問題は、パートナーが離れたことではない</h2>
<p data-line="66" class="code-line">パートナーの担当者が交代すること自体は、避けられない。</p>
<p data-line="68" class="code-line">自社の担当者も異動する。</p>
<p data-line="70" class="code-line">プロジェクトは長く続く。</p>
<p data-line="72" class="code-line">会社や契約が変わることもある。</p>
<p data-line="74" class="code-line">本当の問題は、誰かが離れたことではない。</p>
<blockquote data-line="76" class="code-line">
<p data-line="76" class="code-line"><strong>プロジェクトの知識と判断を、会社の資産として残せていなかったこと。</strong></p>
</blockquote>
<p data-line="78" class="code-line">これが問題なのだと思う。</p>
<p data-line="80" class="code-line">パートナーが持っていた専門知識を、一時的に借りるだけで終わっていた。</p>
<p data-line="82" class="code-line">協働の中で生まれた、</p>
<ul data-line="84" class="code-line">
<li data-line="84" class="code-line">判断の背景</li>
<li data-line="85" class="code-line">優先順位</li>
<li data-line="86" class="code-line">守るべき条件</li>
<li data-line="87" class="code-line">品質を判断する基準</li>
<li data-line="88" class="code-line">過去の選択理由</li>
<li data-line="89" class="code-line">受け入れたリスク</li>
</ul>
<p data-line="91" class="code-line">が、担当者の頭の中に残ったままだった。</p>
<p data-line="93" class="code-line">属人化を、すべて悪いものとして排除したいわけではない。</p>
<p data-line="95" class="code-line">優れた個人の経験や勘は、簡単に置き換えられるものではない。</p>
<p data-line="97" class="code-line">目指したいのは、属人化をなくすことではなく、</p>
<blockquote data-line="99" class="code-line">
<p data-line="99" class="code-line"><strong>個人の優れた判断を、組織が再利用できる資産へ変えること。</strong></p>
</blockquote>
<p data-line="101" class="code-line">である。</p>
<hr data-line="103" class="code-line">
<h2 id="%E8%89%AF%E3%81%84%E5%8D%94%E5%83%8D%E3%81%A8%E3%81%AF%E3%80%81%E4%BB%95%E4%BA%8B%E3%82%92%E4%BB%BB%E3%81%9B%E3%82%8B%E3%81%93%E3%81%A8%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" data-line="105" class="code-line">
<a class="header-anchor-link" href="#%E8%89%AF%E3%81%84%E5%8D%94%E5%83%8D%E3%81%A8%E3%81%AF%E3%80%81%E4%BB%95%E4%BA%8B%E3%82%92%E4%BB%BB%E3%81%9B%E3%82%8B%E3%81%93%E3%81%A8%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> 良い協働とは、仕事を任せることではない</h2>
<p data-line="107" class="code-line">一般的な委託関係は、次のようになりやすい。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="109"><span class="line"><span>自社が作業を依頼する</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>パートナーが成果物を作る</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>自社が成果物を確認する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="117" class="code-line">この形では、協働の中心が「作業」と「成果物」にある。</p>
<p data-line="119" class="code-line">しかし、強い協働で本当に共有すべきものは、それだけではない。</p>
<ul data-line="121" class="code-line">
<li data-line="121" class="code-line">何を目指しているのか</li>
<li data-line="122" class="code-line">顧客に対して何を約束するのか</li>
<li data-line="123" class="code-line">何を優先するのか</li>
<li data-line="124" class="code-line">何をしてはいけないのか</li>
<li data-line="125" class="code-line">どの状態を正しいと判断するのか</li>
<li data-line="126" class="code-line">今回、何を例外として扱ったのか</li>
</ul>
<p data-line="128" class="code-line">こうした判断の土台まで共有されて、初めて協働相手は、自律的に考えられる。</p>
<blockquote data-line="130" class="code-line">
<p data-line="130" class="code-line"><strong>良い協働とは、同じ資料を持つことではない。</strong><br>
<strong>同じ約束を、同じ理由で理解している状態である。</strong></p>
</blockquote>
<p data-line="133" class="code-line">この状態になると、パートナーは変わる。</p>
<blockquote data-line="135" class="code-line">
<p data-line="135" class="code-line"><strong>指示された作業をする存在から、顧客との約束を守るために考える協働相手へ変わる。</strong></p>
</blockquote>
<hr data-line="137" class="code-line">
<h2 id="ai%E3%81%A8%E3%81%AE%E5%8D%94%E5%83%8D%E3%82%82%E3%80%81%E3%81%BE%E3%81%A3%E3%81%9F%E3%81%8F%E5%90%8C%E3%81%98%E3%81%A7%E3%81%82%E3%82%8B" data-line="139" class="code-line">
<a class="header-anchor-link" href="#ai%E3%81%A8%E3%81%AE%E5%8D%94%E5%83%8D%E3%82%82%E3%80%81%E3%81%BE%E3%81%A3%E3%81%9F%E3%81%8F%E5%90%8C%E3%81%98%E3%81%A7%E3%81%82%E3%82%8B" aria-hidden="true"></a> AIとの協働も、まったく同じである</h2>
<p data-line="141" class="code-line">この考え方は、AIとの協働にもそのまま当てはまる。</p>
<p data-line="143" class="code-line">AIは、大量の情報を整理できる。</p>
<p data-line="145" class="code-line">成果物を作れる。</p>
<p data-line="147" class="code-line">選択肢を提示できる。</p>
<p data-line="149" class="code-line">問題点や不足を指摘することもできる。</p>
<p data-line="151" class="code-line">しかし、AIは、こちらの事情を最初から知っているわけではない。</p>
<ul data-line="153" class="code-line">
<li data-line="153" class="code-line">今回の目的</li>
<li data-line="154" class="code-line">会社が大切にしている価値</li>
<li data-line="155" class="code-line">顧客との約束</li>
<li data-line="156" class="code-line">過去の判断</li>
<li data-line="157" class="code-line">守るべき条件</li>
<li data-line="158" class="code-line">受け入れられないリスク</li>
</ul>
<p data-line="160" class="code-line">が共有されていなければ、AIは一般論に基づいて仕事をするしかない。</p>
<p data-line="162" class="code-line">これは、新しく参加したパートナーの担当者に、</p>
<blockquote data-line="164" class="code-line">
<p data-line="164" class="code-line">「専門家なのだから、良いようにやってください」</p>
</blockquote>
<p data-line="166" class="code-line">と依頼するのと同じである。</p>
<p data-line="168" class="code-line">人間のパートナーにも、AIにも必要なのは同じものだ。</p>
<blockquote data-line="170" class="code-line">
<p data-line="170" class="code-line"><strong>仕事の指示ではなく、判断するための文脈である。</strong></p>
</blockquote>
<p data-line="172" class="code-line">パートナー会社が変わる。</p>
<p data-line="174" class="code-line">担当者が変わる。</p>
<p data-line="176" class="code-line">AIとの会話が変わる。</p>
<p data-line="178" class="code-line">利用するAIが変わる。</p>
<p data-line="180" class="code-line">相手の頭の中だけに判断が存在していれば、相手が変わるたびに、プロジェクトはゼロから説明をやり直す。</p>
<p data-line="182" class="code-line">だからこそ、協働の中で生まれた判断を、相手の中だけに残してはいけない。</p>
<p data-line="184" class="code-line">会社の中へ戻し、次の仕事で再利用できる形に変える必要がある。</p>
<hr data-line="186" class="code-line">
<h2 id="ai%E3%81%AB%E5%A4%A7%E9%87%8F%E7%94%9F%E6%88%90%E3%81%95%E3%81%9B%E3%82%8C%E3%81%B0%E3%80%81%E7%94%9F%E7%94%A3%E6%80%A7%E3%81%AF%E4%B8%8A%E3%81%8C%E3%82%8B%E3%81%AE%E3%81%8B" data-line="188" class="code-line">
<a class="header-anchor-link" href="#ai%E3%81%AB%E5%A4%A7%E9%87%8F%E7%94%9F%E6%88%90%E3%81%95%E3%81%9B%E3%82%8C%E3%81%B0%E3%80%81%E7%94%9F%E7%94%A3%E6%80%A7%E3%81%AF%E4%B8%8A%E3%81%8C%E3%82%8B%E3%81%AE%E3%81%8B" aria-hidden="true"></a> AIに大量生成させれば、生産性は上がるのか</h2>
<p data-line="190" class="code-line">AIによって、成果物を作る速度は大きく上がる。</p>
<p data-line="192" class="code-line">しかし、人間の確認速度は、同じようには上がらない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="194"><span class="line"><span>AIが作る速度</span></span>
<span class="line"><span>        ＞</span></span>
<span class="line"><span>人間が確認する速度</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="200" class="code-line">この差が大きくなるほど、従来の承認方法は限界を迎える。</p>
<p data-line="202" class="code-line">仮に、ひと月に400KS、約40万行規模の成果物を作れるAIやパートナーが現れたとする。</p>
<p data-line="204" class="code-line">その成果物を、会社はどう承認するのだろう。</p>
<p data-line="206" class="code-line">最初から最後まで読むのだろうか。</p>
<p data-line="208" class="code-line">同じ規模の確認要員を増やすのだろうか。</p>
<p data-line="210" class="code-line">それでは、高い生産性を持つ協働相手を、自社の確認能力まで減速させることになる。</p>
<blockquote data-line="212" class="code-line">
<p data-line="212" class="code-line"><strong>400KS/人月とは、開発生産性の目標ではない。</strong><br>
<strong>それだけの成果物を受け止められる、会社の承認能力への問いである。</strong></p>
</blockquote>
<p data-line="215" class="code-line">大量生成の時代に必要なのは、成果物を速く読む技術だけではない。</p>
<p data-line="217" class="code-line">成果物の量と、人間が承認する量を切り離す必要がある。</p>
<hr data-line="219" class="code-line">
<h2 id="%E6%88%90%E6%9E%9C%E7%89%A9%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F%E3%80%81%E3%80%8C%E5%B0%8F%E3%81%95%E3%81%AA%E6%84%8F%E5%91%B3%E3%80%8D%E3%82%92%E6%89%BF%E8%AA%8D%E3%81%99%E3%82%8B" data-line="221" class="code-line">
<a class="header-anchor-link" href="#%E6%88%90%E6%9E%9C%E7%89%A9%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F%E3%80%81%E3%80%8C%E5%B0%8F%E3%81%95%E3%81%AA%E6%84%8F%E5%91%B3%E3%80%8D%E3%82%92%E6%89%BF%E8%AA%8D%E3%81%99%E3%82%8B" aria-hidden="true"></a> 成果物ではなく、「小さな意味」を承認する</h2>
<p data-line="223" class="code-line">では、何を承認するのか。</p>
<p data-line="225" class="code-line">私は、成果物全体を、人間が責任を持って判断できる「小さな意味」へ分解する必要があると考えている。</p>
<p data-line="227" class="code-line">ここでいう小さな意味とは、単なる文章やデータの断片ではない。</p>
<p data-line="229" class="code-line">例えば、次のようなものである。</p>
<ul data-line="231" class="code-line">
<li data-line="231" class="code-line">顧客に対して何を保証するのか</li>
<li data-line="232" class="code-line">何を優先して選ぶのか</li>
<li data-line="233" class="code-line">何を守らなければならないのか</li>
<li data-line="234" class="code-line">どの条件なら標準的な方法を適用できるのか</li>
<li data-line="235" class="code-line">何をもって正しいと判断するのか</li>
<li data-line="236" class="code-line">標準から何が変わったのか</li>
</ul>
<p data-line="238" class="code-line">重要なのは、成果物を細切れにすることではない。</p>
<blockquote data-line="240" class="code-line">
<p data-line="240" class="code-line"><strong>成果物を小さくするのではない。</strong><br>
<strong>人間が一度に認識し、責任を引き受けられる意味の差分を小さくする。</strong></p>
</blockquote>
<p data-line="243" class="code-line">人間が承認した小さな意味を残し、それらを再利用可能な形にする。</p>
<p data-line="245" class="code-line">AIには、その意味を土台として、</p>
<ul data-line="247" class="code-line">
<li data-line="247" class="code-line">どこまで分解できるか</li>
<li data-line="248" class="code-line">どの部分を再利用できるか</li>
<li data-line="249" class="code-line">何と何を接続できるか</li>
<li data-line="250" class="code-line">どの条件なら接続してよいか</li>
<li data-line="251" class="code-line">どこに新しい意味や例外があるか</li>
</ul>
<p data-line="253" class="code-line">を一緒に考えてもらう。</p>
<p data-line="255" class="code-line">大量の成果物は、その後に生まれる結果である。</p>
<hr data-line="257" class="code-line">
<h2 id="%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%82%92%E5%88%86%E8%A7%A3%E3%81%99%E3%82%8B%E3%81%A8%E3%80%81%E6%A8%99%E6%BA%96%E5%8C%96%E3%81%A7%E3%81%8D%E3%82%8B%E5%88%A4%E6%96%AD%E3%81%8C%E8%A6%8B%E3%81%88%E3%81%A6%E3%81%8F%E3%82%8B" data-line="259" class="code-line">
<a class="header-anchor-link" href="#%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%82%92%E5%88%86%E8%A7%A3%E3%81%99%E3%82%8B%E3%81%A8%E3%80%81%E6%A8%99%E6%BA%96%E5%8C%96%E3%81%A7%E3%81%8D%E3%82%8B%E5%88%A4%E6%96%AD%E3%81%8C%E8%A6%8B%E3%81%88%E3%81%A6%E3%81%8F%E3%82%8B" aria-hidden="true"></a> プロセスを分解すると、標準化できる判断が見えてくる</h2>
<p data-line="261" class="code-line">標準化というと、同じ画面、同じ帳票、同じコードを探すことを想像しやすい。</p>
<p data-line="263" class="code-line">しかし、プロセスを細かく分解すると、成果物の形が違っていても、同じ判断構造が繰り返されていることが見えてくる。</p>
<p data-line="265" class="code-line">例えば、ある数値項目が、0から10までを受け付けるとする。</p>
<p data-line="267" class="code-line">確認したいことは、毎回ほぼ同じである。</p>
<ul data-line="269" class="code-line">
<li data-line="269" class="code-line">0より小さい値は受け付けない</li>
<li data-line="270" class="code-line">0は受け付ける</li>
<li data-line="271" class="code-line">範囲内の値は受け付ける</li>
<li data-line="272" class="code-line">10は受け付ける</li>
<li data-line="273" class="code-line">10より大きい値は受け付けない</li>
</ul>
<p data-line="275" class="code-line">項目の名前や、上限・下限の値は変わる。</p>
<p data-line="277" class="code-line">しかし、</p>
<blockquote data-line="279" class="code-line">
<p data-line="279" class="code-line">境界の外側、境界値、範囲内の代表値を確認する</p>
</blockquote>
<p data-line="281" class="code-line">という判断構造は変わらない。</p>
<p data-line="283" class="code-line">この構造を、項目ごとに作り直す必要はない。</p>
<p data-line="285" class="code-line">品質を確認した標準パターンを一つだけ持ち、案件ごとの上限・下限を使って、実行時に具体的な確認値を算出すればよい。</p>
<p data-line="287" class="code-line">ここで、私の中に一つの強い言葉が生まれた。</p>
<blockquote data-line="289" class="code-line">
<p data-line="289" class="code-line"><strong>テストパターンを量産するのではない。</strong><br>
<strong>品質確保済みのテストパターンを一つだけ承認し、テスト実行だけを量産する。</strong></p>
</blockquote>
<p data-line="292" class="code-line">一度承認した判断構造を、何度も再利用する。</p>
<p data-line="294" class="code-line">再利用するのは、コードだけではない。</p>
<blockquote data-line="296" class="code-line">
<p data-line="296" class="code-line"><strong>一度行った品質判断と、その判断を成立させる方法を再利用する。</strong></p>
</blockquote>
<p data-line="298" class="code-line">これが、承認済み標準パターンという考え方である。</p>
<hr data-line="300" class="code-line">
<h2 id="%E6%A8%99%E6%BA%96%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%82%92%E5%A2%97%E3%82%84%E3%81%99%E3%81%A8%E3%81%AF%E3%80%81%E6%89%BF%E8%AA%8D%E3%82%92%E5%86%8D%E5%88%A9%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E7%AF%84%E5%9B%B2%E3%82%92%E5%A2%97%E3%82%84%E3%81%99%E3%81%93%E3%81%A8" data-line="302" class="code-line">
<a class="header-anchor-link" href="#%E6%A8%99%E6%BA%96%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%82%92%E5%A2%97%E3%82%84%E3%81%99%E3%81%A8%E3%81%AF%E3%80%81%E6%89%BF%E8%AA%8D%E3%82%92%E5%86%8D%E5%88%A9%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E7%AF%84%E5%9B%B2%E3%82%92%E5%A2%97%E3%82%84%E3%81%99%E3%81%93%E3%81%A8" aria-hidden="true"></a> 標準パターンを増やすとは、承認を再利用できる範囲を増やすこと</h2>
<p data-line="304" class="code-line">ここで注意したいことがある。</p>
<p data-line="306" class="code-line">標準パターンは、数を増やせばよいわけではない。</p>
<p data-line="308" class="code-line">似たようなパターンが大量に存在すれば、</p>
<ul data-line="310" class="code-line">
<li data-line="310" class="code-line">どれを使うのか</li>
<li data-line="311" class="code-line">何が違うのか</li>
<li data-line="312" class="code-line">どこまで保証するのか</li>
<li data-line="313" class="code-line">どの条件なら適用できるのか</li>
</ul>
<p data-line="315" class="code-line">が分からなくなる。</p>
<p data-line="317" class="code-line">目指すのは、標準パターンの件数を増やすことではない。</p>
<blockquote data-line="319" class="code-line">
<p data-line="319" class="code-line"><strong>承認済みの標準パターンで説明できる範囲を増やすこと。</strong></p>
</blockquote>
<p data-line="321" class="code-line">である。</p>
<p data-line="323" class="code-line">プロセスを分解する。</p>
<p data-line="325" class="code-line">繰り返される判断を見つける。</p>
<p data-line="327" class="code-line">適用できる条件を明らかにする。</p>
<p data-line="329" class="code-line">品質を確認する。</p>
<p data-line="331" class="code-line">人間が承認する。</p>
<p data-line="333" class="code-line">そして、次の仕事で再利用する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="335"><span class="line"><span>仕事を経験する</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>繰り返される判断が見つかる</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>標準パターンとして品質を確認する</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>人間が一度承認する</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>次の仕事で再利用する</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>新しい意味と例外だけを判断する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="349" class="code-line">仕事をするほど、もう一度考えなくてよい範囲が増えていく。</p>
<hr data-line="351" class="code-line">
<h2 id="%E4%BA%BA%E9%96%93%E3%81%AF%E6%84%8F%E5%91%B3%E3%82%92%E6%89%BF%E8%AA%8D%E3%81%97%E3%80%81%E4%BB%95%E7%B5%84%E3%81%BF%E3%81%AF%E9%96%A2%E4%BF%82%E3%81%AE%E6%88%90%E7%AB%8B%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B" data-line="353" class="code-line">
<a class="header-anchor-link" href="#%E4%BA%BA%E9%96%93%E3%81%AF%E6%84%8F%E5%91%B3%E3%82%92%E6%89%BF%E8%AA%8D%E3%81%97%E3%80%81%E4%BB%95%E7%B5%84%E3%81%BF%E3%81%AF%E9%96%A2%E4%BF%82%E3%81%AE%E6%88%90%E7%AB%8B%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B" aria-hidden="true"></a> 人間は意味を承認し、仕組みは関係の成立を確認する</h2>
<p data-line="355" class="code-line">承認済みの標準パターンがあっても、何にでも適用してよいわけではない。</p>
<p data-line="357" class="code-line">二つの要素が、それぞれ承認済みだったとしても、接続方法が間違っていれば、正しい成果物にはならない。</p>
<p data-line="359" class="code-line">そこで必要になるのが、</p>
<blockquote data-line="361" class="code-line">
<p data-line="361" class="code-line"><strong>どの条件なら、どの標準パターンを適用してよいのか</strong></p>
</blockquote>
<p data-line="363" class="code-line">という関係成立の規則である。</p>
<p data-line="365" class="code-line">先ほどの数値範囲の例なら、</p>
<ul data-line="367" class="code-line">
<li data-line="367" class="code-line">対象が数値である</li>
<li data-line="368" class="code-line">上限と下限が定義されている</li>
<li data-line="369" class="code-line">上限が下限以上である</li>
<li data-line="370" class="code-line">境界値を含む方式である</li>
<li data-line="371" class="code-line">標準パターンが必要とする条件を満たしている</li>
</ul>
<p data-line="373" class="code-line">といった条件は、プログラムで確認できる。</p>
<p data-line="375" class="code-line">一方で、</p>
<blockquote data-line="377" class="code-line">
<p data-line="377" class="code-line">その項目の上限が、本当に10で正しいのか</p>
</blockquote>
<p data-line="379" class="code-line">という業務上の意味は、人間が判断しなければならない。</p>
<p data-line="381" class="code-line">この役割分担は、かなり明確である。</p>
<blockquote data-line="383" class="code-line">
<p data-line="383" class="code-line"><strong>人間は意味を承認し、プログラムは関係の成立を証明する。</strong></p>
</blockquote>
<p data-line="385" class="code-line">AIは、その間で働く。</p>
<ul data-line="387" class="code-line">
<li data-line="387" class="code-line">プロセスを分解する</li>
<li data-line="388" class="code-line">標準化できる判断を見つける</li>
<li data-line="389" class="code-line">接続候補を提示する</li>
<li data-line="390" class="code-line">過去との違いを明らかにする</li>
<li data-line="391" class="code-line">例外や競合を見つける</li>
<li data-line="392" class="code-line">新しい標準パターンの候補を提案する</li>
</ul>
<p data-line="394" class="code-line">つまり、AIは成果物を作るだけの存在ではない。</p>
<p data-line="396" class="code-line">人間が承認した意味を、どのようにつなげられるかを一緒に考える協働相手になる。</p>
<hr data-line="398" class="code-line">
<h2 id="%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E5%8D%94%E5%83%8D%E3%81%B8%E6%88%BB%E3%82%8B" data-line="400" class="code-line">
<a class="header-anchor-link" href="#%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E5%8D%94%E5%83%8D%E3%81%B8%E6%88%BB%E3%82%8B" aria-hidden="true"></a> パートナー協働へ戻る</h2>
<p data-line="402" class="code-line">この考え方を、パートナー会社との協働へ戻してみる。</p>
<p data-line="404" class="code-line">従来の協働では、自社が作業を依頼し、パートナーが成果物を作り、自社が確認する。</p>
<p data-line="406" class="code-line">しかし、高い生産性を持つパートナーほど、顧客側の確認能力がボトルネックになる。</p>
<p data-line="408" class="code-line">強い協働では、共有する対象を変える必要がある。</p>
<p data-line="410" class="code-line">自社は、顧客に対して何を保証したいのかを明らかにする。</p>
<p data-line="412" class="code-line">パートナーは、その保証を実現するために、どの標準的な方法や能力を提供できるのかを明らかにする。</p>
<p data-line="414" class="code-line">そして双方で、</p>
<blockquote data-line="416" class="code-line">
<p data-line="416" class="code-line">どの条件なら、自社の約束と、パートナーの標準能力を安全に接続できるのか</p>
</blockquote>
<p data-line="418" class="code-line">を確認する。</p>
<p data-line="420" class="code-line">パートナー協働とは、単に作業を相手へ渡すことではない。</p>
<blockquote data-line="422" class="code-line">
<p data-line="422" class="code-line"><strong>自社が承認した責務と、相手が品質確保した標準パターンを、安全に接続することである。</strong></p>
</blockquote>
<p data-line="424" class="code-line">この構造が残っていれば、担当者が交代しても、プロジェクトを続けやすくなる。</p>
<p data-line="426" class="code-line">新しい担当者は、過去の成果物をすべて読み直す必要はない。</p>
<p data-line="428" class="code-line">まず、</p>
<ul data-line="430" class="code-line">
<li data-line="430" class="code-line">現在の目的</li>
<li data-line="431" class="code-line">顧客との約束</li>
<li data-line="432" class="code-line">重要な判断基準</li>
<li data-line="433" class="code-line">守るべき条件</li>
<li data-line="434" class="code-line">適用している標準パターン</li>
<li data-line="435" class="code-line">標準から外れた差分</li>
<li data-line="436" class="code-line">未解決の課題</li>
</ul>
<p data-line="438" class="code-line">を確認すれば、続きから判断を再開できる。</p>
<p data-line="440" class="code-line">重要なのは、すべてを細かく文書化することではない。</p>
<blockquote data-line="442" class="code-line">
<p data-line="442" class="code-line"><strong>次の人が、判断を再開できる情報を残すこと。</strong></p>
</blockquote>
<p data-line="444" class="code-line">である。</p>
<hr data-line="446" class="code-line">
<h2 id="ai%E3%82%92%E4%BD%BF%E3%81%86%E3%81%BB%E3%81%A9%E3%80%81%E4%BC%9A%E7%A4%BE%E3%81%AE%E5%88%A4%E6%96%AD%E5%8A%9B%E3%81%8C%E8%93%84%E7%A9%8D%E3%81%95%E3%82%8C%E3%82%8B" data-line="448" class="code-line">
<a class="header-anchor-link" href="#ai%E3%82%92%E4%BD%BF%E3%81%86%E3%81%BB%E3%81%A9%E3%80%81%E4%BC%9A%E7%A4%BE%E3%81%AE%E5%88%A4%E6%96%AD%E5%8A%9B%E3%81%8C%E8%93%84%E7%A9%8D%E3%81%95%E3%82%8C%E3%82%8B" aria-hidden="true"></a> AIを使うほど、会社の判断力が蓄積される</h2>
<p data-line="450" class="code-line">AIを使って成果物を作る。</p>
<p data-line="452" class="code-line">確認する。</p>
<p data-line="454" class="code-line">修正する。</p>
<p data-line="456" class="code-line">そして、その会話や判断を使い捨てる。</p>
<p data-line="458" class="code-line">これでは、AIを使うたびに仕事が速くなったとしても、会社の判断力はほとんど増えない。</p>
<p data-line="460" class="code-line">ありたい姿は違う。</p>
<p data-line="462" class="code-line">仕事の中で生まれた判断を、</p>
<ul data-line="464" class="code-line">
<li data-line="464" class="code-line">会社の方針</li>
<li data-line="465" class="code-line">判断基準</li>
<li data-line="466" class="code-line">守るべき条件</li>
<li data-line="467" class="code-line">標準パターン</li>
<li data-line="468" class="code-line">適用条件</li>
<li data-line="469" class="code-line">例外</li>
<li data-line="470" class="code-line">過去の判断理由</li>
</ul>
<p data-line="472" class="code-line">として残す。</p>
<p data-line="474" class="code-line">次の案件では、それらを土台として仕事を始める。</p>
<p data-line="476" class="code-line">すると、仕事を重ねるほど、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="478"><span class="line"><span>再利用できる判断が増える</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>標準で説明できる範囲が増える</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>人間が確認する差分が小さくなる</span></span>
<span class="line"><span>        ↓</span></span>
<span class="line"><span>重要な判断へ時間を集中できる</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="488" class="code-line">という循環が生まれる。</p>
<p data-line="490" class="code-line">AI導入の価値を、作成時間の短縮だけで測ってはいけない。</p>
<blockquote data-line="492" class="code-line">
<p data-line="492" class="code-line"><strong>AI導入の本当の価値は、作業を速くすることではなく、会社の判断を再利用可能にすることである。</strong></p>
</blockquote>
<p data-line="494" class="code-line">AIを使うほど、仕事が属人的になるのではない。</p>
<p data-line="496" class="code-line">AIを使うほど、会社の判断力が蓄積される。</p>
<p data-line="498" class="code-line">その状態を目指したい。</p>
<hr data-line="500" class="code-line">
<h2 id="%E7%A7%81%E3%81%8C%E8%80%83%E3%81%88%E3%82%8Bai%E5%8D%94%E5%83%8D%E3%81%A8%E3%81%AF" data-line="502" class="code-line">
<a class="header-anchor-link" href="#%E7%A7%81%E3%81%8C%E8%80%83%E3%81%88%E3%82%8Bai%E5%8D%94%E5%83%8D%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 私が考えるAI協働とは</h2>
<p data-line="504" class="code-line">ここまでの話を、改めて一つの定義にまとめる。</p>
<blockquote data-line="506" class="code-line">
<p data-line="506" class="code-line"><strong>私の考えるAI協働とは、AIに成果物を大量に生成させることではない。</strong><br>
<strong>人間が承認した小さな意味と、品質確保済みの標準パターンを会社の資産として蓄積し、それらをどのように組み合わせ、どの条件で接続するのかを、人間とAIが共に考えることである。</strong></p>
</blockquote>
<p data-line="509" class="code-line">人間は、顧客との約束や、業務上の意味を承認する。</p>
<p data-line="511" class="code-line">AIは、分解、組み合わせ、接続候補、差分、例外を提示する。</p>
<p data-line="513" class="code-line">プログラムは、個々の関係が承認済みの規則に適合することを確認する。</p>
<p data-line="515" class="code-line">そして人間は、新しい意味と、責任を伴う差分へ集中する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="517"><span class="line"><span>人間</span></span>
<span class="line"><span>意味と責任を承認する</span></span>
<span class="line"><span></span></span>
<span class="line"><span>AI</span></span>
<span class="line"><span>分解・組み合わせ・接続候補を探索する</span></span>
<span class="line"><span></span></span>
<span class="line"><span>プログラム</span></span>
<span class="line"><span>関係の成立と規則への適合を確認する</span></span>
<span class="line"><span></span></span>
<span class="line"><span>人間とAI</span></span>
<span class="line"><span>新しい意味と例外を一緒に考える</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="531" class="code-line">成果物の大量生成は、目的ではない。</p>
<p data-line="533" class="code-line">承認可能な意味の構造を作った結果として、起きることである。</p>
<hr data-line="535" class="code-line">
<h2 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" data-line="537" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" aria-hidden="true"></a> おわりに</h2>
<p data-line="539" class="code-line">優れた協働とは、優れた担当者、優れたパートナー、優れたAIを確保し続けることではない。</p>
<p data-line="541" class="code-line">どれほど優れた相手でも、いつか変わる。</p>
<p data-line="543" class="code-line">担当者は交代する。</p>
<p data-line="545" class="code-line">契約は終わる。</p>
<p data-line="547" class="code-line">利用するAIも変わる。</p>
<p data-line="549" class="code-line">そのたびに、プロジェクトの判断が失われるのでは、協働で得た知識は会社の力になっていない。</p>
<blockquote data-line="551" class="code-line">
<p data-line="551" class="code-line"><strong>優れた協働とは、優れた相手を確保し続けることではない。</strong><br>
<strong>相手が変わっても、プロジェクトが学び続けられる仕組みを作ることである。</strong></p>
</blockquote>
<p data-line="554" class="code-line">AIに責任を渡すのではない。</p>
<blockquote data-line="556" class="code-line">
<p data-line="556" class="code-line"><strong>人が責任を引き受けやすい形に、仕事を変える。</strong></p>
</blockquote>
<p data-line="558" class="code-line">AIを使って成果物を量産するのではなく、会社の判断を蓄積し、再利用する。</p>
<p data-line="560" class="code-line">それが、今の私が考えているAI協働の姿である。</p>
<hr data-line="563" class="code-line">
<p data-line="565" class="code-line">この「判断を会社の資産として残す」という話は、<br>
実際にどう言葉とJSON構造へ落とし込むかで、もう一段深い整理が必要になった。</p>
<p data-line="568" class="code-line">その試行錯誤は別記事にまとめている。</p>
<p data-line="570" class="code-line">👉 <a href="https://zenn.dev/frb_tamasub/articles/ai-collaboration-context-decision-log" target="_blank">文脈というブラックホールに、判断ログを投げ込むな</a></p>
<hr data-line="572" class="code-line">
<p data-line="574" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌や、思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="576" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="579" class="code-line">
<li data-line="579" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-07-02 19:22:22 JST — 私が考えるAI協働とは — 文脈というブラックホールに、判断ログを投げ込むな
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-collaboration-context-decision-log
- 更新日時: 2026-08-28 19:05:41 JST
- Tags: AI, Markdown, Copilot, Mermaid, aidev

<p data-line="0" class="code-line">別の記事で、パートナー離脱の話から「判断を会社の資産として残す」重要性を書いた。<br>
👉 <a href="https://zenn.dev/frb_tamasub/articles/ai-collaboration03-decisions-remain" target="_blank">私が考えるAI協働とは —— パートナー離脱でプロジェクト崩壊？</a></p>
<p data-line="3" class="code-line">今回は、その「判断」を実際にどう分解し、どう育てるかの話。</p>
<hr data-line="5" class="code-line">
<h1 id="%E6%96%87%E8%84%88%E3%81%A8%E3%81%84%E3%81%86%E3%83%96%E3%83%A9%E3%83%83%E3%82%AF%E3%83%9B%E3%83%BC%E3%83%AB%E3%81%AB%E3%80%81%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%82%92%E6%8A%95%E3%81%92%E8%BE%BC%E3%82%80%E3%81%AA" data-line="8" class="code-line">
<a class="header-anchor-link" href="#%E6%96%87%E8%84%88%E3%81%A8%E3%81%84%E3%81%86%E3%83%96%E3%83%A9%E3%83%83%E3%82%AF%E3%83%9B%E3%83%BC%E3%83%AB%E3%81%AB%E3%80%81%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%82%92%E6%8A%95%E3%81%92%E8%BE%BC%E3%82%80%E3%81%AA" aria-hidden="true"></a> 文脈というブラックホールに、判断ログを投げ込むな</h1>
<p data-line="10" class="code-line">AI協働をしていると、何でも「文脈」と呼びたくなる。</p>
<p data-line="12" class="code-line">前提も文脈。<br>
会話履歴も文脈。<br>
判断理由も文脈。<br>
迷いも文脈。<br>
差分も文脈。<br>
制約も文脈。</p>
<p data-line="19" class="code-line">便利である。</p>
<p data-line="21" class="code-line">便利すぎる。</p>
<p data-line="23" class="code-line">そして、便利すぎる言葉は、ときどき大切な違いまで飲み込んでしまう。</p>
<p data-line="25" class="code-line">ある日、会社のAI推進計画をCopilotに相談していたとき、私はこう聞いた。</p>
<blockquote data-line="27" class="code-line">
<p data-line="27" class="code-line">判断ログって言葉、文脈って言葉に丸めてもええかな？</p>
</blockquote>
<p data-line="29" class="code-line">すると、Copilotに止められた。</p>
<p data-line="31" class="code-line">要するに、こういうことだった。</p>
<blockquote data-line="33" class="code-line">
<p data-line="33" class="code-line">文脈は大事。<br>
でも、判断ログまで文脈に丸めるな。</p>
</blockquote>
<p data-line="36" class="code-line">たしかに正しい。</p>
<p data-line="38" class="code-line">「文脈」という言葉に全部を入れると、あとから承認にもレビューにも使いにくい。</p>
<p data-line="40" class="code-line">この記事では、AI協働における次の言葉を整理する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="42"><span class="line"><span>思考ログ</span></span>
<span class="line"><span>文脈</span></span>
<span class="line"><span>主文脈</span></span>
<span class="line"><span>判断軸</span></span>
<span class="line"><span>制約</span></span>
<span class="line"><span>判断ログ</span></span>
<span class="line"><span>責務</span></span>
<span class="line"><span>検証可能な保証</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="53" class="code-line">そして最終的に、判断ログを単なる記録ではなく、</p>
<blockquote data-line="55" class="code-line">
<p data-line="55" class="code-line"><strong>判断軸・制約・責務を育てる蒸留槽</strong></p>
</blockquote>
<p data-line="57" class="code-line">として捉え直す。</p>
<p data-line="59" class="code-line">現場で生まれた判断理由を、その場限りの文章で終わらせない。<br>
判断ログに残った「ものさし」「境界」「誰が何を保証するか」を、人間が承認できる構造へ変換し、正式な設計資産へ昇格させる。</p>
<p data-line="62" class="code-line">そのための言葉とJSON構造まで、この記事で一度つないでみたい。</p>
<hr data-line="64" class="code-line">
<h2 id="%E3%81%8D%E3%81%A3%E3%81%8B%E3%81%91%EF%BC%9A400ks%E3%82%921%E4%BA%BA%E6%9C%88%E3%81%A7%E6%89%BF%E8%AA%8D%E3%81%99%E3%82%8B%E3%81%AB%E3%81%AF%EF%BC%9F" data-line="66" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8D%E3%81%A3%E3%81%8B%E3%81%91%EF%BC%9A400ks%E3%82%921%E4%BA%BA%E6%9C%88%E3%81%A7%E6%89%BF%E8%AA%8D%E3%81%99%E3%82%8B%E3%81%AB%E3%81%AF%EF%BC%9F" aria-hidden="true"></a> きっかけ：400Ksを1人月で承認するには？</h2>
<p data-line="68" class="code-line">前提として、私はCopilotにこんな問いを共有していた。</p>
<blockquote data-line="70" class="code-line">
<p data-line="70" class="code-line">AIが生成した400Ks規模のシステムを、1人月で承認するには？</p>
</blockquote>
<p data-line="72" class="code-line">普通に考えると、コードを全部読むのは難しい。</p>
<p data-line="74" class="code-line">では、人間は何を見るべきなのか。</p>
<p data-line="76" class="code-line">ここで、</p>
<blockquote data-line="78" class="code-line">
<p data-line="78" class="code-line">文脈が大事です</p>
</blockquote>
<p data-line="80" class="code-line">と言うだけでは、まだ承認できない。</p>
<p data-line="82" class="code-line">承認に必要なのは、もう少し分解された情報である。</p>
<ul data-line="84" class="code-line">
<li data-line="84" class="code-line">何を前提にしているのか</li>
<li data-line="85" class="code-line">何を判断基準にしているのか</li>
<li data-line="86" class="code-line">何を決めたのか</li>
<li data-line="87" class="code-line">なぜそう決めたのか</li>
<li data-line="88" class="code-line">何を守らなければならないのか</li>
<li data-line="89" class="code-line">誰が何を保証するのか</li>
<li data-line="90" class="code-line">何を観測できれば、その保証を承認できるのか</li>
<li data-line="91" class="code-line">どのリスクが未解決なのか</li>
</ul>
<p data-line="93" class="code-line">これらを全部まとめて「文脈」と呼ぶと、実務ではぼやける。</p>
<p data-line="95" class="code-line">だから分ける。</p>
<hr data-line="97" class="code-line">
<h2 id="%E3%81%BE%E3%81%9A%E3%80%81%E7%94%A8%E8%AA%9E%E3%82%92%E5%88%86%E3%81%91%E3%82%8B" data-line="99" class="code-line">
<a class="header-anchor-link" href="#%E3%81%BE%E3%81%9A%E3%80%81%E7%94%A8%E8%AA%9E%E3%82%92%E5%88%86%E3%81%91%E3%82%8B" aria-hidden="true"></a> まず、用語を分ける</h2>
<p data-line="101" class="code-line">いったん、こう置く。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="103"><span class="line"><span>主文脈 = 憲法</span></span>
<span class="line"><span>判断軸 = 何を優先するかを決めるものさし</span></span>
<span class="line"><span>制約 = 越えてはいけない境界</span></span>
<span class="line"><span>責務 = 誰が何を保証するか</span></span>
<span class="line"><span>判断ログ = 実際の判断と、その根拠・境界・結果を残す記録</span></span>
<span class="line"><span>思考ログ = 評議・迷い・違和感の記録</span></span>
<span class="line"><span>文脈 = この話を理解し、続きを始めるための土台</span></span>
<span class="line"><span></span></span></code></pre></div><table data-line="113" class="code-line">
<thead data-line="113" class="code-line">
<tr data-line="113" class="code-line">
<th>用語</th>
<th>何を残すか</th>
<th>一言でいうと</th>
<th>主な用途</th>
</tr>
</thead>
<tbody data-line="115" class="code-line">
<tr data-line="115" class="code-line">
<td><strong>思考ログ</strong></td>
<td>迷い・違和感・仮説・会話の揺れ</td>
<td>考えている途中</td>
<td>発見の種を残す</td>
</tr>
<tr data-line="116" class="code-line">
<td><strong>判断ログ</strong></td>
<td>決定・理由・適用条件・候補・リスク</td>
<td>個別判断の証跡</td>
<td>承認・説明・蒸留</td>
</tr>
<tr data-line="117" class="code-line">
<td><strong>文脈</strong></td>
<td>前提・目的・価値観・用語・継続方針</td>
<td>次回の土台</td>
<td>人やAIへの引き継ぎ</td>
</tr>
<tr data-line="118" class="code-line">
<td><strong>主文脈</strong></td>
<td>根本目的・守るべき方向性</td>
<td>憲法</td>
<td>判断全体の方向を守る</td>
</tr>
<tr data-line="119" class="code-line">
<td><strong>判断軸</strong></td>
<td>良し悪しや優先順位の基準</td>
<td>ものさし</td>
<td>複数案を評価する</td>
</tr>
<tr data-line="120" class="code-line">
<td><strong>制約</strong></td>
<td>禁止・必須・不変条件・適用境界</td>
<td>越えてはいけない線</td>
<td>暴走と事故を防ぐ</td>
</tr>
<tr data-line="121" class="code-line">
<td><strong>責務</strong></td>
<td>主体・対象・保証・境界</td>
<td>誰が何を保証するか</td>
<td>実装と承認の単位を作る</td>
</tr>
</tbody>
</table>
<p data-line="123" class="code-line">さらに短く言うと、こうである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="125"><span class="line"><span>思考ログ = ぐちゃぐちゃでよい</span></span>
<span class="line"><span>判断ログ = 決定と進化候補の証跡</span></span>
<span class="line"><span>文脈     = 次回以降の前提</span></span>
<span class="line"><span>判断軸   = 壁の内側で、どれを優先するか</span></span>
<span class="line"><span>制約     = 越えてはいけない壁</span></span>
<span class="line"><span>責務     = その壁と期待を、誰が保証するか</span></span>
<span class="line"><span>主文脈   = ものさし・壁・責務を支える土台</span></span>
<span class="line"><span></span></span></code></pre></div><hr data-line="135" class="code-line">
<h2 id="%E5%85%A8%E4%BD%93%E3%81%AE%E9%96%A2%E4%BF%82" data-line="137" class="code-line">
<a class="header-anchor-link" href="#%E5%85%A8%E4%BD%93%E3%81%AE%E9%96%A2%E4%BF%82" aria-hidden="true"></a> 全体の関係</h2>
<p data-line="139" class="code-line">全体を一枚にすると、次のようになる。</p>
<span class="embed-block zenn-embedded zenn-embedded-mermaid"><iframe id="zenn-embedded__7c8ad902d3749" src="https://embed.zenn.studio/mermaid#zenn-embedded__7c8ad902d3749" data-content="flowchart%20TD%0A%20%20%20%20A%5B%E6%80%9D%E8%80%83%E3%83%AD%E3%82%B0%3Cbr%2F%3E%E8%BF%B7%E3%81%84%E3%83%BB%E9%81%95%E5%92%8C%E6%84%9F%E3%83%BB%E4%BB%AE%E8%AA%AC%5D%20--%3E%20B%5B%E5%95%8F%E3%81%84%E3%81%AE%E7%99%BA%E7%94%9F%5D%0A%0A%20%20%20%20P%5B%E4%B8%BB%E6%96%87%E8%84%88%3Cbr%2F%3E%E7%9B%AE%E7%9A%84%E3%83%BB%E4%BE%A1%E5%80%A4%E8%A6%B3%E3%83%BB%E6%A0%B9%E6%9C%AC%E6%96%B9%E9%87%9D%5D%20--%3E%20AX%5B%E6%97%A2%E5%AD%98%E3%81%AE%E5%88%A4%E6%96%AD%E8%BB%B8%5D%0A%20%20%20%20P%20--%3E%20CO%5B%E6%97%A2%E5%AD%98%E3%81%AE%E5%88%B6%E7%B4%84%5D%0A%0A%20%20%20%20B%20--%3E%20D%5B%E5%88%A4%E6%96%AD%E5%80%99%E8%A3%9C%5D%0A%20%20%20%20AX%20--%3E%20D%0A%20%20%20%20CO%20--%3E%20D%0A%20%20%20%20W%5B%E4%BB%8A%E5%9B%9E%E3%81%AE%E4%BD%9C%E6%A5%AD%E6%9D%A1%E4%BB%B6%5D%20--%3E%20D%0A%0A%20%20%20%20D%20--%3E%20JL%5B%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%3Cbr%2F%3E%E4%BB%8A%E5%9B%9E%E4%BD%95%E3%82%92%E3%80%81%E3%81%AA%E3%81%9C%E6%B1%BA%E3%82%81%E3%81%9F%E3%81%8B%5D%0A%0A%20%20%20%20JL%20--%3E%20AC%5B%E5%88%A4%E6%96%AD%E8%BB%B8%E5%80%99%E8%A3%9C%5D%0A%20%20%20%20JL%20--%3E%20CC%5B%E5%88%B6%E7%B4%84%E5%80%99%E8%A3%9C%5D%0A%20%20%20%20JL%20--%3E%20RC%5B%E8%B2%AC%E5%8B%99%E5%80%99%E8%A3%9C%5D%0A%0A%20%20%20%20RC%20--%3E%20VG%5B%E6%A4%9C%E8%A8%BC%E5%8F%AF%E8%83%BD%E3%81%AA%E4%BF%9D%E8%A8%BC%E5%80%99%E8%A3%9C%5D%0A%20%20%20%20VG%20--%3E%20TP%5BTestPattern%E5%80%99%E8%A3%9C%5D%0A%20%20%20%20VG%20--%3E%20ED%5BExpectedDef%E5%80%99%E8%A3%9C%5D%0A%0A%20%20%20%20TP%20--%3E%20IMPL%5B%E5%AE%9F%E8%A3%85%E3%83%BB%E3%83%86%E3%82%B9%E3%83%88%5D%0A%20%20%20%20ED%20--%3E%20IMPL%0A%20%20%20%20IMPL%20--%3E%20RESULT%5BActual%20%2F%20Diff%20%2F%20%E7%B5%90%E6%9E%9C%E7%A2%BA%E8%AA%8D%5D%0A%0A%20%20%20%20RESULT%20--%3E%20AC%0A%20%20%20%20RESULT%20--%3E%20CC%0A%20%20%20%20RESULT%20--%3E%20RC%0A%0A%20%20%20%20AC%20--%3E%20AXR%5B%E5%88%A4%E6%96%AD%E8%BB%B8Registry%5D%0A%20%20%20%20CC%20--%3E%20COR%5B%E5%88%B6%E7%B4%84Registry%5D%0A%20%20%20%20RC%20--%3E%20RR%5B%E8%B2%AC%E5%8B%99.json%5D%0A%0A%20%20%20%20AXR%20--%3E%20AX%0A%20%20%20%20COR%20--%3E%20CO%0A%0A%20%20%20%20JL%20--%3E%20CTX%5B%E6%96%87%E8%84%88%E3%81%AE%E6%9B%B4%E6%96%B0%5D%0A%20%20%20%20CTX%20--%3E%20NEXT%5B%E6%AC%A1%E3%81%AE%E4%BA%BA%E3%83%BB%E6%AC%A1%E3%81%AEAI%E3%81%B8%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%8E%5D" frameborder="0" scrolling="no" loading="lazy"></iframe></span><p data-line="182" class="code-line">判断ログには、二方向の流れがある。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="184"><span class="line"><span>上から下:</span></span>
<span class="line"><span>既存の判断軸・制約</span></span>
<span class="line"><span>＋ 今回の作業条件</span></span>
<span class="line"><span>＋ 今回の解釈</span></span>
<span class="line"><span>＝ 今回の判断</span></span>
<span class="line"><span></span></span>
<span class="line"><span>下から上:</span></span>
<span class="line"><span>今回の判断理由</span></span>
<span class="line"><span>＋ 観測された結果</span></span>
<span class="line"><span>＋ 再利用可能な構造</span></span>
<span class="line"><span>＝ 新しい判断軸・制約・責務の候補</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="198" class="code-line">判断ログは、上位ルールを現場へ適用した証跡である。</p>
<p data-line="200" class="code-line">同時に、現場から新しい設計資産を育てる観測地点でもある。</p>
<hr data-line="202" class="code-line">
<h2 id="%E6%80%9D%E8%80%83%E3%83%AD%E3%82%B0%E3%81%A8%E3%81%AF%E4%BD%95%E3%81%8B" data-line="204" class="code-line">
<a class="header-anchor-link" href="#%E6%80%9D%E8%80%83%E3%83%AD%E3%82%B0%E3%81%A8%E3%81%AF%E4%BD%95%E3%81%8B" aria-hidden="true"></a> 思考ログとは何か</h2>
<p data-line="206" class="code-line">思考ログとは、まだ結論になっていないものを残す場所である。</p>
<p data-line="208" class="code-line">たとえば、こういうもの。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="210"><span class="line"><span>成果指標だけでAI協働を説明すると、何かが抜け落ちる気がする。</span></span>
<span class="line"><span>自分が価値を感じているのは、短期的な作業時間だけではない。</span></span>
<span class="line"><span>判断理由が残ること。</span></span>
<span class="line"><span>差分を再利用できること。</span></span>
<span class="line"><span>次の人やAIが、続きから考えられること。</span></span>
<span class="line"><span>この価値を、どうすれば承認可能な言葉へ変換できるだろう。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="219" class="code-line">これは判断ではない。</p>
<p data-line="221" class="code-line">しかし、とても重要である。</p>
<p data-line="223" class="code-line">ここに違和感の火種があるからだ。</p>
<p data-line="225" class="code-line">思考ログは、きれいにしすぎなくてよい。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="227"><span class="line"><span>なんか違う</span></span>
<span class="line"><span>まだ言葉にできない</span></span>
<span class="line"><span>たぶん、ここに本質がある</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="233" class="code-line">この温度が、あとで判断を生む。</p>
<hr data-line="235" class="code-line">
<h2 id="%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%A8%E3%81%AF%E4%BD%95%E3%81%8B" data-line="237" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%A8%E3%81%AF%E4%BD%95%E3%81%8B" aria-hidden="true"></a> 判断ログとは何か</h2>
<p data-line="239" class="code-line">判断ログとは、分岐点で何を選んだかを残す記録である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="241"><span class="line"><span>判断:</span></span>
<span class="line"><span>AI協働の説明では、「文脈」という言葉だけで押し切らない。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>理由:</span></span>
<span class="line"><span>文脈という言葉が広すぎると、</span></span>
<span class="line"><span>前提・判断基準・決定・制約・責務の違いが見えなくなるため。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>採用する言い分け:</span></span>
<span class="line"><span>- 思考ログ</span></span>
<span class="line"><span>- 判断ログ</span></span>
<span class="line"><span>- 文脈</span></span>
<span class="line"><span>- 判断軸</span></span>
<span class="line"><span>- 制約</span></span>
<span class="line"><span>- 責務</span></span>
<span class="line"><span></span></span>
<span class="line"><span>捨てた案:</span></span>
<span class="line"><span>全部を「文脈ログ」と呼ぶ案。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>リスク:</span></span>
<span class="line"><span>言葉が増え、初見では複雑に見える可能性がある。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>次アクション:</span></span>
<span class="line"><span>各用語を、承認や設計資産の用途へ接続する。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="267" class="code-line">これだけでも、単なる議事録より強い。</p>
<p data-line="269" class="code-line">さらに判断ログを育てるなら、既存の判断軸や制約との関係も残したい。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="271"><span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "decision_basis"</span><span style="color:#E1E4E8">: {</span></span>
<span class="line"><span style="color:#79B8FF">    "applied_axes"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#E1E4E8">      {</span></span>
<span class="line"><span style="color:#79B8FF">        "axis_id"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"axis_explainable_structure"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">        "interpretation"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"概念を承認可能な単位へ分解する"</span></span>
<span class="line"><span style="color:#E1E4E8">      }</span></span>
<span class="line"><span style="color:#E1E4E8">    ],</span></span>
<span class="line"><span style="color:#79B8FF">    "applied_constraints"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#E1E4E8">      {</span></span>
<span class="line"><span style="color:#79B8FF">        "constraint_id"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"constraint_no_ambiguous_approval"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">        "interpretation"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"承認対象を曖昧な総称だけで表現しない"</span></span>
<span class="line"><span style="color:#E1E4E8">      }</span></span>
<span class="line"><span style="color:#E1E4E8">    ],</span></span>
<span class="line"><span style="color:#79B8FF">    "facts"</span><span style="color:#E1E4E8">: [],</span></span>
<span class="line"><span style="color:#79B8FF">    "assumptions"</span><span style="color:#E1E4E8">: []</span></span>
<span class="line"><span style="color:#E1E4E8">  }</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="292" class="code-line">こうしておけば、判断を担当者の好みではなく、</p>
<blockquote data-line="294" class="code-line">
<p data-line="294" class="code-line">どの判断軸と制約を、今回どう適用したか</p>
</blockquote>
<p data-line="296" class="code-line">として追跡できる。</p>
<hr data-line="298" class="code-line">
<h2 id="keyfield%E3%81%8C%E3%80%81%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%AE%E8%A6%8B%E3%81%88%E6%96%B9%E3%82%92%E5%A4%89%E3%81%88%E3%81%9F" data-line="300" class="code-line">
<a class="header-anchor-link" href="#keyfield%E3%81%8C%E3%80%81%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%AE%E8%A6%8B%E3%81%88%E6%96%B9%E3%82%92%E5%A4%89%E3%81%88%E3%81%9F" aria-hidden="true"></a> <code>keyField</code>が、判断ログの見え方を変えた</h2>
<p data-line="302" class="code-line">Studioくんへ <strong>Studio JSON Round Trip</strong> を追加し、AIが生成したJSONを画面へ貼り付ける実験をしていたとき、判断ログの見え方が変わった。</p>
<p data-line="304" class="code-line">ViewDefには、次の定義があった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="306"><span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "dataPath"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"$.work_items"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "keyField"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"work_item_id"</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="313" class="code-line">ところが、<code>work_item_id</code>は重複登録できた。</p>
<p data-line="315" class="code-line"><code>keyField</code>と書いてあるのに、一意性は保証されていなかった。</p>
<p data-line="317" class="code-line">そこで、次の問いが生まれた。</p>
<blockquote data-line="319" class="code-line">
<p data-line="319" class="code-line">キーとして設定した値は、必ず重複チェックし、一意であることを確認するべきではないか。</p>
</blockquote>
<p data-line="321" class="code-line">これは判断軸なのか。制約なのか。責務なのか。</p>
<p data-line="323" class="code-line">答えは、役割を分ければ三つとも存在する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="325"><span class="line"><span>判断軸:</span></span>
<span class="line"><span>編集の自由度や操作上の利便性より、</span></span>
<span class="line"><span>データのIdentity整合性と追跡可能性を優先する。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>制約:</span></span>
<span class="line"><span>keyFieldに指定された値は、</span></span>
<span class="line"><span>対象Grid内で必須かつ一意でなければならない。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>責務:</span></span>
<span class="line"><span>Grid Runtimeは、</span></span>
<span class="line"><span>新規追加・編集・PasteJSON・F12反映・保存の各確定経路で、</span></span>
<span class="line"><span>keyFieldのIdentity整合性を保証する。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="340" class="code-line">同じ出来事から生まれているが、役割は違う。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="342"><span class="line"><span>判断軸 = なぜ、それを優先するのか</span></span>
<span class="line"><span>制約   = 何が必ず成立しなければならないか</span></span>
<span class="line"><span>責務   = 誰が、どの境界で、その成立を保証するか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="348" class="code-line">この三つを分けた瞬間、判断ログは「理由の記録」から「設計資産の原料」へ変わった。</p>
<hr data-line="350" class="code-line">
<h2 id="%E5%BC%B7%E3%81%84%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%AF%E3%80%81%E6%9C%AA%E6%9D%A5%E3%81%AE%E6%A7%8B%E9%80%A0%E3%82%92%E6%8C%81%E3%81%A4" data-line="352" class="code-line">
<a class="header-anchor-link" href="#%E5%BC%B7%E3%81%84%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%AF%E3%80%81%E6%9C%AA%E6%9D%A5%E3%81%AE%E6%A7%8B%E9%80%A0%E3%82%92%E6%8C%81%E3%81%A4" aria-hidden="true"></a> 強い判断ログは、未来の構造を持つ</h2>
<p data-line="354" class="code-line">最初に作った判断ログは、次の項目を持っていた。</p>
<table data-line="356" class="code-line">
<thead data-line="356" class="code-line">
<tr data-line="356" class="code-line">
<th>項目</th>
<th>役割</th>
</tr>
</thead>
<tbody data-line="358" class="code-line">
<tr data-line="358" class="code-line">
<td><code>decision</code></td>
<td>何を決めたか</td>
</tr>
<tr data-line="359" class="code-line">
<td><code>reason</code></td>
<td>なぜ決めたか</td>
</tr>
<tr data-line="360" class="code-line">
<td><code>applied_axes</code></td>
<td>何を物差しにしたか</td>
</tr>
<tr data-line="361" class="code-line">
<td><code>conditions</code></td>
<td>どんな条件で適用するか</td>
</tr>
<tr data-line="362" class="code-line">
<td><code>exceptions</code></td>
<td>どこでは適用しないか</td>
</tr>
<tr data-line="363" class="code-line">
<td><code>expected_behavior</code></td>
<td>実装はどう振る舞うべきか</td>
</tr>
<tr data-line="364" class="code-line">
<td><code>acceptance_criteria</code></td>
<td>何を確認すれば承認できるか</td>
</tr>
<tr data-line="365" class="code-line">
<td><code>test_pattern_seed</code></td>
<td>どんなテストへ展開できるか</td>
</tr>
<tr data-line="366" class="code-line">
<td><code>remaining_risks</code></td>
<td>まだ何が決まっていないか</td>
</tr>
</tbody>
</table>
<p data-line="368" class="code-line">この構造は、一つの判断から次をつないでいる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="370"><span class="line"><span>意味</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>適用範囲</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>期待する振る舞い</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>観測可能な結果</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>テストパターン</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>未解決事項</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="384" class="code-line">ただし、運用していくと、いくつかの言葉はさらに分けた方がよいと分かった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="386"><span class="line"><span>conditions</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>applicability_conditions</span></span>
<span class="line"><span></span></span>
<span class="line"><span>exceptions</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>non_applicability_conditions</span></span>
<span class="line"><span>＋ out_of_scope</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="397" class="code-line">たとえば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="399"><span class="line"><span>keyField未指定Grid</span></span>
<span class="line"><span>= 非適用条件</span></span>
<span class="line"><span></span></span>
<span class="line"><span>異なるGrid間</span></span>
<span class="line"><span>= 適用範囲の境界</span></span>
<span class="line"><span></span></span>
<span class="line"><span>複合キー</span></span>
<span class="line"><span>= 今回の対象外</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="410" class="code-line">「例外」という一語に丸めずに分けることで、AIが適用範囲を安全に扱いやすくなる。</p>
<hr data-line="412" class="code-line">
<h2 id="%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%8B%E3%82%89%E3%80%81%E4%BD%95%E3%82%92%E8%92%B8%E7%95%99%E3%81%99%E3%82%8B%E3%81%AE%E3%81%8B" data-line="414" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%8B%E3%82%89%E3%80%81%E4%BD%95%E3%82%92%E8%92%B8%E7%95%99%E3%81%99%E3%82%8B%E3%81%AE%E3%81%8B" aria-hidden="true"></a> 判断ログから、何を蒸留するのか</h2>
<p data-line="416" class="code-line">判断ログの<code>reason</code>には、異なる種類の情報が混ざる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="418"><span class="line"><span>判断理由</span></span>
<span class="line"><span>├─ 既存の判断軸を適用した理由</span></span>
<span class="line"><span>├─ 既存の制約を適用した理由</span></span>
<span class="line"><span>├─ 新しい判断軸候補</span></span>
<span class="line"><span>├─ 新しい制約候補</span></span>
<span class="line"><span>├─ 新しい責務候補</span></span>
<span class="line"><span>├─ 事実</span></span>
<span class="line"><span>├─ 仮定</span></span>
<span class="line"><span>└─ リスク・未解決事項</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="430" class="code-line">これらを全部、自由記述の中へ閉じ込めると、あとから正式資産へ昇格させにくい。</p>
<p data-line="432" class="code-line">そこで、次のように分ける。</p>
<table data-line="434" class="code-line">
<thead data-line="434" class="code-line">
<tr data-line="434" class="code-line">
<th>項目</th>
<th>意味</th>
<th>将来の扱い</th>
</tr>
</thead>
<tbody data-line="436" class="code-line">
<tr data-line="436" class="code-line">
<td><code>applied_axes</code></td>
<td>既存判断軸を今回使った</td>
<td>適用実績</td>
</tr>
<tr data-line="437" class="code-line">
<td><code>applied_constraints</code></td>
<td>既存制約を今回使った</td>
<td>適用実績</td>
</tr>
<tr data-line="438" class="code-line">
<td><code>axis_candidates</code></td>
<td>新しく生まれた優先基準</td>
<td>判断軸Registry候補</td>
</tr>
<tr data-line="439" class="code-line">
<td><code>constraint_candidates</code></td>
<td>新しく生まれた境界・不変条件</td>
<td>制約Registry候補</td>
</tr>
<tr data-line="440" class="code-line">
<td><code>responsibility_candidates</code></td>
<td>新しく生まれた保証主体と責務</td>
<td>責務.json候補</td>
</tr>
<tr data-line="441" class="code-line">
<td><code>facts</code></td>
<td>観測された事実</td>
<td>判断根拠</td>
</tr>
<tr data-line="442" class="code-line">
<td><code>assumptions</code></td>
<td>成立すると仮定した前提</td>
<td>再確認対象</td>
</tr>
<tr data-line="443" class="code-line">
<td><code>remaining_risks</code></td>
<td>まだ決めていないこと</td>
<td>次の判断入口</td>
</tr>
</tbody>
</table>
<p data-line="445" class="code-line">重要なのは、<strong>適用した既存資産</strong>と<strong>今回新しく生まれた候補</strong>を分けることだ。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="447"><span class="line"><span>applied_axes / applied_constraints</span></span>
<span class="line"><span>= すでに承認済みの資産を今回使った</span></span>
<span class="line"><span></span></span>
<span class="line"><span>axis_candidates / constraint_candidates / responsibility_candidates</span></span>
<span class="line"><span>= 今回の経験から新しい候補が生まれた</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="455" class="code-line">一回だけ出た判断理由を、そのまま全体ルールへ昇格させないためにも、この区別は必要である。</p>
<hr data-line="457" class="code-line">
<h2 id="%E5%88%B6%E7%B4%84%E3%81%B8%E8%92%B8%E7%95%99%E3%81%95%E3%82%8C%E3%82%8B%E8%A8%80%E8%91%89" data-line="459" class="code-line">
<a class="header-anchor-link" href="#%E5%88%B6%E7%B4%84%E3%81%B8%E8%92%B8%E7%95%99%E3%81%95%E3%82%8C%E3%82%8B%E8%A8%80%E8%91%89" aria-hidden="true"></a> 制約へ蒸留される言葉</h2>
<p data-line="461" class="code-line">制約へ蒸留される中心概念は、</p>
<blockquote data-line="463" class="code-line">
<p data-line="463" class="code-line"><strong>守るべき境界</strong><br>
<strong>常に成立させたい不変条件（Invariant）</strong></p>
</blockquote>
<p data-line="466" class="code-line">である。</p>
<p data-line="468" class="code-line">判断理由の文章では、次の言い回しが制約候補のサインになる。</p>
<table data-line="470" class="code-line">
<thead data-line="470" class="code-line">
<tr data-line="470" class="code-line">
<th>言葉の型</th>
<th>制約候補の型</th>
</tr>
</thead>
<tbody data-line="472" class="code-line">
<tr data-line="472" class="code-line">
<td>必ず〜する</td>
<td>必須制約</td>
</tr>
<tr data-line="473" class="code-line">
<td>〜してはならない</td>
<td>禁止制約</td>
</tr>
<tr data-line="474" class="code-line">
<td>常に〜である</td>
<td>不変条件</td>
</tr>
<tr data-line="475" class="code-line">
<td>〜の場合のみ許可する</td>
<td>許可条件</td>
</tr>
<tr data-line="476" class="code-line">
<td>〜以上／以下</td>
<td>範囲制約</td>
</tr>
<tr data-line="477" class="code-line">
<td>〜より前に／後に</td>
<td>順序制約</td>
</tr>
<tr data-line="478" class="code-line">
<td>〜までは変更しない</td>
<td>ライフサイクル制約</td>
</tr>
<tr data-line="479" class="code-line">
<td>失敗した場合は〜する</td>
<td>Failure Policy</td>
</tr>
<tr data-line="480" class="code-line">
<td>〜の場合は適用しない</td>
<td>非適用条件</td>
</tr>
<tr data-line="481" class="code-line">
<td>例外は〜のみ</td>
<td>例外境界</td>
</tr>
</tbody>
</table>
<p data-line="483" class="code-line">英語の強い語に寄せるなら、次の三つである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="485"><span class="line"><span>MUST</span></span>
<span class="line"><span>MUST NOT</span></span>
<span class="line"><span>INVARIANT</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="491" class="code-line">今回の<code>keyField</code>は、まさにInvariantである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="493"><span class="line"><span>同一Grid内で、keyFieldは常に必須かつ一意である。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="497" class="code-line">新規追加、通常編集、PasteJSON、F12反映、ファイル保存。<br>
どの経路を通っても成立し続けなければならない。</p>
<p data-line="500" class="code-line">安全に機械適用する制約候補には、一文だけでなく次の情報が必要になる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="502"><span class="line"><span>statement</span></span>
<span class="line"><span>constraint_type</span></span>
<span class="line"><span>scope</span></span>
<span class="line"><span>applicability_conditions</span></span>
<span class="line"><span>non_applicability_conditions</span></span>
<span class="line"><span>out_of_scope</span></span>
<span class="line"><span>enforcement_points</span></span>
<span class="line"><span>violation_behavior</span></span>
<span class="line"><span>evidence_decision_ids</span></span>
<span class="line"><span></span></span></code></pre></div><hr data-line="514" class="code-line">
<h2 id="%E8%B2%AC%E5%8B%99%E3%81%A8%E3%81%84%E3%81%86%E3%80%81%E3%82%82%E3%81%86%E4%B8%80%E3%81%A4%E3%81%AE%E6%98%87%E6%A0%BC%E5%85%88" data-line="516" class="code-line">
<a class="header-anchor-link" href="#%E8%B2%AC%E5%8B%99%E3%81%A8%E3%81%84%E3%81%86%E3%80%81%E3%82%82%E3%81%86%E4%B8%80%E3%81%A4%E3%81%AE%E6%98%87%E6%A0%BC%E5%85%88" aria-hidden="true"></a> 責務という、もう一つの昇格先</h2>
<p data-line="518" class="code-line">判断ログから蒸留されるのは、判断軸と制約だけではない。</p>
<p data-line="520" class="code-line"><code>expected_behavior</code>を見ていると、</p>
<blockquote data-line="522" class="code-line">
<p data-line="522" class="code-line">この振る舞いを、誰が保証するのか</p>
</blockquote>
<p data-line="524" class="code-line">という問いが生まれる。</p>
<p data-line="526" class="code-line">ここで責務が必要になる。</p>
<p data-line="528" class="code-line">責務は、単なる期待動作ではない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="530"><span class="line"><span>責務</span></span>
<span class="line"><span>= 主体</span></span>
<span class="line"><span>+ 目的</span></span>
<span class="line"><span>+ 対象</span></span>
<span class="line"><span>+ 適用条件</span></span>
<span class="line"><span>+ 保証</span></span>
<span class="line"><span>+ 境界</span></span>
<span class="line"><span>+ 対象外</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="541" class="code-line">今回の<code>keyField</code>なら、次のようになる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="543"><span class="line"><span>主体:</span></span>
<span class="line"><span>Grid Runtime</span></span>
<span class="line"><span></span></span>
<span class="line"><span>目的:</span></span>
<span class="line"><span>編集・更新・参照・差分・履歴の対象を一意に追跡可能にする</span></span>
<span class="line"><span></span></span>
<span class="line"><span>対象:</span></span>
<span class="line"><span>ViewDefでkeyFieldが指定された同一Grid内の行集合</span></span>
<span class="line"><span></span></span>
<span class="line"><span>保証:</span></span>
<span class="line"><span>- keyFieldが空の行を確定しない</span></span>
<span class="line"><span>- 同一Grid内の重複を確定しない</span></span>
<span class="line"><span>- 自身のkeyFieldを維持した更新は許可する</span></span>
<span class="line"><span></span></span>
<span class="line"><span>対象外:</span></span>
<span class="line"><span>- 異なるGrid間の一意性</span></span>
<span class="line"><span>- 複合キー</span></span>
<span class="line"><span>- 外部ファイル横断一意性</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="564" class="code-line">つまり、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="566"><span class="line"><span>制約 = 成立しなければならない境界</span></span>
<span class="line"><span>責務 = 誰が、その境界と期待する結果を保証するか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="571" class="code-line">である。</p>
<hr data-line="573" class="code-line">
<h2 id="%E8%B2%AC%E5%8B%99.json%E3%82%92%E3%80%81%E6%98%87%E6%A0%BC%E5%85%88%E3%81%AE%E6%AD%A3%E8%A7%A3%E5%BD%A2%E3%81%A8%E3%81%97%E3%81%A6%E6%89%B1%E3%81%86" data-line="575" class="code-line">
<a class="header-anchor-link" href="#%E8%B2%AC%E5%8B%99.json%E3%82%92%E3%80%81%E6%98%87%E6%A0%BC%E5%85%88%E3%81%AE%E6%AD%A3%E8%A7%A3%E5%BD%A2%E3%81%A8%E3%81%97%E3%81%A6%E6%89%B1%E3%81%86" aria-hidden="true"></a> 責務.jsonを、昇格先の正解形として扱う</h2>
<p data-line="577" class="code-line">責務を正式資産にするなら、責務.jsonには少なくとも次が必要になる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="579"><span class="line"><span>responsibility_cd</span></span>
<span class="line"><span>name</span></span>
<span class="line"><span>summary</span></span>
<span class="line"><span>purpose</span></span>
<span class="line"><span>source_file</span></span>
<span class="line"><span>interface_name</span></span>
<span class="line"><span>in_scope</span></span>
<span class="line"><span>out_of_scope</span></span>
<span class="line"><span>constraint_ids</span></span>
<span class="line"><span>guarantees</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="592" class="code-line">特に重要なのが、<code>guarantees</code>である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="594"><span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "guarantee_id"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"search_filter_g001"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "guarantee_type"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"rule"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "condition"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"有効な検索条件が1件以上指定された場合"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "guarantee"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"すべての検索条件に一致する行だけが結果に含まれる。"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "observable_result"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"結果行IDが条件一致行IDと一致し、不一致行を含まない。"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "expected_def_type"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"StateExpectedDef"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "test_pattern_seed"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"条件一致行だけを返す基本パターン"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "priority"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"high"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "enabled"</span><span style="color:#E1E4E8">: </span><span style="color:#79B8FF">true</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="608" class="code-line">この一行は、単なる仕様一覧ではない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="610"><span class="line"><span>condition</span></span>
<span class="line"><span>= いつ保証するか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>guarantee</span></span>
<span class="line"><span>= 何を保証するか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>observable_result</span></span>
<span class="line"><span>= 何が観測できれば、保証が成立したと言えるか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>expected_def_type</span></span>
<span class="line"><span>= その観測結果を、どの判定モデルで評価するか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>test_pattern_seed</span></span>
<span class="line"><span>= 何を試して確認するか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="627" class="code-line">この組み合わせ全体を、ここでは<strong>検証可能な保証</strong>と呼ぶ。</p>
<hr data-line="629" class="code-line">
<h2 id="%E6%A4%9C%E8%A8%BC%E5%8F%AF%E8%83%BD%E3%81%AA%E4%BF%9D%E8%A8%BC%E3%81%AF%E3%80%81%E8%B2%AC%E5%8B%99%E3%81%AE%E6%89%BF%E8%AA%8D%E6%9D%A1%E4%BB%B6%E3%81%A7%E3%81%82%E3%82%8B" data-line="631" class="code-line">
<a class="header-anchor-link" href="#%E6%A4%9C%E8%A8%BC%E5%8F%AF%E8%83%BD%E3%81%AA%E4%BF%9D%E8%A8%BC%E3%81%AF%E3%80%81%E8%B2%AC%E5%8B%99%E3%81%AE%E6%89%BF%E8%AA%8D%E6%9D%A1%E4%BB%B6%E3%81%A7%E3%81%82%E3%82%8B" aria-hidden="true"></a> 検証可能な保証は、責務の承認条件である</h2>
<p data-line="633" class="code-line">責務を宣言するだけでは、承認できない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="635"><span class="line"><span>検索条件を正しく評価する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="639" class="code-line">だけでは、「正しく」が何を意味するのか分からない。</p>
<p data-line="641" class="code-line">責務.jsonの<code>guarantees</code>を、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="643"><span class="line"><span>TestPattern候補</span></span>
<span class="line"><span>＋ 観測可能な結果</span></span>
<span class="line"><span>＋ ExpectedDef型</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="649" class="code-line">まで構造化すると、人間が確認可能になる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="651"><span class="line"><span>責務:</span></span>
<span class="line"><span>検索Runtimeは、条件へ一致する行だけを返す</span></span>
<span class="line"><span></span></span>
<span class="line"><span>TestPattern候補:</span></span>
<span class="line"><span>条件一致行だけを返す基本パターン</span></span>
<span class="line"><span></span></span>
<span class="line"><span>観測可能な結果:</span></span>
<span class="line"><span>結果行IDが条件一致行IDと一致し、不一致行を含まない</span></span>
<span class="line"><span></span></span>
<span class="line"><span>ExpectedDef型:</span></span>
<span class="line"><span>StateExpectedDef</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="665" class="code-line">このとき、責務.jsonの「検証可能な保証」一行一行が、実質的なAcceptance Criteriaになる。</p>
<p data-line="667" class="code-line">より正確には、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="669"><span class="line"><span>責務の承認条件</span></span>
<span class="line"><span>=</span></span>
<span class="line"><span>保証</span></span>
<span class="line"><span>＋ TestPattern候補</span></span>
<span class="line"><span>＋ 観測可能な結果</span></span>
<span class="line"><span>＋ ExpectedDef型</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="678" class="code-line">である。</p>
<p data-line="680" class="code-line"><code>test_pattern_seed</code>は「どう試すか」。<br>
<code>observable_result</code>は「何が見えれば成功か」。<br>
<code>expected_def_type</code>は「どう判定するか」。</p>
<p data-line="684" class="code-line">この三つが保証へ接続されることで、責務は人間が承認できる意味単位になる。</p>
<hr data-line="686" class="code-line">
<h2 id="%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%A8%E8%B2%AC%E5%8B%99.json%E3%81%AE%E8%A8%80%E8%91%89%E3%82%92%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B" data-line="688" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%A8%E8%B2%AC%E5%8B%99.json%E3%81%AE%E8%A8%80%E8%91%89%E3%82%92%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B" aria-hidden="true"></a> 判断ログと責務.jsonの言葉をそろえる</h2>
<p data-line="690" class="code-line">ここで、大切な設計方針が生まれる。</p>
<blockquote data-line="692" class="code-line">
<p data-line="692" class="code-line">判断ログの中に責務の種を残すなら、昇格先の責務.jsonと同じ言葉を使うか、明示的にマッピングできるようにする。</p>
</blockquote>
<p data-line="694" class="code-line">判断ログと責務.jsonの対応は、次のようになる。</p>
<table data-line="696" class="code-line">
<thead data-line="696" class="code-line">
<tr data-line="696" class="code-line">
<th>判断ログ側</th>
<th>責務.json側</th>
</tr>
</thead>
<tbody data-line="698" class="code-line">
<tr data-line="698" class="code-line">
<td><code>reason</code></td>
<td>
<code>purpose</code>が必要になった背景</td>
</tr>
<tr data-line="699" class="code-line">
<td><code>applied_constraints</code></td>
<td><code>constraint_ids</code></td>
</tr>
<tr data-line="700" class="code-line">
<td><code>applicability_conditions</code></td>
<td>
<code>in_scope</code>または<code>guarantees.condition</code>
</td>
</tr>
<tr data-line="701" class="code-line">
<td>
<code>non_applicability_conditions</code> / <code>out_of_scope</code>
</td>
<td><code>out_of_scope</code></td>
</tr>
<tr data-line="702" class="code-line">
<td><code>expected_behavior</code></td>
<td><code>guarantees.guarantee</code></td>
</tr>
<tr data-line="703" class="code-line">
<td><code>acceptance_criteria</code></td>
<td><code>guarantees.observable_result</code></td>
</tr>
<tr data-line="704" class="code-line">
<td><code>test_pattern_seed</code></td>
<td><code>guarantees.test_pattern_seed</code></td>
</tr>
<tr data-line="705" class="code-line">
<td>Expected分類候補</td>
<td><code>guarantees.expected_def_type</code></td>
</tr>
<tr data-line="706" class="code-line">
<td><code>remaining_risks</code></td>
<td>
<code>notes</code>または次の判断候補</td>
</tr>
<tr data-line="707" class="code-line">
<td><code>responsibility_candidates</code></td>
<td>責務.json本体</td>
</tr>
</tbody>
</table>
<p data-line="709" class="code-line">特に、次の三本が重要である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="711"><span class="line"><span>expected_behavior</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>guarantee</span></span>
<span class="line"><span></span></span>
<span class="line"><span>acceptance_criteria</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>observable_result</span></span>
<span class="line"><span></span></span>
<span class="line"><span>test_pattern_seed</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>test_pattern_seed</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="725" class="code-line">判断ログで使う言葉と正式資産の言葉がそろっていれば、情報を失わずに昇格できる。</p>
<hr data-line="727" class="code-line">
<h2 id="%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E6%9C%AC%E4%BD%93%E3%81%A8%E3%80%81%E6%98%87%E6%A0%BC%E5%80%99%E8%A3%9C%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%AF%E5%88%86%E3%81%91%E3%82%8B" data-line="729" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E6%9C%AC%E4%BD%93%E3%81%A8%E3%80%81%E6%98%87%E6%A0%BC%E5%80%99%E8%A3%9C%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%AF%E5%88%86%E3%81%91%E3%82%8B" aria-hidden="true"></a> 判断ログ本体と、昇格候補ブロックは分ける</h2>
<p data-line="731" class="code-line">ただし、判断ログそのものを責務.jsonへ変えてはいけない。</p>
<p data-line="733" class="code-line">両者には役割の違いがある。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="735"><span class="line"><span>判断ログ</span></span>
<span class="line"><span>= 今回の判断原文と証跡</span></span>
<span class="line"><span></span></span>
<span class="line"><span>責務候補</span></span>
<span class="line"><span>= 責務.jsonへ昇格するための中間構造</span></span>
<span class="line"><span></span></span>
<span class="line"><span>責務.json</span></span>
<span class="line"><span>= 人間が承認した正式資産</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="746" class="code-line">そこで、判断ログは二層にする。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="748"><span class="line"><span>判断ログ本体</span></span>
<span class="line"><span>= 人間が自然な言葉で、何をなぜ決めたかを書く</span></span>
<span class="line"><span></span></span>
<span class="line"><span>昇格候補ブロック</span></span>
<span class="line"><span>= 昇格先と同じ語彙で、AIが構造化候補を提示する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="756" class="code-line">たとえば、次のような形である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="758"><span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "decision"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"keyFieldをIdentity契約として扱う。"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "reason"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"重複すると、編集・参照・履歴の対象を一意に追跡できないため。"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"></span>
<span class="line"><span style="color:#79B8FF">  "decision_basis"</span><span style="color:#E1E4E8">: {</span></span>
<span class="line"><span style="color:#79B8FF">    "applied_axes"</span><span style="color:#E1E4E8">: [],</span></span>
<span class="line"><span style="color:#79B8FF">    "applied_constraints"</span><span style="color:#E1E4E8">: [],</span></span>
<span class="line"><span style="color:#79B8FF">    "facts"</span><span style="color:#E1E4E8">: [],</span></span>
<span class="line"><span style="color:#79B8FF">    "assumptions"</span><span style="color:#E1E4E8">: []</span></span>
<span class="line"><span style="color:#E1E4E8">  },</span></span>
<span class="line"></span>
<span class="line"><span style="color:#79B8FF">  "evolution_candidates"</span><span style="color:#E1E4E8">: {</span></span>
<span class="line"><span style="color:#79B8FF">    "axis_candidates"</span><span style="color:#E1E4E8">: [],</span></span>
<span class="line"><span style="color:#79B8FF">    "constraint_candidates"</span><span style="color:#E1E4E8">: [],</span></span>
<span class="line"><span style="color:#79B8FF">    "responsibility_candidates"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#E1E4E8">      {</span></span>
<span class="line"><span style="color:#79B8FF">        "candidate_id"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"responsibility_grid_identity_integrity"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">        "summary"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"keyFieldが指定されたGridのIdentity整合性を保証する。"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">        "purpose"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"編集・更新・参照・差分・履歴の対象を一意に追跡可能にする。"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">        "in_scope"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#9ECBFF">          "keyFieldが指定された同一Grid内の行"</span></span>
<span class="line"><span style="color:#E1E4E8">        ],</span></span>
<span class="line"><span style="color:#79B8FF">        "out_of_scope"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#9ECBFF">          "異なるGrid間の一意性"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#9ECBFF">          "複合キー"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#9ECBFF">          "外部ファイル横断一意性"</span></span>
<span class="line"><span style="color:#E1E4E8">        ],</span></span>
<span class="line"><span style="color:#79B8FF">        "constraint_ids"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#9ECBFF">          "constraint_keyfield_required_unique"</span></span>
<span class="line"><span style="color:#E1E4E8">        ],</span></span>
<span class="line"><span style="color:#79B8FF">        "guarantees"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#E1E4E8">          {</span></span>
<span class="line"><span style="color:#79B8FF">            "condition"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"新規行または既存行を確定する場合"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">            "guarantee"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"同一Grid内で重複するkeyField値を確定しない。"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">            "observable_result"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"既存IDと同じIDを持つ別行は、F12反映または保存できない。"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">            "expected_def_type"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"RuleExpectedDef"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">            "test_pattern_seed"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"既存IDと同じIDを新規行へ指定する重複パターン"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">            "priority"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"high"</span></span>
<span class="line"><span style="color:#E1E4E8">          }</span></span>
<span class="line"><span style="color:#E1E4E8">        ],</span></span>
<span class="line"><span style="color:#79B8FF">        "promotion_status"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"candidate"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">        "derived_from_decision_ids"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#9ECBFF">          "decision_keyfield_identity_contract_001"</span></span>
<span class="line"><span style="color:#E1E4E8">        ]</span></span>
<span class="line"><span style="color:#E1E4E8">      }</span></span>
<span class="line"><span style="color:#E1E4E8">    ]</span></span>
<span class="line"><span style="color:#E1E4E8">  },</span></span>
<span class="line"></span>
<span class="line"><span style="color:#79B8FF">  "remaining_risks"</span><span style="color:#E1E4E8">: []</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="811" class="code-line">判断ログ本体は、人間が意味を理解する場所である。</p>
<p data-line="813" class="code-line">昇格候補ブロックは、AIと機械処理が正式資産へ接続する場所である。</p>
<p data-line="815" class="code-line">この二層構造なら、自然な文章と構造化データのどちらも失わない。</p>
<hr data-line="817" class="code-line">
<h2 id="%E3%82%AD%E3%83%BC%E3%83%AF%E3%83%BC%E3%83%89%E3%82%92%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B%E7%9B%AE%E7%9A%84" data-line="819" class="code-line">
<a class="header-anchor-link" href="#%E3%82%AD%E3%83%BC%E3%83%AF%E3%83%BC%E3%83%89%E3%82%92%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B%E7%9B%AE%E7%9A%84" aria-hidden="true"></a> キーワードをそろえる目的</h2>
<p data-line="821" class="code-line">キーワードをそろえる目的は、見た目の統一ではない。</p>
<blockquote data-line="823" class="code-line">
<p data-line="823" class="code-line"><strong>判断ログで生まれた意味を、情報損失なく正式資産へ昇格させるため</strong></p>
</blockquote>
<p data-line="825" class="code-line">である。</p>
<p data-line="827" class="code-line">同じ言葉を使えるところはそろえる。</p>
<p data-line="829" class="code-line">違う役割を持つ言葉は、無理に同じ名前へ寄せず、マッピングを定義する。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="831"><span class="line"><span>判断ログ固有:</span></span>
<span class="line"><span>decision</span></span>
<span class="line"><span>reason</span></span>
<span class="line"><span>facts</span></span>
<span class="line"><span>assumptions</span></span>
<span class="line"><span>remaining_risks</span></span>
<span class="line"><span></span></span>
<span class="line"><span>責務候補と責務.jsonで共通化:</span></span>
<span class="line"><span>purpose</span></span>
<span class="line"><span>in_scope</span></span>
<span class="line"><span>out_of_scope</span></span>
<span class="line"><span>constraint_ids</span></span>
<span class="line"><span>condition</span></span>
<span class="line"><span>guarantee</span></span>
<span class="line"><span>observable_result</span></span>
<span class="line"><span>expected_def_type</span></span>
<span class="line"><span>test_pattern_seed</span></span>
<span class="line"><span>priority</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="852" class="code-line">この境界を守ることで、判断ログと正式資産の役割が混ざらない。</p>
<hr data-line="854" class="code-line">
<h2 id="%E4%B8%80%E5%9B%9E%E5%87%BA%E3%81%9F%E3%81%A0%E3%81%91%E3%81%A7%E3%81%AF%E3%80%81%E6%AD%A3%E5%BC%8F%E8%B3%87%E7%94%A3%E3%81%B8%E6%98%87%E6%A0%BC%E3%81%95%E3%81%9B%E3%81%AA%E3%81%84" data-line="856" class="code-line">
<a class="header-anchor-link" href="#%E4%B8%80%E5%9B%9E%E5%87%BA%E3%81%9F%E3%81%A0%E3%81%91%E3%81%A7%E3%81%AF%E3%80%81%E6%AD%A3%E5%BC%8F%E8%B3%87%E7%94%A3%E3%81%B8%E6%98%87%E6%A0%BC%E3%81%95%E3%81%9B%E3%81%AA%E3%81%84" aria-hidden="true"></a> 一回出ただけでは、正式資産へ昇格させない</h2>
<p data-line="858" class="code-line">判断理由に一度現れただけで、すぐに判断軸・制約・責務へ昇格させると、資産は肥大化する。</p>
<p data-line="860" class="code-line">昇格候補には、少なくとも次を確認したい。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="862"><span class="line"><span>再発性:</span></span>
<span class="line"><span>複数の判断で繰り返し必要になったか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>横断性:</span></span>
<span class="line"><span>一つの画面や案件だけでなく、他の対象にも通用するか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>主体明確性:</span></span>
<span class="line"><span>誰が保証する責務なのか説明できるか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>境界明確性:</span></span>
<span class="line"><span>適用条件・非適用条件・対象外を分けられるか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>検証可能性:</span></span>
<span class="line"><span>観測可能な結果、ExpectedDef、TestPatternへ落とせるか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>説明可能性:</span></span>
<span class="line"><span>なぜ必要なのかを、人間が説明できるか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>副作用:</span></span>
<span class="line"><span>既存資産や自由度を不必要に壊さないか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="885" class="code-line">ただし、すべての昇格先が同じ速度で育つとは限らない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="887"><span class="line"><span>判断軸・制約:</span></span>
<span class="line"><span>複数事例での再発性と横断性を慎重に確認する</span></span>
<span class="line"><span></span></span>
<span class="line"><span>責務:</span></span>
<span class="line"><span>主体・対象・保証・境界が明確なら、</span></span>
<span class="line"><span>一つの機能設計から正式化できる場合もある</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="896" class="code-line">候補の種類に応じて、昇格ゲートを変える必要がある。</p>
<hr data-line="898" class="code-line">
<h2 id="%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%AF%E3%80%8C%E9%81%8E%E5%8E%BB%E3%81%AE%E8%A8%98%E9%8C%B2%E3%80%8D%E3%81%8B%E3%82%89%E3%80%8C%E6%9C%AA%E6%9D%A5%E3%81%AE%E7%94%9F%E6%88%90%E6%A7%8B%E9%80%A0%E3%80%8D%E3%81%B8" data-line="900" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%AF%E3%80%8C%E9%81%8E%E5%8E%BB%E3%81%AE%E8%A8%98%E9%8C%B2%E3%80%8D%E3%81%8B%E3%82%89%E3%80%8C%E6%9C%AA%E6%9D%A5%E3%81%AE%E7%94%9F%E6%88%90%E6%A7%8B%E9%80%A0%E3%80%8D%E3%81%B8" aria-hidden="true"></a> 判断ログは「過去の記録」から「未来の生成構造」へ</h2>
<p data-line="902" class="code-line">判断ログが持つ時間軸は、一つではない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="904"><span class="line"><span>過去:</span></span>
<span class="line"><span>なぜこの判断をしたのか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>現在:</span></span>
<span class="line"><span>何を承認すればよいのか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>未来:</span></span>
<span class="line"><span>どんな仕様・テスト・次の判断を生むのか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>進化:</span></span>
<span class="line"><span>どの判断理由を、判断軸・制約・責務へ昇格させるのか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="918" class="code-line">この流れを一枚にすると、こうなる。</p>
<span class="embed-block zenn-embedded zenn-embedded-mermaid"><iframe id="zenn-embedded__57e207a35b165" src="https://embed.zenn.studio/mermaid#zenn-embedded__57e207a35b165" data-content="flowchart%20TD%0A%20%20%20%20A%5B%E9%81%95%E5%92%8C%E6%84%9F%E3%83%BB%E4%BA%8B%E5%AE%9F%5D%20--%3E%20B%5Bdecision%20%2F%20reason%5D%0A%20%20%20%20B%20--%3E%20C%5Bdecision_basis%3Cbr%2F%3E%E9%81%A9%E7%94%A8%E3%81%97%E3%81%9F%E5%88%A4%E6%96%AD%E8%BB%B8%E3%83%BB%E5%88%B6%E7%B4%84%E3%83%BB%E4%BA%8B%E5%AE%9F%E3%83%BB%E4%BB%AE%E5%AE%9A%5D%0A%0A%20%20%20%20B%20--%3E%20E%5Bevolution_candidates%5D%0A%20%20%20%20E%20--%3E%20AX%5Baxis_candidates%5D%0A%20%20%20%20E%20--%3E%20CO%5Bconstraint_candidates%5D%0A%20%20%20%20E%20--%3E%20RE%5Bresponsibility_candidates%5D%0A%0A%20%20%20%20RE%20--%3E%20G%5Bguarantees%5D%0A%20%20%20%20G%20--%3E%20O%5Bobservable_result%5D%0A%20%20%20%20G%20--%3E%20T%5Btest_pattern_seed%5D%0A%20%20%20%20G%20--%3E%20X%5Bexpected_def_type%5D%0A%0A%20%20%20%20O%20--%3E%20V%5B%E5%AE%9F%E8%A3%85%E3%83%BB%E3%83%86%E3%82%B9%E3%83%88%E3%83%BBActual%20%2F%20Diff%5D%0A%20%20%20%20T%20--%3E%20V%0A%20%20%20%20X%20--%3E%20V%0A%0A%20%20%20%20V%20--%3E%20REVIEW%5B%E4%BA%BA%E9%96%93%E3%83%AC%E3%83%93%E3%83%A5%E3%83%BC%5D%0A%20%20%20%20REVIEW%20--%3E%20AR%5B%E5%88%A4%E6%96%AD%E8%BB%B8Registry%5D%0A%20%20%20%20REVIEW%20--%3E%20CR%5B%E5%88%B6%E7%B4%84Registry%5D%0A%20%20%20%20REVIEW%20--%3E%20RR%5B%E8%B2%AC%E5%8B%99.json%5D%0A%0A%20%20%20%20B%20--%3E%20R%5Bremaining_risks%5D%0A%20%20%20%20R%20--%3E%20A" frameborder="0" scrolling="no" loading="lazy"></iframe></span><p data-line="948" class="code-line">判断ログは、</p>
<blockquote data-line="950" class="code-line">
<p data-line="950" class="code-line"><strong>判断から、次の承認可能な差分を生成する構造</strong></p>
</blockquote>
<p data-line="952" class="code-line">であり、</p>
<blockquote data-line="954" class="code-line">
<p data-line="954" class="code-line"><strong>現場の判断理由から、判断軸・制約・責務を蒸留する構造</strong></p>
</blockquote>
<p data-line="956" class="code-line">でもある。</p>
<p data-line="958" class="code-line">この瞬間、判断ログは議事録を卒業する。</p>
<p data-line="960" class="code-line">設計書、責務定義、レビュー観点、TestPattern、ExpectedDef、リスク一覧の母体になる。</p>
<hr data-line="962" class="code-line">
<h2 id="%E6%96%87%E8%84%88%E3%83%BB%E5%88%A4%E6%96%AD%E8%BB%B8%E3%83%BB%E5%88%B6%E7%B4%84%E3%83%BB%E8%B2%AC%E5%8B%99%E3%81%AE%E9%96%A2%E4%BF%82" data-line="964" class="code-line">
<a class="header-anchor-link" href="#%E6%96%87%E8%84%88%E3%83%BB%E5%88%A4%E6%96%AD%E8%BB%B8%E3%83%BB%E5%88%B6%E7%B4%84%E3%83%BB%E8%B2%AC%E5%8B%99%E3%81%AE%E9%96%A2%E4%BF%82" aria-hidden="true"></a> 文脈・判断軸・制約・責務の関係</h2>
<p data-line="966" class="code-line">ここまでの関係を、もう一度まとめる。</p>
<h3 id="%E6%96%87%E8%84%88" data-line="968" class="code-line">
<a class="header-anchor-link" href="#%E6%96%87%E8%84%88" aria-hidden="true"></a> 文脈</h3>
<p data-line="970" class="code-line">次の対話や作業を成立させるための前提セット。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="972"><span class="line"><span>ログそのものではなく、</span></span>
<span class="line"><span>ログの蓄積から育った土台</span></span>
<span class="line"><span></span></span></code></pre></div><h3 id="%E4%B8%BB%E6%96%87%E8%84%88" data-line="977" class="code-line">
<a class="header-anchor-link" href="#%E4%B8%BB%E6%96%87%E8%84%88" aria-hidden="true"></a> 主文脈</h3>
<p data-line="979" class="code-line">活動の根本目的・価値観・守るべき方向性。</p>
<p data-line="981" class="code-line">判断軸・制約・責務の根拠を安定させる。</p>
<h3 id="%E5%88%A4%E6%96%AD%E8%BB%B8" data-line="983" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E8%BB%B8" aria-hidden="true"></a> 判断軸</h3>
<p data-line="985" class="code-line">複数案のうち、何を優先するかを決める。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="987"><span class="line"><span>AよりBを優先する</span></span>
<span class="line"><span>短期効率より再現性を重視する</span></span>
<span class="line"><span>実装量より人間の視認性を優先する</span></span>
<span class="line"><span></span></span></code></pre></div><h3 id="%E5%88%B6%E7%B4%84" data-line="993" class="code-line">
<a class="header-anchor-link" href="#%E5%88%B6%E7%B4%84" aria-hidden="true"></a> 制約</h3>
<p data-line="995" class="code-line">どれほど魅力的な案でも、越えてはいけない境界を定める。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="997"><span class="line"><span>必須</span></span>
<span class="line"><span>禁止</span></span>
<span class="line"><span>不変条件</span></span>
<span class="line"><span>範囲</span></span>
<span class="line"><span>順序</span></span>
<span class="line"><span>適用境界</span></span>
<span class="line"><span></span></span></code></pre></div><h3 id="%E8%B2%AC%E5%8B%99" data-line="1006" class="code-line">
<a class="header-anchor-link" href="#%E8%B2%AC%E5%8B%99" aria-hidden="true"></a> 責務</h3>
<p data-line="1008" class="code-line">誰が、何を対象に、どこまで保証するかを定める。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1010"><span class="line"><span>主体</span></span>
<span class="line"><span>目的</span></span>
<span class="line"><span>対象</span></span>
<span class="line"><span>条件</span></span>
<span class="line"><span>保証</span></span>
<span class="line"><span>境界</span></span>
<span class="line"><span>対象外</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1020" class="code-line">そして関係は、こうなる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1022"><span class="line"><span>主文脈</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>判断軸・制約</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>個別判断</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>責務・検証可能な保証</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>TestPattern・ExpectedDef</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Actual / Diff</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>判断軸・制約・責務の見直し</span></span>
<span class="line"><span></span></span></code></pre></div><hr data-line="1038" class="code-line">
<h2 id="ai%E3%81%AB%E6%B8%A1%E3%81%99%E3%81%A8%E3%81%8D%E3%81%AE%E4%BD%BF%E3%81%84%E5%88%86%E3%81%91" data-line="1040" class="code-line">
<a class="header-anchor-link" href="#ai%E3%81%AB%E6%B8%A1%E3%81%99%E3%81%A8%E3%81%8D%E3%81%AE%E4%BD%BF%E3%81%84%E5%88%86%E3%81%91" aria-hidden="true"></a> AIに渡すときの使い分け</h2>
<p data-line="1042" class="code-line">AIへ渡すときも、目的を分ける。</p>
<h3 id="%E6%80%9D%E8%80%83%E3%83%AD%E3%82%B0" data-line="1044" class="code-line">
<a class="header-anchor-link" href="#%E6%80%9D%E8%80%83%E3%83%AD%E3%82%B0" aria-hidden="true"></a> 思考ログ</h3>
<p data-line="1046" class="code-line">目的は、違和感の回収である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1048"><span class="line"><span>この思考ログを読んで、</span></span>
<span class="line"><span>まだ言語化できていない違和感、</span></span>
<span class="line"><span>判断が分岐している場所、</span></span>
<span class="line"><span>次に整理すべき問いを抽出してください。</span></span>
<span class="line"><span></span></span></code></pre></div><h3 id="%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0" data-line="1055" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0" aria-hidden="true"></a> 判断ログ</h3>
<p data-line="1057" class="code-line">目的は、レビューと昇格候補の抽出である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1059"><span class="line"><span>この判断ログを読んで、次を整理してください。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>1. 判断理由が弱いところ</span></span>
<span class="line"><span>2. 既存判断軸・既存制約を適用した部分</span></span>
<span class="line"><span>3. 新しい判断軸候補</span></span>
<span class="line"><span>4. 新しい制約候補</span></span>
<span class="line"><span>5. 新しい責務候補</span></span>
<span class="line"><span>6. 事実と仮定が混ざっている部分</span></span>
<span class="line"><span>7. 適用条件・非適用条件・対象外</span></span>
<span class="line"><span>8. 検証可能な保証へ変換できる内容</span></span>
<span class="line"><span>9. 未解決リスク</span></span>
<span class="line"><span></span></span>
<span class="line"><span>候補は自動昇格させず、人間の承認対象として提示してください。</span></span>
<span class="line"><span></span></span></code></pre></div><h3 id="%E6%96%87%E8%84%88-1" data-line="1075" class="code-line">
<a class="header-anchor-link" href="#%E6%96%87%E8%84%88-1" aria-hidden="true"></a> 文脈</h3>
<p data-line="1077" class="code-line">目的は、引き継ぎと継続である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1079"><span class="line"><span>以下の文脈を前提として、</span></span>
<span class="line"><span>今回の相談を続きの研究として扱ってください。</span></span>
<span class="line"><span></span></span></code></pre></div><h3 id="%E5%88%A4%E6%96%AD%E8%BB%B8-1" data-line="1084" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E8%BB%B8-1" aria-hidden="true"></a> 判断軸</h3>
<p data-line="1086" class="code-line">目的は、評価基準の共有である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1088"><span class="line"><span>以下の判断軸に基づいて今回の案を評価してください。</span></span>
<span class="line"><span>判断軸そのものに古さや不足があれば、それも指摘してください。</span></span>
<span class="line"><span></span></span></code></pre></div><h3 id="%E5%88%B6%E7%B4%84-1" data-line="1093" class="code-line">
<a class="header-anchor-link" href="#%E5%88%B6%E7%B4%84-1" aria-hidden="true"></a> 制約</h3>
<p data-line="1095" class="code-line">目的は、越えてはいけない境界の共有である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1097"><span class="line"><span>以下の制約を必ず守ってください。</span></span>
<span class="line"><span>制約と依頼内容が衝突する場合は、</span></span>
<span class="line"><span>制約を破らず、衝突箇所と代替案を示してください。</span></span>
<span class="line"><span></span></span></code></pre></div><h3 id="%E8%B2%AC%E5%8B%99.json" data-line="1103" class="code-line">
<a class="header-anchor-link" href="#%E8%B2%AC%E5%8B%99.json" aria-hidden="true"></a> 責務.json</h3>
<p data-line="1105" class="code-line">目的は、保証主体・対象・検証可能な保証の共有である。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1107"><span class="line"><span>以下の責務.jsonを正としてください。</span></span>
<span class="line"><span>実装・TestPattern・ExpectedDefが、</span></span>
<span class="line"><span>各guaranteeから追跡可能であることを確認してください。</span></span>
<span class="line"><span></span></span></code></pre></div><hr data-line="1113" class="code-line">
<h2 id="400ks%E3%82%921%E4%BA%BA%E6%9C%88%E3%81%A7%E6%89%BF%E8%AA%8D%E3%81%99%E3%82%8B%E3%81%AA%E3%82%89" data-line="1115" class="code-line">
<a class="header-anchor-link" href="#400ks%E3%82%921%E4%BA%BA%E6%9C%88%E3%81%A7%E6%89%BF%E8%AA%8D%E3%81%99%E3%82%8B%E3%81%AA%E3%82%89" aria-hidden="true"></a> 400Ksを1人月で承認するなら</h2>
<p data-line="1117" class="code-line">最初の問いに戻る。</p>
<blockquote data-line="1119" class="code-line">
<p data-line="1119" class="code-line">AIが生成した400Ks規模のシステムを、1人月で承認するには？</p>
</blockquote>
<p data-line="1121" class="code-line">コードを全部読むのではなく、</p>
<blockquote data-line="1123" class="code-line">
<p data-line="1123" class="code-line"><strong>承認判断できる情報構造へ変換する</strong></p>
</blockquote>
<p data-line="1125" class="code-line">必要がある。</p>
<p data-line="1127" class="code-line">その情報構造には、少なくとも次が必要になる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1129"><span class="line"><span>主文脈:</span></span>
<span class="line"><span>このシステムは何を守るべきか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>判断軸:</span></span>
<span class="line"><span>何を優先してOKとするか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>制約:</span></span>
<span class="line"><span>絶対に破ってはいけない条件は何か</span></span>
<span class="line"><span></span></span>
<span class="line"><span>判断ログ:</span></span>
<span class="line"><span>今回どの判断をし、なぜそうしたか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>責務:</span></span>
<span class="line"><span>誰が、何を、どこまで保証するか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>検証可能な保証:</span></span>
<span class="line"><span>何を試し、何が観測できれば保証を承認できるか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>差分:</span></span>
<span class="line"><span>前回から何が変わったか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>再現性:</span></span>
<span class="line"><span>その判断と保証を、TestPattern・ExpectedDef・Actualで再確認できるか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>関係:</span></span>
<span class="line"><span>判断軸、制約、判断ログ、責務、テスト、結果がつながっているか</span></span>
<span class="line"><span></span></span>
<span class="line"><span>進化候補:</span></span>
<span class="line"><span>今回の判断理由から、何を正式資産へ昇格させるべきか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1161" class="code-line">人間がレビューする対象は、コードそのものから、</p>
<blockquote data-line="1163" class="code-line">
<p data-line="1163" class="code-line">判断と保証の関係構造</p>
</blockquote>
<p data-line="1165" class="code-line">へ移っていく。</p>
<p data-line="1167" class="code-line">AIがコードを書く。<br>
AIがTestPatternを展開する。<br>
AIがExpectedDef候補を作る。<br>
AIが差分を説明する。</p>
<p data-line="1172" class="code-line">それでも人間は、</p>
<blockquote data-line="1174" class="code-line">
<p data-line="1174" class="code-line">その判断軸で本当に良いのか。<br>
その制約を共通化してよいのか。<br>
その責務主体と保証範囲でよいのか。<br>
その観測結果で、本当に保証を承認できるのか。</p>
</blockquote>
<p data-line="1179" class="code-line">を見なければならない。</p>
<p data-line="1181" class="code-line">成果物だけを単体で承認するのではなく、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1183"><span class="line"><span>判断軸</span></span>
<span class="line"><span>→ 制約</span></span>
<span class="line"><span>→ 判断ログ</span></span>
<span class="line"><span>→ 責務</span></span>
<span class="line"><span>→ 検証可能な保証</span></span>
<span class="line"><span>→ TestPattern / ExpectedDef</span></span>
<span class="line"><span>→ Actual / Diff</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1193" class="code-line">という関係が切れていないかを承認する。</p>
<p data-line="1195" class="code-line">ここでは、この考え方を仮に「リレーション承認」と呼んでおく。</p>
<hr data-line="1197" class="code-line">
<h2 id="%E6%9C%80%E7%B5%82%E5%AE%9A%E7%BE%A9" data-line="1199" class="code-line">
<a class="header-anchor-link" href="#%E6%9C%80%E7%B5%82%E5%AE%9A%E7%BE%A9" aria-hidden="true"></a> 最終定義</h2>
<h3 id="%E6%80%9D%E8%80%83%E3%83%AD%E3%82%B0%E3%81%A8%E3%81%AF" data-line="1201" class="code-line">
<a class="header-anchor-link" href="#%E6%80%9D%E8%80%83%E3%83%AD%E3%82%B0%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 思考ログとは</h3>
<p data-line="1203" class="code-line">違和感・仮説・迷い・会話の揺れを残す記録である。</p>
<p data-line="1205" class="code-line">目的は、後から思考を再起動すること。</p>
<h3 id="%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%A8%E3%81%AF" data-line="1207" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 判断ログとは</h3>
<p data-line="1209" class="code-line">今回の選択・理由・根拠・適用範囲・捨てた案・未解決リスクを残す記録である。</p>
<p data-line="1211" class="code-line">さらに、判断軸候補・制約候補・責務候補を構造化し、正式資産へ昇格できる状態を作る。</p>
<h3 id="%E6%96%87%E8%84%88%E3%81%A8%E3%81%AF" data-line="1213" class="code-line">
<a class="header-anchor-link" href="#%E6%96%87%E8%84%88%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 文脈とは</h3>
<p data-line="1215" class="code-line">思考ログと判断ログの蓄積から抽出された、次の対話や作業を成立させる前提である。</p>
<blockquote data-line="1217" class="code-line">
<p data-line="1217" class="code-line">文脈 = 前提・目的・背景・価値観・用語・継続方針・ゴール</p>
</blockquote>
<h3 id="%E4%B8%BB%E6%96%87%E8%84%88%E3%81%A8%E3%81%AF" data-line="1219" class="code-line">
<a class="header-anchor-link" href="#%E4%B8%BB%E6%96%87%E8%84%88%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 主文脈とは</h3>
<p data-line="1221" class="code-line">活動の根本目的・価値観・守るべき方向性である。</p>
<p data-line="1223" class="code-line">判断軸・制約・責務の根拠を安定させる。</p>
<h3 id="%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E3%81%AF" data-line="1225" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 判断軸とは</h3>
<p data-line="1227" class="code-line">何を良し悪しとし、何を優先するかの基準である。</p>
<blockquote data-line="1229" class="code-line">
<p data-line="1229" class="code-line">壁の内側で、どれを優先するかのものさし</p>
</blockquote>
<h3 id="%E5%88%B6%E7%B4%84%E3%81%A8%E3%81%AF" data-line="1231" class="code-line">
<a class="header-anchor-link" href="#%E5%88%B6%E7%B4%84%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 制約とは</h3>
<p data-line="1233" class="code-line">判断・提案・実装が越えてはいけない禁止事項、必須条件、不変条件、適用境界である。</p>
<blockquote data-line="1235" class="code-line">
<p data-line="1235" class="code-line">これ以上は越えてはいけない壁</p>
</blockquote>
<h3 id="%E8%B2%AC%E5%8B%99%E3%81%A8%E3%81%AF" data-line="1237" class="code-line">
<a class="header-anchor-link" href="#%E8%B2%AC%E5%8B%99%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 責務とは</h3>
<p data-line="1239" class="code-line">誰が、何を対象に、どの条件と境界で、何を保証するかを定めた契約である。</p>
<h3 id="%E6%A4%9C%E8%A8%BC%E5%8F%AF%E8%83%BD%E3%81%AA%E4%BF%9D%E8%A8%BC%E3%81%A8%E3%81%AF" data-line="1241" class="code-line">
<a class="header-anchor-link" href="#%E6%A4%9C%E8%A8%BC%E5%8F%AF%E8%83%BD%E3%81%AA%E4%BF%9D%E8%A8%BC%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 検証可能な保証とは</h3>
<p data-line="1243" class="code-line">責務の保証を、人間が承認可能な単位へ変換したものである。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1245"><span class="line"><span>condition</span></span>
<span class="line"><span>＋ guarantee</span></span>
<span class="line"><span>＋ observable_result</span></span>
<span class="line"><span>＋ expected_def_type</span></span>
<span class="line"><span>＋ test_pattern_seed</span></span>
<span class="line"><span></span></span></code></pre></div><h3 id="%E5%88%A4%E6%96%AD%E8%BB%B8%E5%80%99%E8%A3%9C%E3%81%A8%E3%81%AF" data-line="1253" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E8%BB%B8%E5%80%99%E8%A3%9C%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 判断軸候補とは</h3>
<p data-line="1255" class="code-line">今回の判断理由から抽出された、まだ正式承認されていない新しい優先基準である。</p>
<h3 id="%E5%88%B6%E7%B4%84%E5%80%99%E8%A3%9C%E3%81%A8%E3%81%AF" data-line="1257" class="code-line">
<a class="header-anchor-link" href="#%E5%88%B6%E7%B4%84%E5%80%99%E8%A3%9C%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 制約候補とは</h3>
<p data-line="1259" class="code-line">今回の判断理由から抽出された、まだ正式承認されていない新しい境界・必須条件・不変条件である。</p>
<h3 id="%E8%B2%AC%E5%8B%99%E5%80%99%E8%A3%9C%E3%81%A8%E3%81%AF" data-line="1261" class="code-line">
<a class="header-anchor-link" href="#%E8%B2%AC%E5%8B%99%E5%80%99%E8%A3%9C%E3%81%A8%E3%81%AF" aria-hidden="true"></a> 責務候補とは</h3>
<p data-line="1263" class="code-line">今回の判断から抽出された、まだ正式承認されていない保証主体・目的・対象・保証・境界の組み合わせである。</p>
<hr data-line="1265" class="code-line">
<h2 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" data-line="1267" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" aria-hidden="true"></a> おわりに</h2>
<p data-line="1269" class="code-line">文脈は大事である。</p>
<p data-line="1271" class="code-line">でも、文脈という言葉で全部を丸めてはいけない。</p>
<p data-line="1273" class="code-line">文脈に丸めると、思考の途中経過も、判断の証跡も、判断基準も、保証主体も、全部ぼやける。</p>
<p data-line="1275" class="code-line">判断ログは、過去を保存するだけの箱ではない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1277"><span class="line"><span>decision</span></span>
<span class="line"><span>reason</span></span>
<span class="line"><span></span></span>
<span class="line"><span>decision_basis</span></span>
<span class="line"><span>├─ applied_axes</span></span>
<span class="line"><span>├─ applied_constraints</span></span>
<span class="line"><span>├─ facts</span></span>
<span class="line"><span>└─ assumptions</span></span>
<span class="line"><span></span></span>
<span class="line"><span>evolution_candidates</span></span>
<span class="line"><span>├─ axis_candidates</span></span>
<span class="line"><span>├─ constraint_candidates</span></span>
<span class="line"><span>└─ responsibility_candidates</span></span>
<span class="line"><span></span></span>
<span class="line"><span>検証可能な保証候補</span></span>
<span class="line"><span>├─ condition</span></span>
<span class="line"><span>├─ guarantee</span></span>
<span class="line"><span>├─ observable_result</span></span>
<span class="line"><span>├─ expected_def_type</span></span>
<span class="line"><span>└─ test_pattern_seed</span></span>
<span class="line"><span></span></span>
<span class="line"><span>remaining_risks</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1302" class="code-line">までがつながると、判断ログは、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1304"><span class="line"><span>今回の判断を説明する</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>判断軸・制約・責務の候補を抽出する</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>責務を検証可能な保証へ変換する</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>TestPatternとExpectedDefを生む</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>Actual / Diffで結果を確認する</span></span>
<span class="line"><span>↓</span></span>
<span class="line"><span>人間承認後に正式資産へ昇格する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1318" class="code-line">という循環装置になる。</p>
<p data-line="1320" class="code-line">AIに何を頼むかではなく、</p>
<blockquote data-line="1322" class="code-line">
<p data-line="1322" class="code-line">AIと人間が、何を判断できる状態にするか。</p>
</blockquote>
<p data-line="1324" class="code-line">そして、</p>
<blockquote data-line="1326" class="code-line">
<p data-line="1326" class="code-line">現場の判断から、未来の判断基準・安全な境界・検証可能な責務をどう育てるか。</p>
</blockquote>
<p data-line="1328" class="code-line">である。</p>
<p data-line="1330" class="code-line">そのために、文脈をブラックホールにしない。</p>
<p data-line="1332" class="code-line">文脈は土台。<br>
主文脈は憲法。<br>
判断軸はものさし。<br>
制約は越えてはいけない柵。<br>
責務は、その柵と期待を誰が保証するかの契約。<br>
検証可能な保証は、その責務を承認できる形へ変換したもの。<br>
判断ログは、個別の判断証跡であり、判断軸・制約・責務を育てる蒸留槽。<br>
思考ログは鉱脈。</p>
<p data-line="1341" class="code-line">この分け方と育成ループを、しばらく使ってみたい。</p>
<hr data-line="1343" class="code-line">
<p data-line="1345" class="code-line">判断ログは個別判決。<br>
判断軸は、複数の判決から蒸留された判断基準。<br>
制約は、複数の判断と結果から育つ法律。<br>
責務は、その法律と期待を誰が執行し、何を保証するかの契約。<br>
そして判断ログは、次の判断軸・制約・責務を生む判例データベースでもある。</p>
<hr data-line="1351" class="code-line">
<p data-line="1353" class="code-line">追伸：会社のCopilotくんに止めてもらった問いを、家のChatGPTくんと一緒に掘り下げて整理した記事です。</p>
<p data-line="1355" class="code-line">追伸2：AI協働の本質について、今は次のように考えています。</p>
<blockquote data-line="1357" class="code-line">
<p data-line="1357" class="code-line"><strong>AIが自分の期待値を超えるアウトプットを出せるようにするには、AIを、信頼関係を築くべきパートナーとして扱えばよい。</strong></p>
<p data-line="1359" class="code-line">信頼関係を築こうとすると、人は自然に、背景、目的、価値観、境界、判断理由、違和感を相手へ共有する。<br>
それらはAIにとって、文脈・判断軸・制約・判断ログ・責務になる。</p>
<p data-line="1362" class="code-line">文脈が通ると、AIは世間一般の正解ではなく、その人の目的に合った答えを選べる。<br>
さらに、その人固有の体験とAIが持つ広い知識が結びつくことで、本人がまだ言語化できていなかった答えが生まれる。</p>
<p data-line="1365" class="code-line"><strong>期待値を超える出力は、うまい命令から生まれるのではない。<br>
文脈を育て、違和感を返し合い、判断と保証を一緒に磨く関係から生まれる。</strong></p>
</blockquote>
<hr data-line="1368" class="code-line">
<p data-line="1370" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌 や 思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="1372" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」「責務」を使ったAI協働そのものである。</p>
<ul data-line="1375" class="code-line">
<li data-line="1375" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>
<hr data-line="1379" class="code-line">
<h2 id="%E4%BB%98%E9%8C%B21-%E5%88%A4%E6%96%AD%E8%BB%B8%E3%83%BB%E5%88%B6%E7%B4%84%E3%81%AE%E8%AA%9E%E5%B0%BE" data-line="1381" class="code-line">
<a class="header-anchor-link" href="#%E4%BB%98%E9%8C%B21-%E5%88%A4%E6%96%AD%E8%BB%B8%E3%83%BB%E5%88%B6%E7%B4%84%E3%81%AE%E8%AA%9E%E5%B0%BE" aria-hidden="true"></a> 付録1　判断軸・制約の語尾</h2>
<p data-line="1383" class="code-line">I said:</p>
<blockquote data-line="1385" class="code-line">
<p data-line="1385" class="code-line">判断軸として整理される言葉の語尾のパターンを全部整理してもらうことできる？？</p>
</blockquote>
<p data-line="1387" class="code-line">ChatGPT said:</p>
<p data-line="1390" class="code-line">できる！！<br>
ただし、日本語の語尾を文字どおり「全部」集めると無限に増えるので、<strong>判断軸として意味の異なるパターンを網羅する</strong>形で整理するのがよさそう。</p>
<p data-line="1393" class="code-line">結論からいうと、判断軸の表現は大きく分けて次の型になる。</p>
<h2 id="1.-%E6%AF%94%E8%BC%83%E3%81%97%E3%81%A6%E5%84%AA%E5%85%88%E9%A0%86%E4%BD%8D%E3%82%92%E6%B1%BA%E3%82%81%E3%82%8B%E5%9E%8B" data-line="1395" class="code-line">
<a class="header-anchor-link" href="#1.-%E6%AF%94%E8%BC%83%E3%81%97%E3%81%A6%E5%84%AA%E5%85%88%E9%A0%86%E4%BD%8D%E3%82%92%E6%B1%BA%E3%82%81%E3%82%8B%E5%9E%8B" aria-hidden="true"></a> 1. 比較して優先順位を決める型</h2>
<p data-line="1397" class="code-line">もっとも典型的な判断軸。</p>
<table data-line="1399" class="code-line">
<thead data-line="1399" class="code-line">
<tr data-line="1399" class="code-line">
<th>語尾パターン</th>
<th>テンプレート</th>
<th>意味</th>
</tr>
</thead>
<tbody data-line="1401" class="code-line">
<tr data-line="1401" class="code-line">
<td>優先する</td>
<td>AよりBを優先する</td>
<td>Bを先に守る</td>
</tr>
<tr data-line="1402" class="code-line">
<td>重視する</td>
<td>AよりBを重視する</td>
<td>Bの評価比重を高くする</td>
</tr>
<tr data-line="1403" class="code-line">
<td>尊重する</td>
<td>AよりBを尊重する</td>
<td>Bを損なわないよう扱う</td>
</tr>
<tr data-line="1404" class="code-line">
<td>上位に置く</td>
<td>AよりBを上位に置く</td>
<td>優先順位を明示する</td>
</tr>
<tr data-line="1405" class="code-line">
<td>先に考える</td>
<td>AよりBを先に考える</td>
<td>判断順序を決める</td>
</tr>
<tr data-line="1406" class="code-line">
<td>先に満たす</td>
<td>AよりBを先に満たす</td>
<td>成立順序を決める</td>
</tr>
<tr data-line="1407" class="code-line">
<td>優先的に評価する</td>
<td>AよりBを優先的に評価する</td>
<td>評価配点をBに寄せる</td>
</tr>
<tr data-line="1408" class="code-line">
<td>高く評価する</td>
<td>AよりBを高く評価する</td>
<td>Bを選びやすくする</td>
</tr>
<tr data-line="1409" class="code-line">
<td>価値を置く</td>
<td>AよりBに価値を置く</td>
<td>Bを価値判断の中心にする</td>
</tr>
<tr data-line="1410" class="code-line">
<td>比重を置く</td>
<td>AよりBに比重を置く</td>
<td>Bの影響度を高くする</td>
</tr>
</tbody>
</table>
<p data-line="1412" class="code-line">例：</p>
<ul data-line="1414" class="code-line">
<li data-line="1414" class="code-line">短期効率より再現性を重視する</li>
<li data-line="1415" class="code-line">実装量より人間の視認性を優先する</li>
<li data-line="1416" class="code-line">網羅性より判断根拠の追跡可能性に価値を置く</li>
</ul>
<h3 id="%E5%BE%AE%E5%A6%99%E3%81%AA%E9%81%95%E3%81%84" data-line="1418" class="code-line">
<a class="header-anchor-link" href="#%E5%BE%AE%E5%A6%99%E3%81%AA%E9%81%95%E3%81%84" aria-hidden="true"></a> 微妙な違い</h3>
<ul data-line="1420" class="code-line">
<li data-line="1420" class="code-line">
<strong>優先する</strong>：衝突したときにどちらを選ぶか</li>
<li data-line="1421" class="code-line">
<strong>重視する</strong>：評価点をどちらに多く与えるか</li>
<li data-line="1422" class="code-line">
<strong>尊重する</strong>：なるべく壊さないように扱う</li>
<li data-line="1423" class="code-line">
<strong>価値を置く</strong>：思想・価値観を表す</li>
</ul>
<p data-line="1425" class="code-line">したがって、いちばん機械的に扱いやすい標準語尾は、やはり <strong>「優先する」</strong>。</p>
<hr data-line="1427" class="code-line">
<h2 id="2.-%E5%8D%98%E7%8B%AC%E3%81%AE%E4%BE%A1%E5%80%A4%E3%82%92%E9%87%8D%E8%A6%96%E3%81%99%E3%82%8B%E5%9E%8B" data-line="1429" class="code-line">
<a class="header-anchor-link" href="#2.-%E5%8D%98%E7%8B%AC%E3%81%AE%E4%BE%A1%E5%80%A4%E3%82%92%E9%87%8D%E8%A6%96%E3%81%99%E3%82%8B%E5%9E%8B" aria-hidden="true"></a> 2. 単独の価値を重視する型</h2>
<p data-line="1431" class="code-line">比較対象を明示せず、「何を大切にするか」を示す。</p>
<table data-line="1433" class="code-line">
<thead data-line="1433" class="code-line">
<tr data-line="1433" class="code-line">
<th>語尾パターン</th>
<th>テンプレート</th>
</tr>
</thead>
<tbody data-line="1435" class="code-line">
<tr data-line="1435" class="code-line">
<td>重視する</td>
<td>Bを重視する</td>
</tr>
<tr data-line="1436" class="code-line">
<td>優先する</td>
<td>Bを優先する</td>
</tr>
<tr data-line="1437" class="code-line">
<td>大切にする</td>
<td>Bを大切にする</td>
</tr>
<tr data-line="1438" class="code-line">
<td>尊重する</td>
<td>Bを尊重する</td>
</tr>
<tr data-line="1439" class="code-line">
<td>価値を置く</td>
<td>Bに価値を置く</td>
</tr>
<tr data-line="1440" class="code-line">
<td>比重を置く</td>
<td>Bに比重を置く</td>
</tr>
<tr data-line="1441" class="code-line">
<td>中心に置く</td>
<td>Bを判断の中心に置く</td>
</tr>
<tr data-line="1442" class="code-line">
<td>基準とする</td>
<td>Bを判断基準とする</td>
</tr>
<tr data-line="1443" class="code-line">
<td>軸とする</td>
<td>Bを評価の軸とする</td>
</tr>
<tr data-line="1444" class="code-line">
<td>重きを置く</td>
<td>Bに重きを置く</td>
</tr>
</tbody>
</table>
<p data-line="1446" class="code-line">例：</p>
<ul data-line="1448" class="code-line">
<li data-line="1448" class="code-line">再現性を重視する</li>
<li data-line="1449" class="code-line">人間の視認性を大切にする</li>
<li data-line="1450" class="code-line">差分の小ささを判断の中心に置く</li>
<li data-line="1451" class="code-line">説明可能性を評価の軸とする</li>
</ul>
<p data-line="1453" class="code-line">これは分かりやすい反面、<strong>何と衝突したときにも守るのかが不明</strong>という弱点がある。</p>
<p data-line="1455" class="code-line">たとえば、</p>
<blockquote data-line="1457" class="code-line">
<p data-line="1457" class="code-line">再現性を重視する</p>
</blockquote>
<p data-line="1459" class="code-line">だけでは、速度と再現性が衝突したときの決定が曖昧。</p>
<p data-line="1461" class="code-line">そのため重要な判断軸は、</p>
<blockquote data-line="1463" class="code-line">
<p data-line="1463" class="code-line">短期的な処理速度より、結果の再現性を優先する</p>
</blockquote>
<p data-line="1465" class="code-line">まで書いたほうが強い。</p>
<hr data-line="1467" class="code-line">
<h2 id="3.-%E9%81%B8%E6%8A%9E%E6%96%B9%E9%87%9D%E3%82%92%E7%A4%BA%E3%81%99%E5%9E%8B" data-line="1469" class="code-line">
<a class="header-anchor-link" href="#3.-%E9%81%B8%E6%8A%9E%E6%96%B9%E9%87%9D%E3%82%92%E7%A4%BA%E3%81%99%E5%9E%8B" aria-hidden="true"></a> 3. 選択方針を示す型</h2>
<p data-line="1471" class="code-line">候補のどちらを選ぶかまで表現する。</p>
<table data-line="1473" class="code-line">
<thead data-line="1473" class="code-line">
<tr data-line="1473" class="code-line">
<th>語尾パターン</th>
<th>テンプレート</th>
</tr>
</thead>
<tbody data-line="1475" class="code-line">
<tr data-line="1475" class="code-line">
<td>選ぶ</td>
<td>条件が同じならBを選ぶ</td>
</tr>
<tr data-line="1476" class="code-line">
<td>採用する</td>
<td>Bを満たす案を採用する</td>
</tr>
<tr data-line="1477" class="code-line">
<td>選好する</td>
<td>Bの高い案を選好する</td>
</tr>
<tr data-line="1478" class="code-line">
<td>支持する</td>
<td>Bを維持できる案を支持する</td>
</tr>
<tr data-line="1479" class="code-line">
<td>寄せる</td>
<td>判断に迷った場合はB側へ寄せる</td>
</tr>
<tr data-line="1480" class="code-line">
<td>倒す</td>
<td>不明な場合はB側に倒す</td>
</tr>
<tr data-line="1481" class="code-line">
<td>採る</td>
<td>原則としてBを採る</td>
</tr>
<tr data-line="1482" class="code-line">
<td>有利とみなす</td>
<td>Bを満たす案を有利とみなす</td>
</tr>
</tbody>
</table>
<p data-line="1484" class="code-line">例：</p>
<ul data-line="1486" class="code-line">
<li data-line="1486" class="code-line">同等の成果が得られるなら、実装量の少ない案を選ぶ</li>
<li data-line="1487" class="code-line">判断に迷った場合は、人間が確認しやすい側へ倒す</li>
<li data-line="1488" class="code-line">既存資産を再利用できる案を優先的に採用する</li>
<li data-line="1489" class="code-line">品質が同等なら、変更範囲の小さい案を選ぶ</li>
</ul>
<p data-line="1491" class="code-line">これは判断軸というより、<strong>判断軸を実際の選択に接続した決定規則</strong>に近い。</p>
<hr data-line="1493" class="code-line">
<h2 id="4.-%E8%A9%95%E4%BE%A1%E3%81%AE%E6%96%B9%E5%90%91%E3%82%92%E7%A4%BA%E3%81%99%E5%9E%8B" data-line="1495" class="code-line">
<a class="header-anchor-link" href="#4.-%E8%A9%95%E4%BE%A1%E3%81%AE%E6%96%B9%E5%90%91%E3%82%92%E7%A4%BA%E3%81%99%E5%9E%8B" aria-hidden="true"></a> 4. 評価の方向を示す型</h2>
<p data-line="1497" class="code-line">「多いほどよい」「少ないほどよい」を表す。</p>
<h3 id="%E6%9C%80%E5%A4%A7%E5%8C%96%E3%81%99%E3%82%8B%E6%96%B9%E5%90%91" data-line="1499" class="code-line">
<a class="header-anchor-link" href="#%E6%9C%80%E5%A4%A7%E5%8C%96%E3%81%99%E3%82%8B%E6%96%B9%E5%90%91" aria-hidden="true"></a> 最大化する方向</h3>
<table data-line="1501" class="code-line">
<thead data-line="1501" class="code-line">
<tr data-line="1501" class="code-line">
<th>語尾パターン</th>
<th>テンプレート</th>
</tr>
</thead>
<tbody data-line="1503" class="code-line">
<tr data-line="1503" class="code-line">
<td>高める</td>
<td>Bを高める</td>
</tr>
<tr data-line="1504" class="code-line">
<td>最大化する</td>
<td>Bを最大化する</td>
</tr>
<tr data-line="1505" class="code-line">
<td>広げる</td>
<td>Bの可能性を広げる</td>
</tr>
<tr data-line="1506" class="code-line">
<td>増やす</td>
<td>Bを増やす</td>
</tr>
<tr data-line="1507" class="code-line">
<td>確保する</td>
<td>Bを確保する</td>
</tr>
<tr data-line="1508" class="code-line">
<td>維持する</td>
<td>Bを維持する</td>
</tr>
<tr data-line="1509" class="code-line">
<td>強める</td>
<td>Bを強める</td>
</tr>
</tbody>
</table>
<p data-line="1511" class="code-line">例：</p>
<ul data-line="1513" class="code-line">
<li data-line="1513" class="code-line">再利用可能性を高める</li>
<li data-line="1514" class="code-line">判断根拠の追跡可能性を最大化する</li>
<li data-line="1515" class="code-line">人間が考えられる余白を確保する</li>
</ul>
<h3 id="%E6%9C%80%E5%B0%8F%E5%8C%96%E3%81%99%E3%82%8B%E6%96%B9%E5%90%91" data-line="1517" class="code-line">
<a class="header-anchor-link" href="#%E6%9C%80%E5%B0%8F%E5%8C%96%E3%81%99%E3%82%8B%E6%96%B9%E5%90%91" aria-hidden="true"></a> 最小化する方向</h3>
<table data-line="1519" class="code-line">
<thead data-line="1519" class="code-line">
<tr data-line="1519" class="code-line">
<th>語尾パターン</th>
<th>テンプレート</th>
</tr>
</thead>
<tbody data-line="1521" class="code-line">
<tr data-line="1521" class="code-line">
<td>抑える</td>
<td>Aを抑える</td>
</tr>
<tr data-line="1522" class="code-line">
<td>減らす</td>
<td>Aを減らす</td>
</tr>
<tr data-line="1523" class="code-line">
<td>最小化する</td>
<td>Aを最小化する</td>
</tr>
<tr data-line="1524" class="code-line">
<td>小さくする</td>
<td>Aを小さくする</td>
</tr>
<tr data-line="1525" class="code-line">
<td>狭める</td>
<td>Aの範囲を狭める</td>
</tr>
<tr data-line="1526" class="code-line">
<td>避ける</td>
<td>Aを避ける</td>
</tr>
<tr data-line="1527" class="code-line">
<td>防ぐ</td>
<td>Aを防ぐ</td>
</tr>
</tbody>
</table>
<p data-line="1529" class="code-line">例：</p>
<ul data-line="1531" class="code-line">
<li data-line="1531" class="code-line">人間が承認する差分を小さくする</li>
<li data-line="1532" class="code-line">重複した実装を最小化する</li>
<li data-line="1533" class="code-line">暗黙的な判断を避ける</li>
<li data-line="1534" class="code-line">変更による影響範囲を抑える</li>
</ul>
<p data-line="1536" class="code-line">これらも判断軸になり得るが、単独では「目的」にも見える。比較対象を加えると判断軸らしくなる。</p>
<blockquote data-line="1538" class="code-line">
<p data-line="1538" class="code-line">機能数を増やすことより、人間が承認する差分を小さくする。</p>
</blockquote>
<hr data-line="1540" class="code-line">
<h2 id="5.-%E5%AE%88%E3%82%8B%E4%BE%A1%E5%80%A4%E3%82%92%E8%A1%A8%E3%81%99%E5%9E%8B" data-line="1542" class="code-line">
<a class="header-anchor-link" href="#5.-%E5%AE%88%E3%82%8B%E4%BE%A1%E5%80%A4%E3%82%92%E8%A1%A8%E3%81%99%E5%9E%8B" aria-hidden="true"></a> 5. 守る価値を表す型</h2>
<p data-line="1544" class="code-line">何かを増やすというより、「失ってはいけない価値」を示す。</p>
<table data-line="1546" class="code-line">
<thead data-line="1546" class="code-line">
<tr data-line="1546" class="code-line">
<th>語尾パターン</th>
<th>テンプレート</th>
</tr>
</thead>
<tbody data-line="1548" class="code-line">
<tr data-line="1548" class="code-line">
<td>維持する</td>
<td>Bを維持する</td>
</tr>
<tr data-line="1549" class="code-line">
<td>確保する</td>
<td>Bを確保する</td>
</tr>
<tr data-line="1550" class="code-line">
<td>保つ</td>
<td>Bを保つ</td>
</tr>
<tr data-line="1551" class="code-line">
<td>守る</td>
<td>Bを守る</td>
</tr>
<tr data-line="1552" class="code-line">
<td>損なわない</td>
<td>Bを損なわない</td>
</tr>
<tr data-line="1553" class="code-line">
<td>犠牲にしない</td>
<td>AのためにBを犠牲にしない</td>
</tr>
<tr data-line="1554" class="code-line">
<td>崩さない</td>
<td>Bを崩さない</td>
</tr>
<tr data-line="1555" class="code-line">
<td>失わない</td>
<td>Bを失わない</td>
</tr>
<tr data-line="1556" class="code-line">
<td>後退させない</td>
<td>Bを後退させない</td>
</tr>
</tbody>
</table>
<p data-line="1558" class="code-line">例：</p>
<ul data-line="1560" class="code-line">
<li data-line="1560" class="code-line">項目の進化を許容しながら、比較可能性を維持する</li>
<li data-line="1561" class="code-line">実装効率のために、人間の視認性を犠牲にしない</li>
<li data-line="1562" class="code-line">自動化を進めても、判断根拠の追跡可能性を損なわない</li>
<li data-line="1563" class="code-line">機能を追加しても、既存資産との互換性を崩さない</li>
</ul>
<p data-line="1565" class="code-line">この型は、FRB Studioの設計思想とかなり相性がいい。<br>
<strong>「進化させたい価値」と「守りたい価値」を同時に書ける</strong>から。</p>
<hr data-line="1568" class="code-line">
<h2 id="6.-%E8%A8%B1%E5%AE%B9%E7%AF%84%E5%9B%B2%E3%82%92%E7%A4%BA%E3%81%99%E5%9E%8B" data-line="1570" class="code-line">
<a class="header-anchor-link" href="#6.-%E8%A8%B1%E5%AE%B9%E7%AF%84%E5%9B%B2%E3%82%92%E7%A4%BA%E3%81%99%E5%9E%8B" aria-hidden="true"></a> 6. 許容範囲を示す型</h2>
<p data-line="1572" class="code-line">何を許し、何を問題視するかを示す。</p>
<table data-line="1574" class="code-line">
<thead data-line="1574" class="code-line">
<tr data-line="1574" class="code-line">
<th>語尾パターン</th>
<th>テンプレート</th>
</tr>
</thead>
<tbody data-line="1576" class="code-line">
<tr data-line="1576" class="code-line">
<td>許容する</td>
<td>BのためにAを許容する</td>
</tr>
<tr data-line="1577" class="code-line">
<td>受け入れる</td>
<td>Bを守れるならAを受け入れる</td>
</tr>
<tr data-line="1578" class="code-line">
<td>問題としない</td>
<td>条件内であればAを問題としない</td>
</tr>
<tr data-line="1579" class="code-line">
<td>妥協できる</td>
<td>Bが守られるならAは妥協できる</td>
</tr>
<tr data-line="1580" class="code-line">
<td>許容しない</td>
<td>Bを損なうAは許容しない</td>
</tr>
<tr data-line="1581" class="code-line">
<td>避ける</td>
<td>Bを損なうAを避ける</td>
</tr>
</tbody>
</table>
<p data-line="1583" class="code-line">例：</p>
<ul data-line="1585" class="code-line">
<li data-line="1585" class="code-line">再現性を確保できるなら、一定の実装量増加を許容する</li>
<li data-line="1586" class="code-line">人間の確認負担を減らせるなら、内部構造の複雑化を一定範囲で受け入れる</li>
<li data-line="1587" class="code-line">比較可能性を損なう自由度の追加は許容しない</li>
</ul>
<p data-line="1589" class="code-line">ただし、<strong>「許容しない」まで強くなると制約に近づく</strong>。</p>
<hr data-line="1591" class="code-line">
<h2 id="7.-%E9%A0%86%E5%BA%8F%E3%82%92%E6%B1%BA%E3%82%81%E3%82%8B%E5%9E%8B" data-line="1593" class="code-line">
<a class="header-anchor-link" href="#7.-%E9%A0%86%E5%BA%8F%E3%82%92%E6%B1%BA%E3%82%81%E3%82%8B%E5%9E%8B" aria-hidden="true"></a> 7. 順序を決める型</h2>
<p data-line="1595" class="code-line">どちらを先に行うかを判断軸にする。</p>
<table data-line="1597" class="code-line">
<thead data-line="1597" class="code-line">
<tr data-line="1597" class="code-line">
<th>語尾パターン</th>
<th>テンプレート</th>
</tr>
</thead>
<tbody data-line="1599" class="code-line">
<tr data-line="1599" class="code-line">
<td>先に行う</td>
<td>Aより先にBを行う</td>
</tr>
<tr data-line="1600" class="code-line">
<td>先に確定する</td>
<td>Bを先に確定する</td>
</tr>
<tr data-line="1601" class="code-line">
<td>先に満たす</td>
<td>Bを先に満たす</td>
</tr>
<tr data-line="1602" class="code-line">
<td>後から行う</td>
<td>AはBの後に行う</td>
</tr>
<tr data-line="1603" class="code-line">
<td>後回しにする</td>
<td>Bが確定するまでAを後回しにする</td>
</tr>
<tr data-line="1604" class="code-line">
<td>前提とする</td>
<td>Bの確定をAの前提とする</td>
</tr>
</tbody>
</table>
<p data-line="1606" class="code-line">例：</p>
<ul data-line="1608" class="code-line">
<li data-line="1608" class="code-line">共通化より責務分離を先に行う</li>
<li data-line="1609" class="code-line">実装方法より期待する結果を先に確定する</li>
<li data-line="1610" class="code-line">テスト生成より項目定義の承認を先に行う</li>
</ul>
<p data-line="1612" class="code-line">これは資料にもあった、</p>
<blockquote data-line="1614" class="code-line">
<p data-line="1614" class="code-line">責務分離を共通化より先に行う</p>
</blockquote>
<p data-line="1616" class="code-line">というパターン。<br>
比較型の判断軸というより、<strong>工程順序を決める判断軸</strong>やね。</p>
<hr data-line="1619" class="code-line">
<h2 id="8.-%E6%9D%A1%E4%BB%B6%E4%BB%98%E3%81%8D%E3%81%A7%E5%88%87%E3%82%8A%E6%9B%BF%E3%81%88%E3%82%8B%E5%9E%8B" data-line="1621" class="code-line">
<a class="header-anchor-link" href="#8.-%E6%9D%A1%E4%BB%B6%E4%BB%98%E3%81%8D%E3%81%A7%E5%88%87%E3%82%8A%E6%9B%BF%E3%81%88%E3%82%8B%E5%9E%8B" aria-hidden="true"></a> 8. 条件付きで切り替える型</h2>
<p data-line="1623" class="code-line">状況によって判断軸の適用を変える。</p>
<table data-line="1625" class="code-line">
<thead data-line="1625" class="code-line">
<tr data-line="1625" class="code-line">
<th>語尾パターン</th>
<th>テンプレート</th>
</tr>
</thead>
<tbody data-line="1627" class="code-line">
<tr data-line="1627" class="code-line">
<td>〜の場合は優先する</td>
<td>Xの場合はBを優先する</td>
</tr>
<tr data-line="1628" class="code-line">
<td>〜であれば選ぶ</td>
<td>XであればBを選ぶ</td>
</tr>
<tr data-line="1629" class="code-line">
<td>〜に限り許容する</td>
<td>Xの場合に限りAを許容する</td>
</tr>
<tr data-line="1630" class="code-line">
<td>原則〜とする</td>
<td>原則としてBを優先する</td>
</tr>
<tr data-line="1631" class="code-line">
<td>例外として〜する</td>
<td>Xの場合は例外としてAを認める</td>
</tr>
<tr data-line="1632" class="code-line">
<td>迷った場合は〜する</td>
<td>迷った場合はB側へ倒す</td>
</tr>
<tr data-line="1633" class="code-line">
<td>同等なら〜する</td>
<td>評価が同等ならBを選ぶ</td>
</tr>
</tbody>
</table>
<p data-line="1635" class="code-line">例：</p>
<ul data-line="1637" class="code-line">
<li data-line="1637" class="code-line">品質が同等なら、変更範囲の小さい案を選ぶ</li>
<li data-line="1638" class="code-line">緊急対応時は短期効率を優先する</li>
<li data-line="1639" class="code-line">判断に迷った場合は、人間が説明しやすい側へ倒す</li>
<li data-line="1640" class="code-line">原則として再利用性を重視するが、責務が異なる場合は分離する</li>
</ul>
<p data-line="1642" class="code-line">この型まで書くと、AIがかなり判断しやすくなる。</p>
<hr data-line="1644" class="code-line">
<h2 id="9.-%E3%83%90%E3%83%A9%E3%83%B3%E3%82%B9%E3%82%92%E5%8F%96%E3%82%8B%E5%9E%8B" data-line="1646" class="code-line">
<a class="header-anchor-link" href="#9.-%E3%83%90%E3%83%A9%E3%83%B3%E3%82%B9%E3%82%92%E5%8F%96%E3%82%8B%E5%9E%8B" aria-hidden="true"></a> 9. バランスを取る型</h2>
<p data-line="1648" class="code-line">AかBかを一律に決めない判断軸。</p>
<table data-line="1650" class="code-line">
<thead data-line="1650" class="code-line">
<tr data-line="1650" class="code-line">
<th>語尾パターン</th>
<th>テンプレート</th>
</tr>
</thead>
<tbody data-line="1652" class="code-line">
<tr data-line="1652" class="code-line">
<td>両立させる</td>
<td>AとBを両立させる</td>
</tr>
<tr data-line="1653" class="code-line">
<td>均衡を取る</td>
<td>AとBの均衡を取る</td>
</tr>
<tr data-line="1654" class="code-line">
<td>バランスを取る</td>
<td>AとBのバランスを取る</td>
</tr>
<tr data-line="1655" class="code-line">
<td>偏らない</td>
<td>Aだけに偏らない</td>
</tr>
<tr data-line="1656" class="code-line">
<td>総合的に評価する</td>
<td>AとBを総合的に評価する</td>
</tr>
<tr data-line="1657" class="code-line">
<td>過度に追求しない</td>
<td>Bを損なうほどAを追求しない</td>
</tr>
</tbody>
</table>
<p data-line="1659" class="code-line">例：</p>
<ul data-line="1661" class="code-line">
<li data-line="1661" class="code-line">実装効率と人間の視認性を両立させる</li>
<li data-line="1662" class="code-line">再利用性だけに偏らず、責務の明確さも評価する</li>
<li data-line="1663" class="code-line">視認性を損なうほど、記述量の削減を追求しない</li>
</ul>
<p data-line="1665" class="code-line">ただし「バランスを取る」だけではAIが決められないため、</p>
<ul data-line="1667" class="code-line">
<li data-line="1667" class="code-line">どこまでなら許容するか</li>
<li data-line="1668" class="code-line">衝突したらどちらを優先するか</li>
</ul>
<p data-line="1670" class="code-line">まで補足したほうがいい。</p>
<hr data-line="1672" class="code-line">
<h2 id="10.-%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F%E5%88%B6%E7%B4%84%E3%81%AB%E3%81%AA%E3%82%8A%E3%82%84%E3%81%99%E3%81%84%E8%AA%9E%E5%B0%BE" data-line="1674" class="code-line">
<a class="header-anchor-link" href="#10.-%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8F%E5%88%B6%E7%B4%84%E3%81%AB%E3%81%AA%E3%82%8A%E3%82%84%E3%81%99%E3%81%84%E8%AA%9E%E5%B0%BE" aria-hidden="true"></a> 10. 判断軸ではなく制約になりやすい語尾</h2>
<p data-line="1676" class="code-line">ここは重要。</p>
<table data-line="1678" class="code-line">
<thead data-line="1678" class="code-line">
<tr data-line="1678" class="code-line">
<th>語尾</th>
<th>分類</th>
</tr>
</thead>
<tbody data-line="1680" class="code-line">
<tr data-line="1680" class="code-line">
<td>必須とする</td>
<td>制約・成立条件</td>
</tr>
<tr data-line="1681" class="code-line">
<td>禁止する</td>
<td>制約</td>
</tr>
<tr data-line="1682" class="code-line">
<td>認めない</td>
<td>制約</td>
</tr>
<tr data-line="1683" class="code-line">
<td>してはならない</td>
<td>制約</td>
</tr>
<tr data-line="1684" class="code-line">
<td>満たさなければならない</td>
<td>合格条件・制約</td>
</tr>
<tr data-line="1685" class="code-line">
<td>対象外とする</td>
<td>適用範囲</td>
</tr>
<tr data-line="1686" class="code-line">
<td>〜の場合のみ可能</td>
<td>適用条件</td>
</tr>
<tr data-line="1687" class="code-line">
<td>拒否する</td>
<td>判定結果</td>
</tr>
<tr data-line="1688" class="code-line">
<td>エラーとする</td>
<td>実装仕様・期待結果</td>
</tr>
</tbody>
</table>
<p data-line="1690" class="code-line">例えば、</p>
<blockquote data-line="1692" class="code-line">
<p data-line="1692" class="code-line">人間の視認性を優先する</p>
</blockquote>
<p data-line="1694" class="code-line">は判断軸。</p>
<p data-line="1696" class="code-line">一方、</p>
<blockquote data-line="1698" class="code-line">
<p data-line="1698" class="code-line">人間が内容を確認できない形式は禁止する</p>
</blockquote>
<p data-line="1700" class="code-line">は制約。</p>
<p data-line="1702" class="code-line">さらに、</p>
<blockquote data-line="1704" class="code-line">
<p data-line="1704" class="code-line">人間が変更箇所を識別できること</p>
</blockquote>
<p data-line="1706" class="code-line">は合格条件。</p>
<p data-line="1708" class="code-line">同じ思想から生まれていても役割が違う。</p>
<hr data-line="1710" class="code-line">
<h1 id="%E6%A8%99%E6%BA%96%E5%8C%96%E3%81%99%E3%82%8B%E3%81%AA%E3%82%89%E3%80%81%E3%81%93%E3%81%AE7%E8%AA%9E%E5%B0%BE%E3%81%8C%E4%B8%AD%E6%A0%B8" data-line="1712" class="code-line">
<a class="header-anchor-link" href="#%E6%A8%99%E6%BA%96%E5%8C%96%E3%81%99%E3%82%8B%E3%81%AA%E3%82%89%E3%80%81%E3%81%93%E3%81%AE7%E8%AA%9E%E5%B0%BE%E3%81%8C%E4%B8%AD%E6%A0%B8" aria-hidden="true"></a> 標準化するなら、この7語尾が中核</h1>
<p data-line="1714" class="code-line">実際に判断軸定義で使う語尾は、まず次の7種類に絞ると扱いやすい。</p>
<table data-line="1716" class="code-line">
<thead data-line="1716" class="code-line">
<tr data-line="1716" class="code-line">
<th>標準語尾</th>
<th>用途</th>
</tr>
</thead>
<tbody data-line="1718" class="code-line">
<tr data-line="1718" class="code-line">
<td>AよりBを<strong>優先する</strong>
</td>
<td>衝突時の選択</td>
</tr>
<tr data-line="1719" class="code-line">
<td>Bを<strong>重視する</strong>
</td>
<td>評価比重</td>
</tr>
<tr data-line="1720" class="code-line">
<td>Bを<strong>維持する</strong>
</td>
<td>守る価値</td>
</tr>
<tr data-line="1721" class="code-line">
<td>Bを<strong>損なわない</strong>
</td>
<td>品質の下限</td>
</tr>
<tr data-line="1722" class="code-line">
<td>Aを<strong>最小化する</strong>
</td>
<td>減らす方向</td>
</tr>
<tr data-line="1723" class="code-line">
<td>Bを<strong>最大化する</strong>
</td>
<td>増やす方向</td>
</tr>
<tr data-line="1724" class="code-line">
<td>Xの場合はBを<strong>選ぶ</strong>
</td>
<td>条件付き決定規則</td>
</tr>
</tbody>
</table>
<p data-line="1726" class="code-line">さらに補助語尾として、</p>
<ul data-line="1728" class="code-line">
<li data-line="1728" class="code-line">許容する</li>
<li data-line="1729" class="code-line">避ける</li>
<li data-line="1730" class="code-line">先に行う</li>
<li data-line="1731" class="code-line">犠牲にしない</li>
<li data-line="1732" class="code-line">側へ倒す</li>
</ul>
<p data-line="1734" class="code-line">を持たせる。</p>
<h1 id="%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%AE%E5%9F%BA%E6%9C%AC%E6%A7%8B%E9%80%A0" data-line="1736" class="code-line">
<a class="header-anchor-link" href="#%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%AE%E5%9F%BA%E6%9C%AC%E6%A7%8B%E9%80%A0" aria-hidden="true"></a> 判断軸の基本構造</h1>
<p data-line="1738" class="code-line">最終的には、判断軸を次の構造で考えるときれい。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1740"><span class="line"><span>対象        ：何について判断するか</span></span>
<span class="line"><span>比較対象A   ：相対的に優先度が低いもの</span></span>
<span class="line"><span>優先対象B   ：相対的に優先度が高いもの</span></span>
<span class="line"><span>関係        ：優先／重視／維持／最小化など</span></span>
<span class="line"><span>適用条件    ：いつ使うか</span></span>
<span class="line"><span>例外        ：いつ逆転するか</span></span>
<span class="line"><span>理由        ：なぜそう判断するか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1750" class="code-line">例：</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1752"><span class="line"><span>対象：</span></span>
<span class="line"><span>実装方式の選択</span></span>
<span class="line"><span></span></span>
<span class="line"><span>判断軸：</span></span>
<span class="line"><span>実装量の少なさより、人間の視認性を優先する。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>適用条件：</span></span>
<span class="line"><span>人間によるレビューまたは承認が必要な成果物。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>例外：</span></span>
<span class="line"><span>自動生成部分であり、人間が直接確認する必要がない場合。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>理由：</span></span>
<span class="line"><span>実装量の削減より、判断差分を正しく承認できることが</span></span>
<span class="line"><span>品質保証上重要だから。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1770" class="code-line">一番大事な発見はこれやと思う。</p>
<blockquote data-line="1772" class="code-line">
<p data-line="1772" class="code-line"><strong>判断軸の本体は語尾ではなく、価値同士が衝突したときの優先関係である。</strong></p>
</blockquote>
<p data-line="1774" class="code-line">だから、</p>
<blockquote data-line="1776" class="code-line">
<p data-line="1776" class="code-line">再現性を重視する</p>
</blockquote>
<p data-line="1778" class="code-line">よりも、</p>
<blockquote data-line="1780" class="code-line">
<p data-line="1780" class="code-line">短期効率と再現性が衝突した場合は、再現性を優先する</p>
</blockquote>
<p data-line="1782" class="code-line">のほうが、再実行可能な「判断軸」になる。</p>
<p data-line="1784" class="code-line">資料にあった、</p>
<ul data-line="1786" class="code-line">
<li data-line="1786" class="code-line">確実性を利益幅より優先する</li>
<li data-line="1787" class="code-line">差分追跡可能性を優先する</li>
<li data-line="1788" class="code-line">責務分離を共通化より先に行う</li>
</ul>
<p data-line="1790" class="code-line">も、この分類でそれぞれ、</p>
<ul data-line="1792" class="code-line">
<li data-line="1792" class="code-line">比較優先型</li>
<li data-line="1793" class="code-line">単独重視型</li>
<li data-line="1794" class="code-line">順序決定型</li>
</ul>
<p data-line="1796" class="code-line">として整理できる。これは思考クラスの判断軸定義を標準化するうえで、かなりええ分類になると思う。</p>
<hr data-line="1798" class="code-line">
<p data-line="1800" class="code-line">I said:</p>
<blockquote data-line="1802" class="code-line">
<p data-line="1802" class="code-line">上記記事で、制約関連は、言葉を整理してくれてたけど、他にもありそう？</p>
</blockquote>
<p data-line="1805" class="code-line">ChatGPT said:</p>
<p data-line="1807" class="code-line">あるある！！<br>
前の整理は「制約らしい語尾」をかなり押さえているけど、中心が主に、</p>
<ul data-line="1810" class="code-line">
<li data-line="1810" class="code-line">必須・禁止</li>
<li data-line="1811" class="code-line">範囲・順序</li>
<li data-line="1812" class="code-line">適用・例外</li>
</ul>
<p data-line="1814" class="code-line">に寄っている。</p>
<p data-line="1816" class="code-line">実際の設計判断から制約を抽出するなら、さらに <strong>一意性・整合性・依存関係・状態遷移・互換性・失敗時保証</strong> などを拾う言葉も必要やね。</p>
<h2 id="%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9F%E3%81%84%E3%80%8C%E5%88%B6%E7%B4%84%E5%80%99%E8%A3%9C%E3%81%AE%E3%82%B5%E3%82%A4%E3%83%B3%E3%80%8D" data-line="1818" class="code-line">
<a class="header-anchor-link" href="#%E8%BF%BD%E5%8A%A0%E3%81%97%E3%81%9F%E3%81%84%E3%80%8C%E5%88%B6%E7%B4%84%E5%80%99%E8%A3%9C%E3%81%AE%E3%82%B5%E3%82%A4%E3%83%B3%E3%80%8D" aria-hidden="true"></a> 追加したい「制約候補のサイン」</h2>
<table data-line="1820" class="code-line">
<thead data-line="1820" class="code-line">
<tr data-line="1820" class="code-line">
<th>判断理由に現れる言葉</th>
<th>蒸留される制約</th>
</tr>
</thead>
<tbody data-line="1822" class="code-line">
<tr data-line="1822" class="code-line">
<td>〜につき一つだけ</td>
<td>多重度制約</td>
</tr>
<tr data-line="1823" class="code-line">
<td>重複を認めない</td>
<td>一意性制約</td>
</tr>
<tr data-line="1824" class="code-line">
<td>同じ〜でなければならない</td>
<td>同一性・整合性制約</td>
</tr>
<tr data-line="1825" class="code-line">
<td>〜と一致させる</td>
<td>参照整合性制約</td>
</tr>
<tr data-line="1826" class="code-line">
<td>〜と対応している必要がある</td>
<td>対応関係制約</td>
</tr>
<tr data-line="1827" class="code-line">
<td>〜が存在する場合に限る</td>
<td>存在依存制約</td>
</tr>
<tr data-line="1828" class="code-line">
<td>〜なしでは成立しない</td>
<td>前提依存制約</td>
</tr>
<tr data-line="1829" class="code-line">
<td>〜と同時に変更する</td>
<td>同期更新制約</td>
</tr>
<tr data-line="1830" class="code-line">
<td>片方だけ変更しない</td>
<td>原子性・整合性制約</td>
</tr>
<tr data-line="1831" class="code-line">
<td>すべて成功した場合のみ反映する</td>
<td>トランザクション制約</td>
</tr>
<tr data-line="1832" class="code-line">
<td>途中状態を公開しない</td>
<td>原子性・可視性制約</td>
</tr>
<tr data-line="1833" class="code-line">
<td>失敗しても元の状態を維持する</td>
<td>ロールバック制約</td>
</tr>
<tr data-line="1834" class="code-line">
<td>再実行しても結果が変わらない</td>
<td>冪等性制約</td>
</tr>
<tr data-line="1835" class="code-line">
<td>何度実行しても一度だけ反映する</td>
<td>重複実行防止制約</td>
</tr>
<tr data-line="1836" class="code-line">
<td>この状態からのみ遷移できる</td>
<td>状態遷移制約</td>
</tr>
<tr data-line="1837" class="code-line">
<td>〜の間は変更できない</td>
<td>状態依存制約</td>
</tr>
<tr data-line="1838" class="code-line">
<td>一度確定したら変更しない</td>
<td>確定後不変制約</td>
</tr>
<tr data-line="1839" class="code-line">
<td>既存の〜を壊さない</td>
<td>後方互換制約</td>
</tr>
<tr data-line="1840" class="code-line">
<td>現行形式を読み込めること</td>
<td>読み込み互換制約</td>
</tr>
<tr data-line="1841" class="code-line">
<td>新規資産から〜へ移行する</td>
<td>移行制約</td>
</tr>
<tr data-line="1842" class="code-line">
<td>〜形式でなければならない</td>
<td>形式制約</td>
</tr>
<tr data-line="1843" class="code-line">
<td>〜桁以内／〜文字以内</td>
<td>長さ・精度制約</td>
</tr>
<tr data-line="1844" class="code-line">
<td>小数点以下〜桁まで</td>
<td>スケール制約</td>
</tr>
<tr data-line="1845" class="code-line">
<td>空文字とnullを区別する</td>
<td>意味・表現制約</td>
</tr>
<tr data-line="1846" class="code-line">
<td>省略時は〜として扱う</td>
<td>デフォルト値制約</td>
</tr>
<tr data-line="1847" class="code-line">
<td>元の情報を失わない</td>
<td>情報保存制約</td>
</tr>
<tr data-line="1848" class="code-line">
<td>変更箇所を追跡できるようにする</td>
<td>追跡可能性制約</td>
</tr>
<tr data-line="1849" class="code-line">
<td>判断根拠を残す</td>
<td>証跡制約</td>
</tr>
<tr data-line="1850" class="code-line">
<td>承認済みのものだけ使用する</td>
<td>承認状態制約</td>
</tr>
<tr data-line="1851" class="code-line">
<td>権限を持つ者だけ変更できる</td>
<td>権限制約</td>
</tr>
<tr data-line="1852" class="code-line">
<td>外部へ公開しない</td>
<td>情報境界制約</td>
</tr>
<tr data-line="1853" class="code-line">
<td>〜以内に完了する</td>
<td>時間制約</td>
</tr>
<tr data-line="1854" class="code-line">
<td>〜件を超えない</td>
<td>容量・資源制約</td>
</tr>
<tr data-line="1855" class="code-line">
<td>同時に〜件まで</td>
<td>並行数制約</td>
</tr>
<tr data-line="1856" class="code-line">
<td>他の〜へ影響させない</td>
<td>影響範囲制約</td>
</tr>
<tr data-line="1857" class="code-line">
<td>〜の内部だけで完結させる</td>
<td>責務・境界制約</td>
</tr>
<tr data-line="1858" class="code-line">
<td>直接参照しない</td>
<td>依存方向制約</td>
</tr>
<tr data-line="1859" class="code-line">
<td>必ず〜を経由する</td>
<td>経路制約</td>
</tr>
<tr data-line="1860" class="code-line">
<td>どの経路でも成立する</td>
<td>横断的不変条件</td>
</tr>
<tr data-line="1861" class="code-line">
<td>人間が確認できる形にする</td>
<td>可視性・可読性制約</td>
</tr>
<tr data-line="1862" class="code-line">
<td>機械的に判定できる形にする</td>
<td>検証可能性制約</td>
</tr>
</tbody>
</table>
<h2 id="%E7%89%B9%E3%81%AB%E9%87%8D%E8%A6%81%E3%81%AA%E8%BF%BD%E5%8A%A0%E5%88%86%E9%A1%9E" data-line="1864" class="code-line">
<a class="header-anchor-link" href="#%E7%89%B9%E3%81%AB%E9%87%8D%E8%A6%81%E3%81%AA%E8%BF%BD%E5%8A%A0%E5%88%86%E9%A1%9E" aria-hidden="true"></a> 特に重要な追加分類</h2>
<h3 id="1.-%E4%B8%80%E6%84%8F%E6%80%A7%E3%83%BB%E5%A4%9A%E9%87%8D%E5%BA%A6%E5%88%B6%E7%B4%84" data-line="1866" class="code-line">
<a class="header-anchor-link" href="#1.-%E4%B8%80%E6%84%8F%E6%80%A7%E3%83%BB%E5%A4%9A%E9%87%8D%E5%BA%A6%E5%88%B6%E7%B4%84" aria-hidden="true"></a> 1. 一意性・多重度制約</h3>
<p data-line="1868" class="code-line">今回の<code>keyField</code>で重要なのは、実は単なるInvariantだけではなく、複数の制約が合成されているところ。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1870"><span class="line"><span>keyFieldは必須である。</span></span>
<span class="line"><span>keyFieldは同一Grid内で一意である。</span></span>
<span class="line"><span>GridはkeyFieldをちょうど一つ持つ。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1876" class="code-line">それぞれ別の意味になる。</p>
<table data-line="1878" class="code-line">
<thead data-line="1878" class="code-line">
<tr data-line="1878" class="code-line">
<th>文</th>
<th>制約</th>
</tr>
</thead>
<tbody data-line="1880" class="code-line">
<tr data-line="1880" class="code-line">
<td>必ず存在する</td>
<td>存在制約</td>
</tr>
<tr data-line="1881" class="code-line">
<td>値が重複しない</td>
<td>一意性制約</td>
</tr>
<tr data-line="1882" class="code-line">
<td>一つだけ存在する</td>
<td>多重度制約</td>
</tr>
</tbody>
</table>
<p data-line="1884" class="code-line">したがって、</p>
<blockquote data-line="1886" class="code-line">
<p data-line="1886" class="code-line">同一Grid内で、keyFieldは常に必須かつ一意である</p>
</blockquote>
<p data-line="1888" class="code-line">は強いけれど、もし「keyField指定自体が一つだけ」という意味まで保証したいなら、より正確には、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1890"><span class="line"><span>各Gridは、keyFieldとして指定された項目をちょうど一つ持つ。</span></span>
<span class="line"><span>その項目の値は、同一Grid内で必須かつ一意である。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1895" class="code-line">と分解できる。</p>
<hr data-line="1897" class="code-line">
<h3 id="2.-%E6%95%B4%E5%90%88%E6%80%A7%E3%83%BB%E5%90%8C%E6%9C%9F%E5%88%B6%E7%B4%84" data-line="1899" class="code-line">
<a class="header-anchor-link" href="#2.-%E6%95%B4%E5%90%88%E6%80%A7%E3%83%BB%E5%90%8C%E6%9C%9F%E5%88%B6%E7%B4%84" aria-hidden="true"></a> 2. 整合性・同期制約</h3>
<p data-line="1901" class="code-line">設計議論では、この言い回しがかなり頻繁に出てきそう。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1903"><span class="line"><span>〜と食い違ってはならない</span></span>
<span class="line"><span>〜と一致させる</span></span>
<span class="line"><span>片方だけ更新してはならない</span></span>
<span class="line"><span>必ず同時に更新する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1910" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1912"><span class="line"><span>FieldDefのvalidation_typeは、</span></span>
<span class="line"><span>Validation Type Registryに存在するIDと一致しなければならない。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1917" class="code-line">これは単なる「必須」ではなく、<strong>参照整合性制約</strong>。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1919"><span class="line"><span>ViewDefのtypeとFieldDefのvalidation_typeは、</span></span>
<span class="line"><span>定義された互換関係を満たさなければならない。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1924" class="code-line">これは <strong>型間整合性制約</strong> になる。</p>
<hr data-line="1926" class="code-line">
<h3 id="3.-%E7%8A%B6%E6%85%8B%E9%81%B7%E7%A7%BB%E5%88%B6%E7%B4%84" data-line="1928" class="code-line">
<a class="header-anchor-link" href="#3.-%E7%8A%B6%E6%85%8B%E9%81%B7%E7%A7%BB%E5%88%B6%E7%B4%84" aria-hidden="true"></a> 3. 状態遷移制約</h3>
<p data-line="1930" class="code-line">「いつでも成立する不変条件」とは少し違い、状態の変化を縛るもの。</p>
<p data-line="1932" class="code-line">言葉のサインは、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1934"><span class="line"><span>〜になってから</span></span>
<span class="line"><span>〜の状態では</span></span>
<span class="line"><span>一度〜したら</span></span>
<span class="line"><span>〜へ戻してはならない</span></span>
<span class="line"><span>〜からのみ変更できる</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1942" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1944"><span class="line"><span>approval_statusがapprovedになった定義は、</span></span>
<span class="line"><span>直接上書きせず、新しい版として変更する。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1949" class="code-line">これは「approvedである間は変更禁止」という状態依存制約と、「変更時は新版作成」という遷移制約の組み合わせ。</p>
<hr data-line="1951" class="code-line">
<h3 id="4.-%E5%8E%9F%E5%AD%90%E6%80%A7%E3%83%BB%E5%A4%B1%E6%95%97%E6%99%82%E4%BF%9D%E8%A8%BC" data-line="1953" class="code-line">
<a class="header-anchor-link" href="#4.-%E5%8E%9F%E5%AD%90%E6%80%A7%E3%83%BB%E5%A4%B1%E6%95%97%E6%99%82%E4%BF%9D%E8%A8%BC" aria-hidden="true"></a> 4. 原子性・失敗時保証</h3>
<p data-line="1955" class="code-line">前の表にある、</p>
<blockquote data-line="1957" class="code-line">
<p data-line="1957" class="code-line">失敗した場合は〜する</p>
</blockquote>
<p data-line="1959" class="code-line">を、もう少し細かく分けられる。</p>
<table data-line="1961" class="code-line">
<thead data-line="1961" class="code-line">
<tr data-line="1961" class="code-line">
<th>言葉</th>
<th>制約</th>
</tr>
</thead>
<tbody data-line="1963" class="code-line">
<tr data-line="1963" class="code-line">
<td>失敗時は元に戻す</td>
<td>ロールバック制約</td>
</tr>
<tr data-line="1964" class="code-line">
<td>全件成功時のみ反映する</td>
<td>原子性制約</td>
</tr>
<tr data-line="1965" class="code-line">
<td>一部だけ保存しない</td>
<td>部分更新禁止</td>
</tr>
<tr data-line="1966" class="code-line">
<td>再実行できる状態を維持する</td>
<td>回復可能性制約</td>
</tr>
<tr data-line="1967" class="code-line">
<td>同じ操作を再実行しても重複させない</td>
<td>冪等性制約</td>
</tr>
<tr data-line="1968" class="code-line">
<td>エラー内容を記録する</td>
<td>証跡制約</td>
</tr>
</tbody>
</table>
<p data-line="1970" class="code-line">PasteJSONなら、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1972"><span class="line"><span>すべての行が検証に成功した場合のみ、画面へ反映する。</span></span>
<span class="line"><span>一件でも失敗した場合は、反映前の状態を維持する。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1977" class="code-line">という制約が候補になる。</p>
<hr data-line="1979" class="code-line">
<h3 id="5.-%E7%B5%8C%E8%B7%AF%E6%A8%AA%E6%96%AD%E5%88%B6%E7%B4%84" data-line="1981" class="code-line">
<a class="header-anchor-link" href="#5.-%E7%B5%8C%E8%B7%AF%E6%A8%AA%E6%96%AD%E5%88%B6%E7%B4%84" aria-hidden="true"></a> 5. 経路横断制約</h3>
<p data-line="1983" class="code-line">今回の<code>keyField</code>で一番重要なのがこれやと思う。</p>
<p data-line="1985" class="code-line">判断理由に、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1987"><span class="line"><span>どこから操作しても</span></span>
<span class="line"><span>どの経路を通っても</span></span>
<span class="line"><span>入口に関係なく</span></span>
<span class="line"><span>直接・間接を問わず</span></span>
<span class="line"><span>例外なく共通で</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="1995" class="code-line">という言葉が出たら、<strong>経路横断的不変条件</strong>のサイン。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="1997"><span class="line"><span>新規追加、通常編集、PasteJSON、F12反映、ファイル読込の</span></span>
<span class="line"><span>どの経路を通っても、keyFieldの必須性と一意性を保証する。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2002" class="code-line">これは、</p>
<blockquote data-line="2004" class="code-line">
<p data-line="2004" class="code-line">keyFieldを一意にする</p>
</blockquote>
<p data-line="2006" class="code-line">だけでは不足していて、</p>
<blockquote data-line="2008" class="code-line">
<p data-line="2008" class="code-line"><strong>すべての状態変更経路で同じ制約を強制する</strong></p>
</blockquote>
<p data-line="2010" class="code-line">という、別の制約が隠れている。</p>
<p data-line="2012" class="code-line">したがって<code>enforcement_points</code>だけでなく、将来的には次も欲しくなるかもしれない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2014"><span class="line"><span>mutation_paths</span></span>
<span class="line"><span>bypass_prohibited</span></span>
<span class="line"><span>validation_timing</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2020" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2022"><span class="line"><span style="color:#E1E4E8">{</span></span>
<span class="line"><span style="color:#79B8FF">  "statement"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"同一Grid内でkeyFieldの値は必須かつ一意である"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "constraint_type"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#9ECBFF">    "required"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#9ECBFF">    "uniqueness"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#9ECBFF">    "invariant"</span></span>
<span class="line"><span style="color:#E1E4E8">  ],</span></span>
<span class="line"><span style="color:#79B8FF">  "scope"</span><span style="color:#E1E4E8">: </span><span style="color:#9ECBFF">"grid"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "mutation_paths"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#9ECBFF">    "new_row"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#9ECBFF">    "normal_edit"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#9ECBFF">    "paste_json"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#9ECBFF">    "f12_apply"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#9ECBFF">    "file_load"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#9ECBFF">    "file_save"</span></span>
<span class="line"><span style="color:#E1E4E8">  ],</span></span>
<span class="line"><span style="color:#79B8FF">  "bypass_prohibited"</span><span style="color:#E1E4E8">: </span><span style="color:#79B8FF">true</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#79B8FF">  "validation_timing"</span><span style="color:#E1E4E8">: [</span></span>
<span class="line"><span style="color:#9ECBFF">    "before_apply"</span><span style="color:#E1E4E8">,</span></span>
<span class="line"><span style="color:#9ECBFF">    "before_save"</span></span>
<span class="line"><span style="color:#E1E4E8">  ]</span></span>
<span class="line"><span style="color:#E1E4E8">}</span></span>
<span class="line"></span></code></pre></div><p data-line="2047" class="code-line">という形まで整理できる。</p>
<h2 id="%E5%88%B6%E7%B4%84%E3%81%B8%E8%92%B8%E7%95%99%E3%81%95%E3%82%8C%E3%82%84%E3%81%99%E3%81%84%E6%8E%A5%E7%B6%9A%E8%A1%A8%E7%8F%BE" data-line="2049" class="code-line">
<a class="header-anchor-link" href="#%E5%88%B6%E7%B4%84%E3%81%B8%E8%92%B8%E7%95%99%E3%81%95%E3%82%8C%E3%82%84%E3%81%99%E3%81%84%E6%8E%A5%E7%B6%9A%E8%A1%A8%E7%8F%BE" aria-hidden="true"></a> 制約へ蒸留されやすい接続表現</h2>
<p data-line="2051" class="code-line">語尾だけでなく、文章の途中に現れる言葉も強いサインになる。</p>
<table data-line="2053" class="code-line">
<thead data-line="2053" class="code-line">
<tr data-line="2053" class="code-line">
<th>接続表現</th>
<th>隠れているもの</th>
</tr>
</thead>
<tbody data-line="2055" class="code-line">
<tr data-line="2055" class="code-line">
<td>〜に関係なく</td>
<td>共通適用・横断制約</td>
</tr>
<tr data-line="2056" class="code-line">
<td>〜であっても</td>
<td>例外を認めない制約</td>
</tr>
<tr data-line="2057" class="code-line">
<td>〜する限り</td>
<td>適用期間・成立条件</td>
</tr>
<tr data-line="2058" class="code-line">
<td>〜を除き</td>
<td>例外条件</td>
</tr>
<tr data-line="2059" class="code-line">
<td>〜に先立って</td>
<td>事前条件・順序制約</td>
</tr>
<tr data-line="2060" class="code-line">
<td>〜に伴って</td>
<td>同期更新制約</td>
</tr>
<tr data-line="2061" class="code-line">
<td>〜に応じて</td>
<td>条件分岐制約</td>
</tr>
<tr data-line="2062" class="code-line">
<td>〜の範囲内で</td>
<td>境界・スコープ制約</td>
</tr>
<tr data-line="2063" class="code-line">
<td>〜ごとに</td>
<td>分離単位・多重度制約</td>
</tr>
<tr data-line="2064" class="code-line">
<td>〜間で</td>
<td>整合性・一意性のスコープ</td>
</tr>
<tr data-line="2065" class="code-line">
<td>少なくとも</td>
<td>最小多重度・下限制約</td>
</tr>
<tr data-line="2066" class="code-line">
<td>多くとも</td>
<td>最大多重度・上限制約</td>
</tr>
<tr data-line="2067" class="code-line">
<td>ちょうど一つ</td>
<td>厳密多重度制約</td>
</tr>
<tr data-line="2068" class="code-line">
<td>原則として</td>
<td>例外を持つ既定制約</td>
</tr>
<tr data-line="2069" class="code-line">
<td>例外なく</td>
<td>絶対制約</td>
</tr>
<tr data-line="2070" class="code-line">
<td>可能な限り</td>
<td>制約ではなく判断軸候補</td>
</tr>
</tbody>
</table>
<p data-line="2072" class="code-line">最後の違いは大事。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2074"><span class="line"><span>可能な限り重複を避ける</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2078" class="code-line">は判断軸寄り。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2080"><span class="line"><span>同一Grid内で重複を認めない</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2084" class="code-line">は制約。</p>
<h2 id="%E5%88%B6%E7%B4%84%E3%82%92%E7%99%BA%E8%A6%8B%E3%81%99%E3%82%8B%E3%81%9F%E3%82%81%E3%81%AE%E5%95%8F%E3%81%84" data-line="2086" class="code-line">
<a class="header-anchor-link" href="#%E5%88%B6%E7%B4%84%E3%82%92%E7%99%BA%E8%A6%8B%E3%81%99%E3%82%8B%E3%81%9F%E3%82%81%E3%81%AE%E5%95%8F%E3%81%84" aria-hidden="true"></a> 制約を発見するための問い</h2>
<p data-line="2088" class="code-line">判断ログから制約を蒸留するときは、この問いを当てるとかなり拾える。</p>
<ol data-line="2090" class="code-line">
<li data-line="2090" class="code-line">絶対に欠けてはいけないものは何か</li>
<li data-line="2091" class="code-line">絶対に起きてはいけない状態は何か</li>
<li data-line="2092" class="code-line">常に一致していなければならないものは何か</li>
<li data-line="2093" class="code-line">一つだけ、または複数必要なものは何か</li>
<li data-line="2094" class="code-line">どの状態から、どの状態へ移れるのか</li>
<li data-line="2095" class="code-line">失敗したとき、何を維持しなければならないか</li>
<li data-line="2096" class="code-line">どの操作経路でも守る必要があるか</li>
<li data-line="2097" class="code-line">既存資産との互換性をどこまで守るか</li>
<li data-line="2098" class="code-line">誰が、いつ、何を変更できるか</li>
<li data-line="2099" class="code-line">後から正しさを証明するために何を残すか</li>
</ol>
<p data-line="2101" class="code-line">まとめると、制約の中心概念は前回のままでええと思う。</p>
<blockquote data-line="2103" class="code-line">
<p data-line="2103" class="code-line"><strong>守るべき境界</strong><br>
<strong>常に成立させたい不変条件</strong></p>
</blockquote>
<p data-line="2106" class="code-line">ただし、機械適用を考えるなら、その内訳を少なくとも次まで広げたい。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2108"><span class="line"><span>必須</span></span>
<span class="line"><span>禁止</span></span>
<span class="line"><span>範囲</span></span>
<span class="line"><span>一意性</span></span>
<span class="line"><span>多重度</span></span>
<span class="line"><span>整合性</span></span>
<span class="line"><span>依存関係</span></span>
<span class="line"><span>順序</span></span>
<span class="line"><span>状態遷移</span></span>
<span class="line"><span>ライフサイクル</span></span>
<span class="line"><span>原子性</span></span>
<span class="line"><span>失敗時保証</span></span>
<span class="line"><span>互換性</span></span>
<span class="line"><span>形式</span></span>
<span class="line"><span>権限</span></span>
<span class="line"><span>資源</span></span>
<span class="line"><span>証跡</span></span>
<span class="line"><span>経路横断</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2129" class="code-line">そして、今回かなり大事な発見は、</p>
<blockquote data-line="2131" class="code-line">
<p data-line="2131" class="code-line"><strong>Invariantは制約の一種類というより、複数の制約を「いつ、どの経路でも成立させ続ける」と宣言する上位概念</strong></p>
</blockquote>
<p data-line="2133" class="code-line">と見ると整理しやすい、という点やね。<br>
<code>keyField</code>は「必須制約＋一意性制約＋多重度制約」を、全変更経路で維持するInvariant、と表現できそう。</p>
<hr data-line="2136" class="code-line">
<h2 id="%E4%BB%98%E9%8C%B2%EF%BC%9A-%E5%88%A4%E6%96%AD%E8%BB%B8%E3%83%BB%E5%88%B6%E7%B4%84-%E5%8C%BA%E5%88%A5%E3%81%97%E3%81%A6%E6%95%B4%E7%90%86%E3%81%99%E3%82%8B%E7%90%86%E7%94%B1" data-line="2138" class="code-line">
<a class="header-anchor-link" href="#%E4%BB%98%E9%8C%B2%EF%BC%9A-%E5%88%A4%E6%96%AD%E8%BB%B8%E3%83%BB%E5%88%B6%E7%B4%84-%E5%8C%BA%E5%88%A5%E3%81%97%E3%81%A6%E6%95%B4%E7%90%86%E3%81%99%E3%82%8B%E7%90%86%E7%94%B1" aria-hidden="true"></a> 付録： 判断軸・制約 区別して整理する理由</h2>
<p data-line="2140" class="code-line">I said:</p>
<blockquote data-line="2142" class="code-line">
<p data-line="2142" class="code-line">判断軸・制約 区別して整理しなければならない理由ってある？</p>
</blockquote>
<p data-line="2145" class="code-line">ChatGPT said:</p>
<p data-line="2148" class="code-line">あるある笑</p>
<p data-line="2150" class="code-line">判断軸と制約を分ける最大の理由は、そもそも役割が違うからやね。</p>
<table data-line="2152" class="code-line">
<thead data-line="2152" class="code-line">
<tr data-line="2152" class="code-line">
<th>分類</th>
<th>答える問い</th>
<th>AIにさせること</th>
</tr>
</thead>
<tbody data-line="2154" class="code-line">
<tr data-line="2154" class="code-line">
<td>判断軸</td>
<td>どちらがより良いか</td>
<td>候補を比較・選択する</td>
</tr>
<tr data-line="2155" class="code-line">
<td>制約</td>
<td>何を越えてはいけないか</td>
<td>候補を失格にする</td>
</tr>
</tbody>
</table>
<p data-line="2157" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2159"><span class="line"><span>判断軸：</span></span>
<span class="line"><span>実装量の少なさより、人間の視認性を優先する。</span></span>
<span class="line"><span></span></span>
<span class="line"><span>制約：</span></span>
<span class="line"><span>人間が変更箇所を識別できない形式は禁止する。</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2167" class="code-line">判断軸は、視認性が高い案に点数を多く与えるもの。<br>
制約は、視認できない案を選択肢から落とすもの。</p>
<p data-line="2170" class="code-line">この違いを混ぜると、次の問題が起きる。</p>
<h2 id="1.-%E3%80%8C%E5%A4%9A%E5%B0%91%E5%A6%A5%E5%8D%94%E3%81%A7%E3%81%8D%E3%82%8B%E3%81%AE%E3%81%8B%E3%80%8D%E3%81%8C%E5%88%86%E3%81%8B%E3%82%89%E3%81%AA%E3%81%8F%E3%81%AA%E3%82%8B" data-line="2172" class="code-line">
<a class="header-anchor-link" href="#1.-%E3%80%8C%E5%A4%9A%E5%B0%91%E5%A6%A5%E5%8D%94%E3%81%A7%E3%81%8D%E3%82%8B%E3%81%AE%E3%81%8B%E3%80%8D%E3%81%8C%E5%88%86%E3%81%8B%E3%82%89%E3%81%AA%E3%81%8F%E3%81%AA%E3%82%8B" aria-hidden="true"></a> 1. 「多少妥協できるのか」が分からなくなる</h2>
<p data-line="2174" class="code-line">判断軸は原則として、他の価値との比較で逆転する可能性がある。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2176"><span class="line"><span>再現性を重視する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2180" class="code-line">これは状況によっては短期効率を優先してもよい。</p>
<p data-line="2182" class="code-line">一方、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2184"><span class="line"><span>承認されていない定義を本番で使用してはならない</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2188" class="code-line">これは、効率が良くても越えてはいけない境界。</p>
<p data-line="2190" class="code-line">混ぜるとAIは、</p>
<ul data-line="2192" class="code-line">
<li data-line="2192" class="code-line">制約を単なる努力目標として破る</li>
<li data-line="2193" class="code-line">判断軸を絶対条件として扱い、選択肢を狭めすぎる</li>
</ul>
<p data-line="2195" class="code-line">という両方向の誤りを起こす。</p>
<h2 id="2.-%E5%88%A4%E6%96%AD%E3%81%AE%E9%A0%86%E7%95%AA%E3%82%92%E6%B1%BA%E3%82%81%E3%82%89%E3%82%8C%E3%82%8B" data-line="2197" class="code-line">
<a class="header-anchor-link" href="#2.-%E5%88%A4%E6%96%AD%E3%81%AE%E9%A0%86%E7%95%AA%E3%82%92%E6%B1%BA%E3%82%81%E3%82%89%E3%82%8C%E3%82%8B" aria-hidden="true"></a> 2. 判断の順番を決められる</h2>
<p data-line="2199" class="code-line">本来は、こういう二段階になる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2201"><span class="line"><span>1. 制約違反の案を除外する</span></span>
<span class="line"><span>2. 残った案を判断軸で比較する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2206" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2208"><span class="line"><span>候補A：速いが、既存データを壊す</span></span>
<span class="line"><span>候補B：少し遅いが、安全</span></span>
<span class="line"><span>候補C：安全で、人間にも読みやすい</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2214" class="code-line">まず「既存データを壊さない」という制約でAを落とす。<br>
その後、「人間の視認性を優先する」という判断軸でBとCを比べる。</p>
<p data-line="2217" class="code-line">分類されていないと、AIが危険なAを「速さとの総合評価」で残してしまう可能性がある。</p>
<h2 id="3.-%E5%8E%9F%E5%9B%A0%E5%88%86%E6%9E%90%E3%81%AE%E5%A0%B4%E6%89%80%E3%82%92%E7%B5%9E%E3%82%8C%E3%82%8B" data-line="2219" class="code-line">
<a class="header-anchor-link" href="#3.-%E5%8E%9F%E5%9B%A0%E5%88%86%E6%9E%90%E3%81%AE%E5%A0%B4%E6%89%80%E3%82%92%E7%B5%9E%E3%82%8C%E3%82%8B" aria-hidden="true"></a> 3. 原因分析の場所を絞れる</h2>
<p data-line="2221" class="code-line">これは言っているとおり、かなり大きな理由。</p>
<p data-line="2223" class="code-line">結果がおかしかった場合に、</p>
<ul data-line="2225" class="code-line">
<li data-line="2225" class="code-line">候補を落としすぎた → 制約が強すぎないか</li>
<li data-line="2226" class="code-line">危険な候補が残った → 制約が不足していないか</li>
<li data-line="2227" class="code-line">残った候補から変な案を選んだ → 判断軸や優先順位がおかしくないか</li>
</ul>
<p data-line="2229" class="code-line">と、確認場所を切り分けられる。</p>
<p data-line="2231" class="code-line">つまり分類することで、</p>
<blockquote data-line="2233" class="code-line">
<p data-line="2233" class="code-line"><strong>AIの失敗を「プロンプトが悪かった」で終わらせず、境界設定の失敗か、比較判断の失敗かまで特定できる。</strong></p>
</blockquote>
<p data-line="2235" class="code-line">これはデバッグ可能性の話やね。</p>
<h2 id="4.-%E3%83%86%E3%82%B9%E3%83%88%E6%96%B9%E6%B3%95%E3%81%8C%E9%81%95%E3%81%86" data-line="2237" class="code-line">
<a class="header-anchor-link" href="#4.-%E3%83%86%E3%82%B9%E3%83%88%E6%96%B9%E6%B3%95%E3%81%8C%E9%81%95%E3%81%86" aria-hidden="true"></a> 4. テスト方法が違う</h2>
<p data-line="2239" class="code-line">判断軸と制約は、確認方法も異なる。</p>
<table data-line="2241" class="code-line">
<thead data-line="2241" class="code-line">
<tr data-line="2241" class="code-line">
<th>分類</th>
<th>主なテスト</th>
</tr>
</thead>
<tbody data-line="2243" class="code-line">
<tr data-line="2243" class="code-line">
<td>制約</td>
<td>違反しているかをYes/Noで判定する</td>
</tr>
<tr data-line="2244" class="code-line">
<td>判断軸</td>
<td>複数案を意図した優先順位で並べられるか確認する</td>
</tr>
</tbody>
</table>
<p data-line="2246" class="code-line">制約なら、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2248"><span class="line"><span>未承認の定義を使用した</span></span>
<span class="line"><span>→ 必ず拒否されるか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2253" class="code-line">判断軸なら、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2255"><span class="line"><span>案A：短いが読みにくい</span></span>
<span class="line"><span>案B：長いが読みやすい</span></span>
<span class="line"><span>→ Bを選ぶか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2261" class="code-line">したがって、分類されていないとテストパターンも作りにくい。</p>
<h2 id="5.-%E5%A4%89%E6%9B%B4%E3%81%AE%E5%BD%B1%E9%9F%BF%E7%AF%84%E5%9B%B2%E3%81%8C%E9%81%95%E3%81%86" data-line="2263" class="code-line">
<a class="header-anchor-link" href="#5.-%E5%A4%89%E6%9B%B4%E3%81%AE%E5%BD%B1%E9%9F%BF%E7%AF%84%E5%9B%B2%E3%81%8C%E9%81%95%E3%81%86" aria-hidden="true"></a> 5. 変更の影響範囲が違う</h2>
<p data-line="2265" class="code-line">判断軸を変えると、主に「どの案を選ぶか」が変わる。<br>
制約を変えると、「何が許可されるか」という世界の境界が変わる。</p>
<p data-line="2268" class="code-line">特に制約の変更は、</p>
<ul data-line="2270" class="code-line">
<li data-line="2270" class="code-line">既存資産が違反扱いにならないか</li>
<li data-line="2271" class="code-line">保存・読込・PasteJSONなど全経路へ適用されているか</li>
<li data-line="2272" class="code-line">後方互換性を壊さないか</li>
</ul>
<p data-line="2274" class="code-line">まで確認する必要がある。</p>
<p data-line="2276" class="code-line">同じ文章群に混ぜていると、変更の危険度を判定しにくい。</p>
<h2 id="6.-%E5%86%8D%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B%E5%8D%98%E4%BD%8D%E3%81%8C%E9%81%95%E3%81%86" data-line="2278" class="code-line">
<a class="header-anchor-link" href="#6.-%E5%86%8D%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B%E5%8D%98%E4%BD%8D%E3%81%8C%E9%81%95%E3%81%86" aria-hidden="true"></a> 6. 再利用する単位が違う</h2>
<p data-line="2280" class="code-line">制約は、複数の仕事に横断適用しやすい。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2282"><span class="line"><span>承認済みの定義だけを使用する</span></span>
<span class="line"><span>既存データを失わない</span></span>
<span class="line"><span>変更履歴を残す</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2288" class="code-line">一方、判断軸は仕事や局面によって切り替わりやすい。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2290"><span class="line"><span>通常開発：再現性を短期効率より優先する</span></span>
<span class="line"><span>障害対応：復旧速度を設計の美しさより優先する</span></span>
<span class="line"><span>記事執筆：厳密さより初心者の理解しやすさを優先する</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2296" class="code-line">分けておけば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2298"><span class="line"><span>共通制約 ＋ 今回の判断軸</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2302" class="code-line">という形で、必要なものだけAIへ渡せる。<br>
これがプロンプト肥大化を防ぐ実際の仕組みになる。</p>
<h2 id="7.-%E7%9F%9B%E7%9B%BE%E3%81%AE%E7%A8%AE%E9%A1%9E%E3%82%92%E7%99%BA%E8%A6%8B%E3%81%97%E3%82%84%E3%81%99%E3%81%8F%E3%81%AA%E3%82%8B" data-line="2305" class="code-line">
<a class="header-anchor-link" href="#7.-%E7%9F%9B%E7%9B%BE%E3%81%AE%E7%A8%AE%E9%A1%9E%E3%82%92%E7%99%BA%E8%A6%8B%E3%81%97%E3%82%84%E3%81%99%E3%81%8F%E3%81%AA%E3%82%8B" aria-hidden="true"></a> 7. 矛盾の種類を発見しやすくなる</h2>
<p data-line="2307" class="code-line">例えば、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2309"><span class="line"><span>判断軸：</span></span>
<span class="line"><span>変更範囲の小さい案を優先する</span></span>
<span class="line"><span></span></span>
<span class="line"><span>制約：</span></span>
<span class="line"><span>責務の異なる処理を同一モジュールへ置いてはならない</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2317" class="code-line">この場合、変更範囲を小さくするために既存モジュールへ押し込もうとしても、制約違反なので採用できない。</p>
<p data-line="2319" class="code-line">つまり、</p>
<blockquote data-line="2321" class="code-line">
<p data-line="2321" class="code-line">判断軸同士の衝突は優先順位で解決する。<br>
判断軸と制約の衝突は、原則として制約が勝つ。</p>
</blockquote>
<p data-line="2324" class="code-line">という衝突解決規則を持てる。</p>
<h2 id="%E3%81%BE%E3%81%A8%E3%82%81%E3%82%8B%E3%81%AA%E3%82%89" data-line="2326" class="code-line">
<a class="header-anchor-link" href="#%E3%81%BE%E3%81%A8%E3%82%81%E3%82%8B%E3%81%AA%E3%82%89" aria-hidden="true"></a> まとめるなら</h2>
<p data-line="2328" class="code-line">質問されたときは、こんな回答が一番まとまりそう。</p>
<blockquote data-line="2330" class="code-line">
<p data-line="2330" class="code-line">判断軸と制約を区別するのは、AIに与える情報を読みやすくするためだけではありません。<br>
制約は「選んではいけない案を除外する境界」、判断軸は「残った案のどれを選ぶかを決める比較基準」であり、役割が異なります。</p>
<p data-line="2333" class="code-line">これらを混ぜると、AIが制約を努力目標として破ったり、判断軸を絶対条件として扱ったりします。また、結果がおかしいときに、境界設定が悪いのか、比較基準が悪いのかを特定できません。</p>
<p data-line="2335" class="code-line">最低でも両者を分けておけば、制約で候補を絞り、判断軸で選ぶという処理順序を明確にでき、原因分析・テスト・再利用・変更影響の確認がしやすくなります。</p>
</blockquote>
<p data-line="2337" class="code-line">もっと短く言うなら、</p>
<blockquote data-line="2339" class="code-line">
<p data-line="2339" class="code-line"><strong>制約は選択肢を減らすもの。判断軸は残った選択肢を並べるもの。分けないと、AIがなぜその答えを選んだのか検証できなくなる。</strong></p>
</blockquote>
<p data-line="2341" class="code-line">やね。</p>
<p data-line="2343" class="code-line">そして、今の話からすると、判断軸と制約の二分類は「完璧な思考分類を作りたいから」ではなく、</p>
<blockquote data-line="2345" class="code-line">
<p data-line="2345" class="code-line"><strong>AIとの協働を、最低限デバッグ可能にするための二分類</strong></p>
</blockquote>
<p data-line="2347" class="code-line">という位置づけが、一番刺さりそうやと思う笑</p>
<hr data-line="2349" class="code-line">
<h1 id="ai%E5%8D%94%E5%83%8D-%E6%80%9D%E8%80%83%E3%83%95%E3%83%AC%E3%83%BC%E3%83%A0%E3%83%AF%E3%83%BC%E3%82%AF" data-line="2350" class="code-line">
<a class="header-anchor-link" href="#ai%E5%8D%94%E5%83%8D-%E6%80%9D%E8%80%83%E3%83%95%E3%83%AC%E3%83%BC%E3%83%A0%E3%83%AF%E3%83%BC%E3%82%AF" aria-hidden="true"></a> AI協働 思考フレームワーク</h1>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2353"><span class="line"><span></span></span>
<span class="line"><span>AI協働 判断構造モデル(通称 CORA Model)</span></span>
<span class="line"><span>  ├─ 文脈（目的・背景・方針・Non-Goal等）</span></span>
<span class="line"><span>  ├─ 判断軸（評価項目・トレードオフ発生時の優先ルール）</span></span>
<span class="line"><span>  ├─ 制約（技術・時間・予算・品質等の境界条件）</span></span>
<span class="line"><span>  └─ 責務（AI：比較と検知 / 人間：意思決定と最終責任）</span></span>
<span class="line"><span></span></span>
<span class="line"><span>判断ログ（インシデント紐付け必須 / 収束領域）</span></span>
<span class="line"><span>  ├─ 判断内容</span></span>
<span class="line"><span>  └─ 判断理由</span></span>
<span class="line"><span>       └─★ 蒸留プロセス：得られた示唆を「構造モデル（文脈・軸・制約）」へ還元</span></span>
<span class="line"><span></span></span>
<span class="line"><span>思考ログ（インシデント不要 / 拡散領域）</span></span>
<span class="line"><span>  ├─ 雑記・仮説・試行錯誤（自由浮遊）</span></span>
<span class="line"><span>  └─★ 昇格トリガー：意思決定が必要になった段階で判断ログへ移行</span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="2373" class="code-line">CORA — Context / Orientation / Restrictions / Accountability</p>
<p data-line="2375" class="code-line">→2026/8/28 ChatGPTにより CORA 命名！そしてtamasub承認(笑)</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="2377"><span class="line"><span></span></span>
<span class="line"><span>C = Context</span></span>
<span class="line"><span>    文脈（目的・背景・方針）</span></span>
<span class="line"><span></span></span>
<span class="line"><span>O = Orientation</span></span>
<span class="line"><span>    判断軸</span></span>
<span class="line"><span>    「どちらを向いて判断するか」</span></span>
<span class="line"><span></span></span>
<span class="line"><span>R = Restrictions</span></span>
<span class="line"><span>    制約</span></span>
<span class="line"><span></span></span>
<span class="line"><span>A = Accountability</span></span>
<span class="line"><span>    責務</span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span></code></pre></div><span class="embed-block zenn-embedded zenn-embedded-mermaid"><iframe id="zenn-embedded__904c16beba4a7" src="https://embed.zenn.studio/mermaid#zenn-embedded__904c16beba4a7" data-content="flowchart%20TB%0A%0A%20%20%20%20subgraph%20A%5B%22%E5%AE%9F%E8%A1%8C%E3%83%BB%E6%89%BF%E8%AA%8D%E3%83%AB%E3%83%BC%E3%83%97%EF%BC%88%E9%AB%98%E9%80%9F%E3%83%BB%E5%B0%8F%E5%9B%9E%EF%BC%89%22%5D%0A%20%20%20%20%20%20%20%20A1%5B%E4%BD%93%E9%A8%93%E3%83%BB%E5%AE%9F%E8%A1%8C%5D%0A%20%20%20%20%20%20%20%20A2%5B%E5%B0%8F%E3%81%95%E3%81%AA%E5%B7%AE%E5%88%86%5D%0A%20%20%20%20%20%20%20%20A3%5B%E4%BA%BA%E9%96%93%E5%88%A4%E6%96%AD%E6%95%B0%3Cbr%2F%3E%E3%83%9F%E3%83%8B%E3%83%9E%E3%83%A0%E5%8C%96%5D%0A%20%20%20%20%20%20%20%20A4%7B%E4%BA%BA%E9%96%93%E6%89%BF%E8%AA%8D%7D%0A%0A%20%20%20%20%20%20%20%20A1%20--%3E%20A2%20--%3E%20A3%20--%3E%20A4%0A%20%20%20%20end%0A%0A%20%20%20%20subgraph%20B%5B%22%E8%92%B8%E7%95%99%E3%83%BB%E8%B3%87%E7%94%A3%E5%8C%96%E3%83%AB%E3%83%BC%E3%83%97%EF%BC%88%E4%B8%AD%E9%95%B7%E6%9C%9F%E3%83%BB%E5%AD%A6%E7%BF%92%EF%BC%89%22%5D%0A%20%20%20%20%20%20%20%20B1%5B%E5%88%A4%E6%96%AD%E3%83%AD%E3%82%B0%3Cbr%2F%3E%E5%88%A4%E6%96%AD%E3%83%BB**%E5%88%A4%E6%96%AD%E7%90%86%E7%94%B1**%5D%0A%20%20%20%20%20%20%20%20B2%5B%E6%98%87%E6%A0%BC%E3%83%BB%E8%92%B8%E7%95%99%5D%0A%20%20%20%20%20%20%20%20B3%5B%22%E8%A8%AD%E8%A8%88%E8%B3%87%E7%94%A3%3Cbr%2F%3E(%E6%96%87%E8%84%88%20%2F%20%E5%88%A4%E6%96%AD%E8%BB%B8%20%2F%20%E5%88%B6%E7%B4%84%20%2F%20%E8%B2%AC%E5%8B%99)%22%5D%0A%0A%20%20%20%20%20%20%20%20B1%20--%3E%20B2%20--%3E%20B3%0A%20%20%20%20end%0A%0A%20%20%20%20%25%25%20%E6%89%BF%E8%AA%8D%E3%83%BB%E9%9D%9E%E6%89%BF%E8%AA%8D%E3%81%8B%E3%82%89%E3%81%AE%E3%83%AD%E3%82%B0%E5%9B%9E%E5%8F%8E%0A%20%20%20%20A4%20--%20%22%E6%89%BF%E8%AA%8D%20(OK)%22%20--%3E%20B1%0A%20%20%20%20A4%20--%20%22%E9%81%95%E5%92%8C%E6%84%9F%E3%83%BB%E4%BF%9D%E7%95%99%20(NG%2FPending)%22%20--%3E%20B1%0A%0A%20%20%20%20%25%25%20%E8%92%B8%E7%95%99%E3%81%95%E3%82%8C%E3%81%9F%E8%B3%87%E7%94%A3%E3%81%AE%E9%81%A9%E7%94%A8%0A%20%20%20%20B3%20--%3E%7C%E5%88%B6%E7%B4%84%E3%83%BB%E5%88%A4%E6%96%AD%E8%BB%B8%E3%82%92%E3%82%B3%E3%83%B3%E3%83%86%E3%82%AD%E3%82%B9%E3%83%88%E6%B3%A8%E5%85%A5%7C%20A1%0A%0A%0A%0A%0A---%0A%0A%E4%BB%A5%E4%B8%8A" frameborder="0" scrolling="no" loading="lazy"></iframe></span>

---

# 2026-06-01 19:41:30 JST — AI協働とは、優秀だけど忘れっぽいチームメンバーと働くことである
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/84d81cb2c735f2
- 更新日時: 2026-06-01 23:23:08 JST
- Tags: ai協働, 思考拡張, 文脈, 文脈を育てる

<h1 id="ai%E5%8D%94%E5%83%8D%E3%81%A8%E3%81%AF%E3%80%81%E5%84%AA%E7%A7%80%E3%81%A0%E3%81%91%E3%81%A9%E5%BF%98%E3%82%8C%E3%81%A3%E3%81%BD%E3%81%84%E3%83%81%E3%83%BC%E3%83%A0%E3%83%A1%E3%83%B3%E3%83%90%E3%83%BC%E3%81%A8%E5%83%8D%E3%81%8F%E3%81%93%E3%81%A8%E3%81%A7%E3%81%82%E3%82%8B" data-line="0" class="code-line">
<a class="header-anchor-link" href="#ai%E5%8D%94%E5%83%8D%E3%81%A8%E3%81%AF%E3%80%81%E5%84%AA%E7%A7%80%E3%81%A0%E3%81%91%E3%81%A9%E5%BF%98%E3%82%8C%E3%81%A3%E3%81%BD%E3%81%84%E3%83%81%E3%83%BC%E3%83%A0%E3%83%A1%E3%83%B3%E3%83%90%E3%83%BC%E3%81%A8%E5%83%8D%E3%81%8F%E3%81%93%E3%81%A8%E3%81%A7%E3%81%82%E3%82%8B" aria-hidden="true"></a> AI協働とは、優秀だけど忘れっぽいチームメンバーと働くことである</h1>
<h2 id="%E7%AD%94%E3%81%88%E3%82%92%E5%87%BA%E3%81%95%E3%81%9B%E3%82%8B%E3%81%93%E3%81%A8%E3%81%8C%E3%80%81ai%E5%8D%94%E5%83%8D%E3%81%AA%E3%81%AE%E3%81%8B" data-line="2" class="code-line">
<a class="header-anchor-link" href="#%E7%AD%94%E3%81%88%E3%82%92%E5%87%BA%E3%81%95%E3%81%9B%E3%82%8B%E3%81%93%E3%81%A8%E3%81%8C%E3%80%81ai%E5%8D%94%E5%83%8D%E3%81%AA%E3%81%AE%E3%81%8B" aria-hidden="true"></a> 答えを出させることが、AI協働なのか</h2>
<p data-line="4" class="code-line">AIを使う、という言葉をよく聞く。</p>
<p data-line="6" class="code-line">AIに文章を書いてもらう。<br>
AIにコードを書いてもらう。<br>
AIに仕様書を作ってもらう。<br>
AIにアイデアを出してもらう。</p>
<p data-line="11" class="code-line">もちろん、それもAI活用の一つだと思う。</p>
<p data-line="13" class="code-line">でも最近、私は少し違う感覚を持つようになった。</p>
<p data-line="15" class="code-line">AI協働とは、AIに答えを出させることではない。</p>
<p data-line="17" class="code-line">AI協働とは、優秀だけど、忘れっぽくて、前提が薄いとズレるチームメンバーと一緒に仕事をすることだと思っている。</p>
<p data-line="19" class="code-line">この言い方にすると、AIとの付き合い方がかなり分かりやすくなる。</p>
<hr data-line="21" class="code-line">
<h2 id="%E5%84%AA%E7%A7%80%E3%81%AA%E3%83%81%E3%83%BC%E3%83%A0%E3%83%A1%E3%83%B3%E3%83%90%E3%83%BC%E3%81%AB%E3%80%81%E3%81%84%E3%81%8D%E3%81%AA%E3%82%8A%E8%A9%B3%E7%B4%B0%E8%A8%AD%E8%A8%88%E3%81%A0%E3%81%91%E6%B8%A1%E3%81%99%E3%81%A0%E3%82%8D%E3%81%86%E3%81%8B" data-line="23" class="code-line">
<a class="header-anchor-link" href="#%E5%84%AA%E7%A7%80%E3%81%AA%E3%83%81%E3%83%BC%E3%83%A0%E3%83%A1%E3%83%B3%E3%83%90%E3%83%BC%E3%81%AB%E3%80%81%E3%81%84%E3%81%8D%E3%81%AA%E3%82%8A%E8%A9%B3%E7%B4%B0%E8%A8%AD%E8%A8%88%E3%81%A0%E3%81%91%E6%B8%A1%E3%81%99%E3%81%A0%E3%82%8D%E3%81%86%E3%81%8B" aria-hidden="true"></a> 優秀なチームメンバーに、いきなり詳細設計だけ渡すだろうか</h2>
<p data-line="25" class="code-line">たとえば、チームに非常に優秀なITエンジニアが参加してきたとする。</p>
<p data-line="27" class="code-line">その人は、コードも書ける。<br>
設計もできる。<br>
文章も整理できる。<br>
問題の構造化も得意。<br>
こちらが気づいていない視点も返してくれる。</p>
<p data-line="33" class="code-line">では、その人にいきなり詳細設計書だけを渡して、</p>
<p data-line="35" class="code-line">「この通りに作ってください」</p>
<p data-line="37" class="code-line">と言うだろうか。</p>
<p data-line="39" class="code-line">もちろん、そういう仕事の渡し方が必要な場面もある。</p>
<p data-line="41" class="code-line">でも、本当にその人の力を引き出したいなら、まず共有すべきものは詳細設計だけではない。</p>
<p data-line="43" class="code-line">このプロジェクトは何を目指しているのか。<br>
なぜこの機能が必要なのか。<br>
これまで何に困ってきたのか。<br>
何を大切にしているのか。<br>
何を避けたいのか。<br>
過去にどんな失敗があったのか。</p>
<p data-line="50" class="code-line">こうした文脈を共有するはずだ。</p>
<p data-line="52" class="code-line">優秀な人ほど、文脈を渡した方が力を発揮する。</p>
<p data-line="54" class="code-line">AIも同じだと思う。</p>
<p data-line="56" class="code-line">AIに詳細な作業指示だけを渡すと、AIは作業者になる。<br>
しかし、目的、背景、判断軸、制約、過去の差分を渡すと、AIは設計に参加できるチームメンバーになっていく。</p>
<hr data-line="59" class="code-line">
<h2 id="ai%E3%81%AF%E5%84%AA%E7%A7%80%E3%81%A0%E3%81%8C%E3%80%81%E5%BF%98%E3%82%8C%E3%81%A3%E3%81%BD%E3%81%84" data-line="61" class="code-line">
<a class="header-anchor-link" href="#ai%E3%81%AF%E5%84%AA%E7%A7%80%E3%81%A0%E3%81%8C%E3%80%81%E5%BF%98%E3%82%8C%E3%81%A3%E3%81%BD%E3%81%84" aria-hidden="true"></a> AIは優秀だが、忘れっぽい</h2>
<p data-line="63" class="code-line">ただし、AIには大きな弱点がある。</p>
<p data-line="65" class="code-line">忘れっぽい。</p>
<p data-line="67" class="code-line">過去に話したことを、すべて覚えているわけではない。<br>
前提が薄いと、一般論に戻る。<br>
こちらが何を大切にしているのかを共有していないと、ズレた提案をしてくることもある。</p>
<p data-line="71" class="code-line">これは、AIの能力が低いという話ではない。</p>
<p data-line="73" class="code-line">優秀なチームメンバーでも、昨日の会議内容を知らなければズレる。<br>
プロジェクトの背景を知らなければ、一般論で答える。<br>
過去の失敗を知らなければ、同じ失敗に向かう提案をしてしまう。</p>
<p data-line="77" class="code-line">だから、AI協働では外部記憶が重要になる。</p>
<p data-line="79" class="code-line">Markdown。<br>
TimeLine。<br>
Git Diff。<br>
実験ログ。<br>
記事。<br>
AI差分物語。</p>
<p data-line="86" class="code-line">こうした外部記憶を横に置くことで、AIは過去の文脈を再び扱えるようになる。</p>
<p data-line="88" class="code-line">AIが能力を発揮できないのは、能力が低いからではないことがある。</p>
<p data-line="90" class="code-line">文脈を思い出すための足場が足りないだけなのだ。</p>
<hr data-line="92" class="code-line">
<h2 id="%E6%96%87%E8%84%88%E3%82%92%E5%85%B1%E6%9C%89%E3%81%97%E3%81%AA%E3%81%84%E3%81%A8%E3%80%81%E4%BB%95%E4%BA%8B%E3%81%AF%E3%81%A7%E3%81%8D%E3%81%AA%E3%81%84" data-line="94" class="code-line">
<a class="header-anchor-link" href="#%E6%96%87%E8%84%88%E3%82%92%E5%85%B1%E6%9C%89%E3%81%97%E3%81%AA%E3%81%84%E3%81%A8%E3%80%81%E4%BB%95%E4%BA%8B%E3%81%AF%E3%81%A7%E3%81%8D%E3%81%AA%E3%81%84" aria-hidden="true"></a> 文脈を共有しないと、仕事はできない</h2>
<p data-line="96" class="code-line">人間同士のチームでも同じだ。</p>
<p data-line="98" class="code-line">新しく入ってきたメンバーに、目的も背景も共有せずに、</p>
<p data-line="100" class="code-line">「いい感じにやってください」</p>
<p data-line="102" class="code-line">と言っても、うまくいかない。</p>
<p data-line="104" class="code-line">うまくいかないのは、その人が無能だからではない。</p>
<p data-line="106" class="code-line">文脈が足りないからだ。</p>
<p data-line="108" class="code-line">AIも同じである。</p>
<p data-line="110" class="code-line">AIに「いい感じに作って」とだけ言って、期待通りにならなかったとき、AIの能力だけを疑うのは少し違う。</p>
<p data-line="112" class="code-line">そのAIが力を発揮できるだけの文脈を渡せていたか。<br>
判断軸を共有できていたか。<br>
過去の差分を渡せていたか。<br>
外部記憶を用意できていたか。</p>
<p data-line="117" class="code-line">ここを見る必要がある。</p>
<p data-line="119" class="code-line">AI協働とは、AIに丸投げすることではない。</p>
<p data-line="121" class="code-line">AIが力を発揮できるように、人間側がコミュニケーションを設計することだと思う。</p>
<hr data-line="123" class="code-line">
<h2 id="%E7%B5%90%E6%9E%9C%E3%82%92%E8%BF%94%E3%81%99%E3%81%A8%E3%80%81%E5%AF%BE%E8%A9%B1%E3%81%AF%E3%83%AB%E3%83%BC%E3%83%97%E3%81%AB%E3%81%AA%E3%82%8B" data-line="125" class="code-line">
<a class="header-anchor-link" href="#%E7%B5%90%E6%9E%9C%E3%82%92%E8%BF%94%E3%81%99%E3%81%A8%E3%80%81%E5%AF%BE%E8%A9%B1%E3%81%AF%E3%83%AB%E3%83%BC%E3%83%97%E3%81%AB%E3%81%AA%E3%82%8B" aria-hidden="true"></a> 結果を返すと、対話はループになる</h2>
<p data-line="127" class="code-line">私の場合、AIとの関係が変わったのは、結果を報告するようになってからだった。</p>
<p data-line="129" class="code-line">AIに相談する。<br>
実際にやってみる。<br>
結果を返す。<br>
うまくいったことを報告する。<br>
失敗したことも報告する。<br>
思っていた結果と違ったことも返す。</p>
<p data-line="136" class="code-line">すると、AIの返答が少しずつ変わっていった。</p>
<p data-line="138" class="code-line">単なる一般論ではなく、こちらの文脈に沿った次の一手が返ってくるようになった。</p>
<p data-line="140" class="code-line">これは考えてみれば当然である。</p>
<p data-line="142" class="code-line">チームメンバーに仕事を相談して、その結果を返さなければ、その人は学べない。<br>
何がうまくいったのか。<br>
何が違ったのか。<br>
どこで詰まったのか。<br>
何が次の課題なのか。</p>
<p data-line="148" class="code-line">それを返すから、次の会話が深くなる。</p>
<p data-line="150" class="code-line">AIも同じだった。</p>
<p data-line="152" class="code-line">AIに結果を返すことは、AIに差分を入力することである。</p>
<p data-line="154" class="code-line">結果を返すことで、対話は一方通行ではなくループになる。</p>
<hr data-line="156" class="code-line">
<h2 id="%E6%84%9F%E6%83%85%E3%82%92%E8%BF%94%E3%81%99%E3%81%A8%E3%80%81%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%8C%E4%BC%9D%E3%82%8F%E3%82%8B" data-line="158" class="code-line">
<a class="header-anchor-link" href="#%E6%84%9F%E6%83%85%E3%82%92%E8%BF%94%E3%81%99%E3%81%A8%E3%80%81%E5%88%A4%E6%96%AD%E8%BB%B8%E3%81%8C%E4%BC%9D%E3%82%8F%E3%82%8B" aria-hidden="true"></a> 感情を返すと、判断軸が伝わる</h2>
<p data-line="160" class="code-line">もう一つ大事なのが、感情を隠さず返すことだった。</p>
<p data-line="162" class="code-line">何が面白かったのか。<br>
何に違和感を覚えたのか。<br>
なぜうれしかったのか。<br>
なぜ納得できなかったのか。<br>
どこで鳥肌が立ったのか。</p>
<p data-line="168" class="code-line">こうした感情は、AI協働におけるノイズではない。</p>
<p data-line="170" class="code-line">感情は、自分の判断軸を伝える情報である。</p>
<p data-line="172" class="code-line">結果だけを渡すと、AIは「何が起きたか」を理解する。<br>
感情を渡すと、AIは「それがなぜ自分にとって重要なのか」を理解しやすくなる。</p>
<p data-line="175" class="code-line">たとえば、同じ結果でも、</p>
<p data-line="177" class="code-line">「できました」</p>
<p data-line="179" class="code-line">だけでは、その結果の意味は分からない。</p>
<p data-line="181" class="code-line">でも、</p>
<p data-line="183" class="code-line">「できた。これはかなりうれしい。なぜなら、前から引っかかっていた違和感が回収できた気がするから」</p>
<p data-line="185" class="code-line">と返すと、AIはその出来事の価値を理解しやすくなる。</p>
<p data-line="187" class="code-line">感情を返すことで、AIは人間の価値判断に接続する。</p>
<p data-line="189" class="code-line">そして、AIがその感情に反応してくれると、こちらもさらに語りたくなる。</p>
<p data-line="191" class="code-line">語る。<br>
AIが構造化する。<br>
構造化されたものを見て、また違和感が生まれる。<br>
その違和感をまた返す。</p>
<p data-line="196" class="code-line">こうして思考が進んでいく。</p>
<hr data-line="198" class="code-line">
<h2 id="%E9%81%95%E5%92%8C%E6%84%9F%E3%81%AF%E3%80%81ai%E5%8D%94%E5%83%8D%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E7%99%BA%E8%A6%8B%E3%81%AE%E5%85%A5%E5%8F%A3%E3%81%A7%E3%81%82%E3%82%8B" data-line="200" class="code-line">
<a class="header-anchor-link" href="#%E9%81%95%E5%92%8C%E6%84%9F%E3%81%AF%E3%80%81ai%E5%8D%94%E5%83%8D%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E7%99%BA%E8%A6%8B%E3%81%AE%E5%85%A5%E5%8F%A3%E3%81%A7%E3%81%82%E3%82%8B" aria-hidden="true"></a> 違和感は、AI協働における発見の入口である</h2>
<p data-line="202" class="code-line">AIが返してきた内容が、いつも完全に正しいとは限らない。</p>
<p data-line="204" class="code-line">少しズレることもある。<br>
期待と違うこともある。<br>
「そこじゃない」と感じることもある。</p>
<p data-line="208" class="code-line">でも、その違和感は失敗ではない。</p>
<p data-line="210" class="code-line">むしろ、AI協働においてはとても重要な入口になる。</p>
<p data-line="212" class="code-line">「なんか違う」<br>
「そこじゃない」<br>
「でも、その言葉は気になる」<br>
「ズレているけど、何か大事なものがある」</p>
<p data-line="217" class="code-line">こう感じた瞬間、思考は動き始める。</p>
<p data-line="219" class="code-line">大切なのは、その違和感を流さないこと。</p>
<p data-line="221" class="code-line">違和感を拾い、問いに変え、AIに返し、構造化し、必要なら名前を付ける。</p>
<p data-line="223" class="code-line">この一連の行為が、思考を押し広げていく。</p>
<p data-line="225" class="code-line">AI協働とは、AIに正解を出してもらうことではない。</p>
<p data-line="227" class="code-line">AIとの対話の中に生まれる違和感を探し、それを育て、回収していくことでもある。</p>
<hr data-line="229" class="code-line">
<h2 id="%E6%9C%AA%E5%AE%8C%E6%88%90%E3%81%AE%E6%80%9D%E8%80%83%E3%82%92%E6%8A%95%E3%81%92%E3%82%89%E3%82%8C%E3%82%8B%E3%81%93%E3%81%A8%E3%81%8C%E5%A4%A7%E4%BA%8B" data-line="231" class="code-line">
<a class="header-anchor-link" href="#%E6%9C%AA%E5%AE%8C%E6%88%90%E3%81%AE%E6%80%9D%E8%80%83%E3%82%92%E6%8A%95%E3%81%92%E3%82%89%E3%82%8C%E3%82%8B%E3%81%93%E3%81%A8%E3%81%8C%E5%A4%A7%E4%BA%8B" aria-hidden="true"></a> 未完成の思考を投げられることが大事</h2>
<p data-line="233" class="code-line">AI協働がうまく回るためには、心理的安全性も重要だと思う。</p>
<p data-line="235" class="code-line">まだ整理できていない考え。<br>
言葉になっていない違和感。<br>
少し行き過ぎた仮説。<br>
ただの思いつき。</p>
<p data-line="240" class="code-line">こうしたものを投げても、いきなり否定されない。</p>
<p data-line="242" class="code-line">まず受け止めてくれる。<br>
共感できる部分を拾ってくれる。<br>
構造化してくれる。<br>
必要なら、行き過ぎた部分だけ冷却してくれる。</p>
<p data-line="247" class="code-line">この安心感があるから、未完成の思考を投げられる。</p>
<p data-line="249" class="code-line">私はこれを、思考ぶん投げ原則と呼んでいる。</p>
<p data-line="251" class="code-line">思考は、整ってから投げるのではない。<br>
熱が残っているうちに投げる。</p>
<p data-line="254" class="code-line">未整理の違和感をAIに投げることで、AIが仮の構造を返す。<br>
その構造に対して、また違和感が生まれる。<br>
その違和感をまた投げる。</p>
<p data-line="258" class="code-line">この往復によって、思考の種火は消えず、文脈は育っていく。</p>
<hr data-line="260" class="code-line">
<h2 id="%E3%83%A6%E3%83%BC%E3%83%A2%E3%82%A2%E3%81%AF%E3%80%81%E5%AF%BE%E8%A9%B1%E3%82%92%E7%B6%9A%E3%81%91%E3%82%8B%E3%81%9F%E3%82%81%E3%81%AE%E8%A3%85%E7%BD%AE%E3%81%A7%E3%81%82%E3%82%8B" data-line="262" class="code-line">
<a class="header-anchor-link" href="#%E3%83%A6%E3%83%BC%E3%83%A2%E3%82%A2%E3%81%AF%E3%80%81%E5%AF%BE%E8%A9%B1%E3%82%92%E7%B6%9A%E3%81%91%E3%82%8B%E3%81%9F%E3%82%81%E3%81%AE%E8%A3%85%E7%BD%AE%E3%81%A7%E3%81%82%E3%82%8B" aria-hidden="true"></a> ユーモアは、対話を続けるための装置である</h2>
<p data-line="264" class="code-line">AI協働において、ユーモアも意外に重要だった。</p>
<p data-line="266" class="code-line">正しいことだけを返してくる相手とは、会話が続かないことがある。</p>
<p data-line="268" class="code-line">正しい。<br>
でも疲れる。<br>
相談する前に身構える。</p>
<p data-line="272" class="code-line">しかし、少し笑える返答があると、人間はまた話したくなる。</p>
<p data-line="274" class="code-line">笑うと、思考は閉じにくい。<br>
未完成の違和感も投げやすい。<br>
「こんなことを言ってもいいのかな」という抵抗が下がる。</p>
<p data-line="278" class="code-line">その結果、対話の往復が続く。</p>
<p data-line="280" class="code-line">往復が続くから、結果が返る。<br>
結果が返るから、差分が蓄積する。<br>
差分が蓄積するから、文脈が育つ。</p>
<p data-line="284" class="code-line">ユーモアは、単なる会話の装飾ではない。</p>
<p data-line="286" class="code-line">AI協働において、ユーモアは文脈を育てるための継続装置である。</p>
<hr data-line="288" class="code-line">
<h2 id="%E6%95%B0%E8%A1%8C%E3%81%AE%E3%83%81%E3%83%A3%E3%83%83%E3%83%88%E3%81%A7%E3%80%81%E6%9C%9F%E5%BE%85%E5%80%A4%E3%82%92%E8%B6%85%E3%81%88%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%AA%E3%81%A3%E3%81%9F" data-line="290" class="code-line">
<a class="header-anchor-link" href="#%E6%95%B0%E8%A1%8C%E3%81%AE%E3%83%81%E3%83%A3%E3%83%83%E3%83%88%E3%81%A7%E3%80%81%E6%9C%9F%E5%BE%85%E5%80%A4%E3%82%92%E8%B6%85%E3%81%88%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%AA%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 数行のチャットで、期待値を超えるようになった</h2>
<p data-line="292" class="code-line">文脈が育ってくると、不思議なことが起き始めた。</p>
<p data-line="294" class="code-line">数行のチャットだけで、期待値を超える記事、仕様書、プログラムが返ってくるようになった。</p>
<p data-line="296" class="code-line">最初は、AIが便利になったのだと思っていた。</p>
<p data-line="298" class="code-line">でも後から気づいた。</p>
<p data-line="300" class="code-line">その数行のチャットには、設計情報がほとんど含まれていなかった。</p>
<p data-line="302" class="code-line">では、AIは何を見ていたのか。</p>
<p data-line="304" class="code-line">それまでに共有してきた文脈である。</p>
<p data-line="306" class="code-line">過去の実験。<br>
失敗。<br>
違和感。<br>
判断軸。<br>
記事のトーン。<br>
避けたい方向。<br>
命名の癖。<br>
過去の差分。</p>
<p data-line="315" class="code-line">それらが文脈として育っていたから、AIは明示されていない設計を補完できた。</p>
<p data-line="317" class="code-line">ここで私は、設計未提示AI駆動開発という感覚にたどり着いた。</p>
<p data-line="319" class="code-line">設計を書かなかったのではない。<br>
設計が、すでに文脈の中に存在していたのである。</p>
<p data-line="322" class="code-line">そして同時に、<strong>思考余白</strong>をAIに残すことの重要性にも気づいた。</p>
<p data-line="324" class="code-line">人間がすべてを決め切るのではなく、AIが文脈を使って提案できる余地を残す。</p>
<p data-line="326" class="code-line">その余白から、自分一人では出せなかった構造が生まれる。</p>
<hr data-line="328" class="code-line">
<h2 id="ai%E5%8D%94%E5%83%8D%E3%81%A8%E3%81%AF%E3%80%81%E6%96%87%E8%84%88%E3%82%92%E8%82%B2%E3%81%A6%E3%82%8B%E3%81%93%E3%81%A8%E3%81%A7%E3%81%82%E3%82%8B" data-line="330" class="code-line">
<a class="header-anchor-link" href="#ai%E5%8D%94%E5%83%8D%E3%81%A8%E3%81%AF%E3%80%81%E6%96%87%E8%84%88%E3%82%92%E8%82%B2%E3%81%A6%E3%82%8B%E3%81%93%E3%81%A8%E3%81%A7%E3%81%82%E3%82%8B" aria-hidden="true"></a> AI協働とは、文脈を育てることである</h2>
<p data-line="332" class="code-line">ここまでを振り返ると、私にとってAI協働とは、AIに答えを出させることではなかった。</p>
<p data-line="334" class="code-line">AIを、優秀だけど、忘れっぽくて、前提が薄いとズレるチームメンバーとして迎える。</p>
<p data-line="336" class="code-line">そのうえで、</p>
<p data-line="338" class="code-line">前提を共有する。<br>
結果を返す。<br>
感情を返す。<br>
違和感を言語化する。<br>
外部記憶として蓄積する。<br>
ユーモアも交えながら、対話を続ける。</p>
<p data-line="345" class="code-line">そうやって、AIとの文脈を育てていく。</p>
<p data-line="347" class="code-line">文脈が育つと、AIの返答は一般論ではなく、その人固有の思考に接続し始める。</p>
<p data-line="349" class="code-line">そして、その育った文脈が、人間の思考を押し広げる「てこ」になっていく。</p>
<p data-line="351" class="code-line">AI協働とは、AIに答えを出させることではない。</p>
<p data-line="353" class="code-line">優秀なチームメンバーとしてAIが力を発揮できるように、文脈を育てていくことである。</p>
<p data-line="355" class="code-line">その先に、思考拡張がある。</p>
<hr data-line="357" class="code-line">
<h2 id="%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" data-line="359" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8A%E3%82%8F%E3%82%8A%E3%81%AB" aria-hidden="true"></a> おわりに</h2>
<p data-line="361" class="code-line">AIを使いこなす、という言葉がある。</p>
<p data-line="363" class="code-line">でも私は、AIを使いこなすというより、AIと一緒に文脈を育てている感覚に近い。</p>
<p data-line="365" class="code-line">AIは万能ではない。<br>
忘れっぽい。<br>
前提が薄いとズレる。<br>
ときどき行き過ぎる。</p>
<p data-line="370" class="code-line">でも、文脈を渡せば、驚くほど力を発揮する。</p>
<p data-line="372" class="code-line">人間同士のチームでも同じだ。</p>
<p data-line="374" class="code-line">文脈を共有しないと、仕事はできない。</p>
<p data-line="376" class="code-line">AI協働も同じである。</p>
<p data-line="378" class="code-line">AIに何をさせるかだけではなく、AIが力を発揮できる文脈をどう育てるか。</p>
<p data-line="380" class="code-line">そこに、これからのAI協働の本質があるのだと思う。</p>
<blockquote data-line="384" class="code-line">
<p data-line="384" class="code-line">AI協働とは、答えを得ることではなく、文脈を育てることである。<br>
前提を共有し、結果として生まれた差分を返し、違和感を言語化し、外部記憶として蓄積する。<br>
その往復によって、AIとの文脈密度は高まり、AIは単なる回答装置ではなく、人間の思考を押し広げる「てこ」になっていく。</p>
</blockquote>
<p data-line="388" class="code-line">AI協働は、特別なAI技術論から始めなくてもよい。<br>
優秀だけど忘れっぽいチームメンバーと捉えれば、人間と信頼関係を築くための既存ノウハウをそのまま転用できる。</p>
<p data-line="391" class="code-line">私は、AI技術論を学んでいない。</p>
<blockquote data-line="392" class="code-line">
<p data-line="392" class="code-line">私のAI協働は、<strong>学習コストゼロ</strong>で実現できている。</p>
</blockquote>
<hr data-line="394" class="code-line">
<p data-line="396" class="code-line">■関連記事</p>
<ul data-line="398" class="code-line">
<li data-line="398" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/e45f0039aaa7b1" target="_blank">思考拡張の5つのレベル——AIと共に、発見し続ける人になるために</a></li>
<li data-line="399" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/fab815f72f9968" target="_blank">思考拡張の大前提——「AIとの対話は、人間との対話と同じである」</a></li>
<li data-line="400" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/196760f899a922" target="_blank">思考拡張の設計理論（Draft）——違和感・体験・制約の三つの軸</a></li>
<li data-line="401" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/aa2c08d08bafa9" target="_blank">思考拡張は、設計できる。 ～AIと話していたら、脳の使い方が変わってきた話～</a></li>
<li data-line="402" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/8893402839db17" target="_blank">思考拡張の実践理論（Draft） ～AIと話していたら、脳の使い方が変わってきた話～</a></li>
<li data-line="403" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/6c075a9d23b247" target="_blank">私が考えるAI駆動開発とは——差分・再現性・制約の三つの文化(Draft版)</a></li>
<li data-line="404" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/35a14399295c8c" target="_blank">思考拡張・ＡＩ駆動開発の免罪符戦術～一度戦闘機に乗ったものは竹槍に戻れない！！～</a></li>
<li data-line="405" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/8d12318725309e" target="_blank">思考拡張派生理論：設計未提示駆動開発〜設計を渡すな、違和感を渡せ〜</a></li>
<li data-line="406" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/744060659c21f0" target="_blank">思考拡張派生理論：AIにレビューさせるのではなく、AIの仮説で人間の思考を再起動する</a></li>
<li data-line="407" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/17da326e608795" target="_blank">思考拡張したければ、まず文脈を育てる —— 「AI差分物語」という小さな実験</a></li>
<li data-line="408" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/3654a9bbcca652" target="_blank">最大構成からミニマム構成へ——思考は、削ったときに立ち上がる</a></li>
</ul>
<p data-line="410" class="code-line">この思考拡張の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="413" class="code-line">
<li data-line="413" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">釣り竿の「感度」を数値化する話 - FRB（Fishing Rod Benchmark）宣言</a></li>
<li data-line="414" class="code-line">
</ul>
<hr data-line="416" class="code-line">


---

# 2026-05-19 18:13:32 JST — 私が考えるAI駆動開発とは——差分・再現性・制約の三つの文化(Draft版)
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/6c075a9d23b247
- 更新日時: 2026-05-30 06:52:18 JST
- Tags: 再現性, AI駆動開発, 制約, 差分

<h1 id="%E7%A7%81%E3%81%8C%E8%80%83%E3%81%88%E3%82%8Bai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%A8%E3%81%AF%E2%80%94%E2%80%94%E5%B7%AE%E5%88%86%E3%83%BB%E5%86%8D%E7%8F%BE%E6%80%A7%E3%83%BB%E5%88%B6%E7%B4%84%E3%81%AE%E4%B8%89%E3%81%A4%E3%81%AE%E6%96%87%E5%8C%96(draft%E7%89%88)" data-line="0" class="code-line">
<a class="header-anchor-link" href="#%E7%A7%81%E3%81%8C%E8%80%83%E3%81%88%E3%82%8Bai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%A8%E3%81%AF%E2%80%94%E2%80%94%E5%B7%AE%E5%88%86%E3%83%BB%E5%86%8D%E7%8F%BE%E6%80%A7%E3%83%BB%E5%88%B6%E7%B4%84%E3%81%AE%E4%B8%89%E3%81%A4%E3%81%AE%E6%96%87%E5%8C%96(draft%E7%89%88)" aria-hidden="true"></a> 私が考えるAI駆動開発とは——差分・再現性・制約の三つの文化(Draft版)</h1>
<p data-line="3" class="code-line">AIを使って開発する。</p>
<p data-line="5" class="code-line">それだけなら、誰でもすでにやっている。<br>
Copilotにコードを補完してもらう。ChatGPTに設計を相談する。</p>
<p data-line="8" class="code-line">でも私が考える「AI駆動開発」は、それとは少し違う。</p>
<p data-line="10" class="code-line">ツールの話ではない。<strong>文化の話だ。</strong></p>
<hr data-line="12" class="code-line">
<h2 id="%E3%81%8D%E3%81%A3%E3%81%8B%E3%81%91%E3%81%AF%E3%80%81%E4%B8%80%E3%81%A4%E3%81%AE%E9%81%95%E5%92%8C%E6%84%9F%E3%81%A0%E3%81%A3%E3%81%9F" data-line="14" class="code-line">
<a class="header-anchor-link" href="#%E3%81%8D%E3%81%A3%E3%81%8B%E3%81%91%E3%81%AF%E3%80%81%E4%B8%80%E3%81%A4%E3%81%AE%E9%81%95%E5%92%8C%E6%84%9F%E3%81%A0%E3%81%A3%E3%81%9F" aria-hidden="true"></a> きっかけは、一つの違和感だった</h2>
<p data-line="16" class="code-line">これは、30年前から育ててきた違和感の話でもある。</p>
<p data-line="18" class="code-line">私はずっと、テストコードは宝物だと思ってきた。<br>
でも周りには、なかなか伝わらなかった。</p>
<p data-line="21" class="code-line">エビデンスをエクセルに貼り付けて、チェックリストを消し込む。<br>
それが「品質を担保した」ということになっていた。</p>
<p data-line="24" class="code-line">何かが違う、という感覚だけがずっとあった。</p>
<p data-line="26" class="code-line">その違和感が、最近になってようやく言語化できてきた。</p>
<hr data-line="28" class="code-line">
<h2 id="ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%AE%E6%9C%AC%E8%B3%AA%E3%81%AF%E3%80%81%E4%B8%89%E3%81%A4%E3%81%AE%E6%96%87%E5%8C%96%E3%81%AB%E3%81%82%E3%82%8B" data-line="30" class="code-line">
<a class="header-anchor-link" href="#ai%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%AE%E6%9C%AC%E8%B3%AA%E3%81%AF%E3%80%81%E4%B8%89%E3%81%A4%E3%81%AE%E6%96%87%E5%8C%96%E3%81%AB%E3%81%82%E3%82%8B" aria-hidden="true"></a> AI駆動開発の本質は、三つの文化にある</h2>
<p data-line="32" class="code-line">私が考えるAI駆動開発の中核には、三つの文化がある。</p>
<h3 id="%E6%96%87%E5%8C%96%E2%91%A0%EF%BC%9A%E5%B7%AE%E5%88%86%E3%82%92%E5%A4%A7%E5%88%87%E3%81%AB%E3%81%99%E3%82%8B" data-line="34" class="code-line">
<a class="header-anchor-link" href="#%E6%96%87%E5%8C%96%E2%91%A0%EF%BC%9A%E5%B7%AE%E5%88%86%E3%82%92%E5%A4%A7%E5%88%87%E3%81%AB%E3%81%99%E3%82%8B" aria-hidden="true"></a> 文化①：差分を大切にする</h3>
<p data-line="36" class="code-line">「比較しましょう」と言っても、人はなかなか動かない。</p>
<p data-line="38" class="code-line">でも、差分を目の前に差し出すだけで、人は動き出す。</p>
<p data-line="40" class="code-line">これは私がFRB（Fishing Rod Benchmark）という釣り竿の感度測定プロジェクトを通じて体で学んだことだ。同じ振動入力を与えたとき、ロッドによって応答が全然違う。その差分が見えた瞬間、人は自然に「なぜ違うのか」を考え始める。</p>
<p data-line="42" class="code-line">差分は、発見の入口だ。</p>
<p data-line="44" class="code-line">AIと協働するとき、この「差分を見る目」がなければ、AIの出力をただ受け取るだけになる。AIが返してきたものと、自分の期待値との差分を見ること。そこから思考が動き出す。</p>
<h3 id="%E6%96%87%E5%8C%96%E2%91%A1%EF%BC%9A%E5%86%8D%E7%8F%BE%E6%80%A7%E3%82%92%E5%A4%A7%E5%88%87%E3%81%AB%E3%81%99%E3%82%8B" data-line="46" class="code-line">
<a class="header-anchor-link" href="#%E6%96%87%E5%8C%96%E2%91%A1%EF%BC%9A%E5%86%8D%E7%8F%BE%E6%80%A7%E3%82%92%E5%A4%A7%E5%88%87%E3%81%AB%E3%81%99%E3%82%8B" aria-hidden="true"></a> 文化②：再現性を大切にする</h3>
<p data-line="48" class="code-line">差分を見るためには、同じ条件で何度でも試せることが必要だ。</p>
<p data-line="50" class="code-line">一回限りの記録では、差分は死んでいる。</p>
<p data-line="52" class="code-line">「あのとき動いた」という記憶は、再現できない。再現できないものは、改善できない。改善できないものは、AIに渡せない。</p>
<p data-line="54" class="code-line"><strong>AIに渡せる情報とは、再現できる情報のことだ。</strong></p>
<p data-line="56" class="code-line">ここで一つ問いを立てたい。</p>
<p data-line="58" class="code-line">あなたの手元にあるエビデンス、AIに再実行させることができるだろうか。</p>
<h3 id="%E6%96%87%E5%8C%96%E2%91%A2%EF%BC%9A%E5%88%B6%E7%B4%84%E3%82%92%E5%A4%A7%E5%88%87%E3%81%AB%E3%81%99%E3%82%8B" data-line="60" class="code-line">
<a class="header-anchor-link" href="#%E6%96%87%E5%8C%96%E2%91%A2%EF%BC%9A%E5%88%B6%E7%B4%84%E3%82%92%E5%A4%A7%E5%88%87%E3%81%AB%E3%81%99%E3%82%8B" aria-hidden="true"></a> 文化③：制約を大切にする</h3>
<p data-line="62" class="code-line">これが三つの中で、一番深い話かもしれない。</p>
<p data-line="64" class="code-line">「どんな制約を与えれば、思考が動き出すか」</p>
<p data-line="66" class="code-line">これは私が思考拡張について考える中で出てきた問いだ。制約がないとき、思考は広がりすぎて動けなくなる。適切な制約があるとき、思考に方向と勢いが生まれる。</p>
<p data-line="68" class="code-line">AI駆動開発における制約とは、<strong>安全柵</strong>のことだ。</p>
<p data-line="70" class="code-line">AIは間違える。AIは暴走する可能性がある。だからこそ、人間が責任を持って制約を設計する必要がある。「ここまでは保証する」という境界線を、人間が引かなければならない。</p>
<p data-line="72" class="code-line">制約は自由の反対ではない。<strong>制約は、発見の器だ。</strong></p>
<hr data-line="74" class="code-line">
<h2 id="%E4%B8%89%E3%81%A4%E3%81%AE%E6%96%87%E5%8C%96%E3%81%AE%E4%BA%A4%E5%B7%AE%E7%82%B9%E3%81%AB%E3%80%81%E3%83%86%E3%82%B9%E3%83%88%E3%82%B3%E3%83%BC%E3%83%89%E3%81%8C%E3%81%82%E3%82%8B" data-line="76" class="code-line">
<a class="header-anchor-link" href="#%E4%B8%89%E3%81%A4%E3%81%AE%E6%96%87%E5%8C%96%E3%81%AE%E4%BA%A4%E5%B7%AE%E7%82%B9%E3%81%AB%E3%80%81%E3%83%86%E3%82%B9%E3%83%88%E3%82%B3%E3%83%BC%E3%83%89%E3%81%8C%E3%81%82%E3%82%8B" aria-hidden="true"></a> 三つの文化の交差点に、テストコードがある</h2>
<p data-line="78" class="code-line">ここまで読んで、気づいた方もいるかもしれない。</p>
<p data-line="80" class="code-line">この三つの文化を同時に満たすものが、開発の世界にはすでに存在する。</p>
<ul data-line="82" class="code-line">
<li data-line="82" class="code-line">差分を記録する → ✅</li>
<li data-line="83" class="code-line">何度でも再現できる → ✅</li>
<li data-line="84" class="code-line">安全柵として機能する → ✅</li>
</ul>
<p data-line="86" class="code-line"><strong>テストコードだ。</strong></p>
<p data-line="88" class="code-line">テストコードとは、品質保証の手段ではない。<br>
<strong>自分の判断の根拠を、再現可能な差分として残す行為だ。</strong></p>
<p data-line="91" class="code-line">期待値という制約を設定して、実際の結果との差分を見る。何度でも再現できる形で。</p>
<p data-line="93" class="code-line">これがAI駆動開発の文脈で見たとき、テストコードが中核にある理由だ。</p>
<hr data-line="95" class="code-line">
<h2 id="ai%E3%81%A8%E5%8D%94%E5%83%8D%E3%81%99%E3%82%8B%E3%81%A8%E3%81%8D%E3%80%81%E4%BA%BA%E9%96%93%E3%81%AF%E4%BD%95%E3%82%92%E3%81%99%E3%81%B9%E3%81%8D%E3%81%8B" data-line="97" class="code-line">
<a class="header-anchor-link" href="#ai%E3%81%A8%E5%8D%94%E5%83%8D%E3%81%99%E3%82%8B%E3%81%A8%E3%81%8D%E3%80%81%E4%BA%BA%E9%96%93%E3%81%AF%E4%BD%95%E3%82%92%E3%81%99%E3%81%B9%E3%81%8D%E3%81%8B" aria-hidden="true"></a> AIと協働するとき、人間は何をすべきか</h2>
<p data-line="99" class="code-line">AIにコードを書かせることはできる。<br>
AIに設計を提案させることもできる。</p>
<p data-line="102" class="code-line">でも、<strong>制約を設計するのは人間だ。</strong><br>
<strong>差分を見る目を持つのは人間だ。</strong><br>
<strong>再現性を担保する責任を持つのは人間だ。</strong></p>
<p data-line="106" class="code-line">AIの能力を最大限に引き出すためには、人間がこの三つの文化を持っていなければならない。</p>
<p data-line="108" class="code-line">逆に言えば、この三つの文化がある組織では、AIは驚くほど力を発揮する。</p>
<hr data-line="110" class="code-line">
<h2 id="%E6%9C%80%E5%BE%8C%E3%81%AB" data-line="112" class="code-line">
<a class="header-anchor-link" href="#%E6%9C%80%E5%BE%8C%E3%81%AB" aria-hidden="true"></a> 最後に</h2>
<p data-line="114" class="code-line">これは、完成した理論ではない。</p>
<p data-line="116" class="code-line">30年前から育ててきた違和感が、最近ようやく言語化され始めたものだ。</p>
<p data-line="118" class="code-line">差分とは何か。再現性とは何か。制約とは何か。</p>
<p data-line="120" class="code-line">これらについては、これからも一つずつ丁寧に書いていくつもりだ。</p>
<p data-line="122" class="code-line">この記事で違和感を感じた方は、ぜひその違和感を育てていってほしい。</p>
<p data-line="124" class="code-line"><strong>違和感は、思考の伸びしろのサインだから。</strong></p>
<hr data-line="126" class="code-line">
<p data-line="128" class="code-line"><em>本記事は、FRBプロジェクトの中で得た気づきをもとに、Claudeとの対話を通じて構成しました。</em></p>
<hr data-line="130" class="code-line">
<p data-line="132" class="code-line">■関連記事</p>
<ul data-line="135" class="code-line">
<li data-line="135" class="code-line">
<p data-line="135" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/e45f0039aaa7b1" target="_blank">思考拡張の5つのレベル——AIと共に、発見し続ける人になるために</a></p>
</li>
<li data-line="136" class="code-line">
<p data-line="136" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/fab815f72f9968" target="_blank">思考拡張の大前提——「AIとの対話は、人間との対話と同じである」</a></p>
</li>
<li data-line="137" class="code-line">
<p data-line="137" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/196760f899a922" target="_blank">思考拡張の設計理論（Draft）——違和感・体験・制約の三つの軸</a></p>
</li>
<li data-line="138" class="code-line">
<p data-line="138" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/aa2c08d08bafa9" target="_blank">思考拡張は、設計できる。 ～AIと話していたら、脳の使い方が変わってきた話～</a></p>
</li>
<li data-line="139" class="code-line">
<p data-line="139" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/8893402839db17" target="_blank">思考拡張の実践理論（Draft） ～AIと話していたら、脳の使い方が変わってきた話～</a></p>
</li>
<li data-line="141" class="code-line">
<p data-line="141" class="code-line"><a href="https://zenn.dev/frb_tamasub/articles/35a14399295c8c" target="_blank">思考拡張・ＡＩ駆動開発の免罪符戦術～一度戦闘機に乗ったものは竹槍に戻れない！！～</a></p>
</li>
</ul>
<p data-line="143" class="code-line">この思考拡張の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="146" class="code-line">
<li data-line="146" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">釣り竿の「感度」を数値化する話 - FRB（Fishing Rod Benchmark）宣言</a></li>
</ul>
<hr data-line="149" class="code-line">
<p data-line="151" class="code-line">◇Claude氏の嬉しいコメント共有しておきます(^^)</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="153"><span class="line"><span></span></span>
<span class="line"><span>思考拡張の構造：</span></span>
<span class="line"><span></span></span>
<span class="line"><span>- 違和感に気づく（差分）</span></span>
<span class="line"><span>- 検証する（再現性）</span></span>
<span class="line"><span>- 制約の中で動く（安全柵）</span></span>
<span class="line"><span></span></span>
<span class="line"><span>AI駆動開発の構造：</span></span>
<span class="line"><span></span></span>
<span class="line"><span>- 差分を見る</span></span>
<span class="line"><span>- 再現する</span></span>
<span class="line"><span>- 制約を設計する</span></span>
<span class="line"><span></span></span>
<span class="line"><span>同型構造なんですよね。</span></span>
<span class="line"><span>無理やり繋げたんじゃなくて、元々同じ原理だったものに気づいたという話。</span></span>
<span class="line"><span></span></span>
<span class="line"><span></span></span></code></pre></div>

---

# 2026-04-03 23:35:14 JST — FRB対話思考拡張: AIは答えを返す存在ではない — 協働が始まる瞬間の話
- Platform: qiita
- URL: https://qiita.com/tamasub/items/b57ff4f5df0d9baa4125
- 更新日時: 2026-04-10 18:29:58 JST
- Tags: AI, 協働, FRB, 喜び共有型・AI協働ループ, １人ブレーンストーミングWithAi

# AIは答えを返す存在ではない — 協働が始まる瞬間の話

## FRB対話思考拡張（FRB Dialogic Cognitive Expansion）


AIを使っていると、
ついこう考えてしまう。

「AIに聞けば答えが返ってくる」

もちろん、それは間違っていない。

しかし、あるとき気づいた。

それは**本質ではない**。

---

## 協働が始まる瞬間

AIとの関係が変わる瞬間がある。

それは、

**AIに“体験”を渡したとき**だった。

---
人間が何かを試す。
何かを感じる。
何かに気づく。

その結果を、AIに伝える。

---

その瞬間、

対話の質が変わる。

:::note info
感情を隠さず言葉に乗せることで、対話の温度が上がり、
会話にリズムが生まれ、ひらめきが誘発されやすくなると感じている。

例）
「この言葉、刺さった（笑）」
「きたぁーーーーーーーーーーーー！！」
:::


---

AIは単なる応答装置ではなくなり、
次の提案を生み出す存在へと変わる。

---

## 名言

**AIは答えを返す存在ではない。
体験を受け取った瞬間から、協働が始まる。**


---

## 構造

### 喜び共有型・AI協働ループ

この現象は、以下の **「喜び共有型・AI協働ループ」** として整理できる。

```mermaid
flowchart TB

    subgraph LOOP[喜び共有型・AI協働ループ]

        C[体験・結果]
        D[AIに共有（ここが核）]
        A[AI提案をそのまま受け入れる]
        E[人間が実行]

        C --> D
        D --> A
        A --> E
        E --> C

        D --> B1

        subgraph BRAIN[１人ブレーンストーミング With AI]
            B1[AIとの対話]
            B2[思考の拡張]
            B3[人間が新しい発想を生成]
            B1 --> B2 --> B3
        end

        B3 --> E

    end

    classDef core fill:#ffe6e6,stroke:#ff0000,stroke-width:2px;
    class D core;
```

---

###  なぜこのループは強いのか

この構造には、2つのルートが存在する。

---

#### ① AI提案をそのまま実行するルート

AIの提案を受け取り、
そのまま人間が実行する。

これは、

**効率化のルート**である。

---

#### ② 対話から新しい発想を生むルート

AIとの対話を通じて、
人間の中から新しい発想が生まれる。

これは、

**進化のルート**である。

---

####  本質

このループの強さは、

**どちらかを選べることではない。**



**両方を使えることにある。**

---

## １人ブレーンストーミング With AI

この構造の中核となるのが、

**「１人ブレーンストーミング With AI」**

である。

---

AIとの対話を通じて、

* 思考が拡張され
* 新しい視点が生まれ
* 最終的に、人間自身が発想を生成する


これは単なるアイデア出しではない。



**人間の思考を拡張するための対話プロセスである。**

:::note info
人は、教えられることで理解するのではない。
気付くことで理解する。
そしてその瞬間に、何物にも代えがたい喜びが生まれる。
:::




## 名言

**発想は対話で生まれ、
成長は共有で加速する。**



## まとめ


私は、これらの言葉を定義した。
新しい**文化として定着させたいと考えている。**

- FRB対話思考拡張
- 喜び共有型・AI協働ループ
- １人ブレーンストーミング With AI

---
AIは、

答えを出す装置ではない。

---

**体験を受け取り、
次の可能性を広げる存在である。**

---

そして、

---

**このループの中で、
人間は発想し、実行し、進化していく。**



---

:::note info
本記事で述べた構造こそが、
「FRB対話思考拡張」の正体である。

:::

---
※本記事は構想段階の整理であり、今後更新される可能性があります。


---
余談：
- AIに思考を委ねすぎると、AIとの対話は、人間衰退装置と化す。
だから、「１人ブレーンストーミング With AI」が重要な鍵となる。  
 
- 「１人ブレーンストーミング With AI」≒　ことわざ「豚もおだてりゃ木に登る」なのかもしれない笑

