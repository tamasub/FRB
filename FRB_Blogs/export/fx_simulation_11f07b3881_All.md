<!-- FRB_Blogs generated; category=fx_simulation -->

# fx_simulation — 記事一覧

記事数: 2


---

# 2026-07-24 21:59:19 JST — AI駆動開発研究日誌 #9 — FXシミュレーターの失敗が、楽しすぎる
- Platform: zenn
- URL: https://zenn.dev/frb_tamasub/articles/ai-driven-development-diary-09-fx-simulator
- 更新日時: 2026-07-24 22:05:50 JST
- Tags: AI, JSON, FX, testing, thought

<aside class="msg message"><span class="msg-symbol">!</span><div class="msg-content">
<p data-line="1" class="code-line">この記事は、過去の自分の判断をシミュレーター上で再現し、差分から思考を広げていく研究記録です。</p>
<p data-line="3" class="code-line">売買手法の推奨ではありません。<br>
記事執筆時点で、FXシミュレーターは本番運用していません。</p>
</div></aside>
<h3 id="%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" data-line="7" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB" aria-hidden="true"></a> はじめに</h3>
<p data-line="9" class="code-line">私は、この地点でEntryすると思っていた。</p>
<p data-line="11" class="code-line">しかし、StudioくんはEntryしなかった。</p>
<p data-line="13" class="code-line">バグか。</p>
<p data-line="15" class="code-line">ルールの実装漏れか。</p>
<p data-line="17" class="code-line">それとも、私が昔見ていたものを、今の私が正しく言語化できていないのか。</p>
<p data-line="19" class="code-line">普通なら、困る場面である。</p>
<p data-line="21" class="code-line">想定どおりに動いていない。</p>
<p data-line="23" class="code-line">テストで言えば、赤である。</p>
<p data-line="25" class="code-line">ところが私は、少し喜んでいた。</p>
<blockquote data-line="27" class="code-line">
<p data-line="27" class="code-line"><strong>何故ズレたぁーーーー？？？</strong></p>
</blockquote>
<p data-line="29" class="code-line">とっておきの思考が、勝手に立ち上がったからだ。</p>
<p data-line="31" class="code-line">ここでいう失敗は、実際の売買損失ではない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="33"><span class="line"><span>Expected</span></span>
<span class="line"><span>ここでEntryする</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Actual</span></span>
<span class="line"><span>StudioくんはEntryしない</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Diff</span></span>
<span class="line"><span>なぜ？</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="44" class="code-line">この小さな差分を見つけるたびに、次の仮説が生まれる。</p>
<p data-line="46" class="code-line">Entry条件が違うのか。</p>
<p data-line="48" class="code-line">Gateは成立しているが、Triggerが遅いのか。</p>
<p data-line="50" class="code-line">採用したAnchorが、すでに失効しているのか。</p>
<p data-line="52" class="code-line">NORMALとExpansionのルールが混ざっているのか。</p>
<p data-line="54" class="code-line">一つ確認すると、また一つ細かく見える。</p>
<p data-line="56" class="code-line">そして、その探索がとにかく楽しい。</p>
<p data-line="58" class="code-line">今回は、FXシミュレーターを作っていたら、</p>
<blockquote data-line="60" class="code-line">
<p data-line="60" class="code-line"><strong>小さな失敗は、人間の思考を止めるどころか、世界の解像度を上げる</strong></p>
</blockquote>
<p data-line="62" class="code-line">という話へ進んでしまった研究日誌である。</p>
<hr data-line="64" class="code-line">
<h3 id="%E3%81%9D%E3%82%82%E3%81%9D%E3%82%82%E3%80%81%E3%81%AA%E3%81%9Cstudio%E3%81%8F%E3%82%93%E3%81%A7fx%E3%82%92%E3%82%84%E3%81%A3%E3%81%A6%E3%81%84%E3%82%8B%E3%81%AE%E3%81%8B" data-line="66" class="code-line">
<a class="header-anchor-link" href="#%E3%81%9D%E3%82%82%E3%81%9D%E3%82%82%E3%80%81%E3%81%AA%E3%81%9Cstudio%E3%81%8F%E3%82%93%E3%81%A7fx%E3%82%92%E3%82%84%E3%81%A3%E3%81%A6%E3%81%84%E3%82%8B%E3%81%AE%E3%81%8B" aria-hidden="true"></a> そもそも、なぜStudioくんでFXをやっているのか</h3>
<p data-line="68" class="code-line">Studioくんは、JSONが大好物である。</p>
<p data-line="70" class="code-line">画面定義もJSON。</p>
<p data-line="72" class="code-line">インシデントもJSON。</p>
<p data-line="74" class="code-line">制約も判断軸もJSON。</p>
<p data-line="76" class="code-line">テスト結果も、実行TraceもJSON。</p>
<p data-line="78" class="code-line">JSONを渡すと、とりあえずGridに並べて、検索して、比較して、別画面で開きたがる。</p>
<p data-line="80" class="code-line">そういう生き物である。</p>
<p data-line="82" class="code-line">Studioくんは、最初はJSON Editorとして生まれた。</p>
<p data-line="84" class="code-line">しかし、少しずつViewDefを食べ、Markdownを食べ、Diffを食べ、Expectedを食べ、インシデントまで食べ始めた。</p>
<p data-line="86" class="code-line">現在は、単なるJSON Editorというより、</p>
<blockquote data-line="88" class="code-line">
<p data-line="88" class="code-line"><strong>JSONを人間が認識可能な体験へ変換するためのプラットフォーム</strong></p>
</blockquote>
<p data-line="90" class="code-line">に近づきつつある。</p>
<p data-line="92" class="code-line">そんなStudioくんには、オーバーレイと呼んでいるプラグイン機能がある。</p>
<p data-line="94" class="code-line">Studioくん本体には、JSONを表示・編集・検索・比較するための共通機能を置く。</p>
<p data-line="96" class="code-line">その上に、特定分野の機能を重ねる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="98"><span class="line"><span>Studioくん本体</span></span>
<span class="line"><span>  ├─ JSON読込</span></span>
<span class="line"><span>  ├─ ViewDef</span></span>
<span class="line"><span>  ├─ Grid / Editor</span></span>
<span class="line"><span>  ├─ Search / Diff</span></span>
<span class="line"><span>  └─ Action</span></span>
<span class="line"><span></span></span>
<span class="line"><span>Overlay</span></span>
<span class="line"><span>  ├─ 特定分野の画面</span></span>
<span class="line"><span>  ├─ 特定分野の判断ロジック</span></span>
<span class="line"><span>  └─ 特定分野の体験</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="112" class="code-line">FXシミュレーターは、このオーバーレイ開発のサンプルとして始めた。</p>
<hr data-line="114" class="code-line">
<p data-line="115" class="code-line"><img src="https://static.zenn.studio/user-upload/deployed-images/b05071874eda2d82a84b6a9c.png?sha=953e62a2c0234bd9338c2597d8b66318ebbb3f62" alt="alt text" class="md-img" loading="lazy"><br>
<img src="https://static.zenn.studio/user-upload/deployed-images/a274bf43d7696dc62259b807.png?sha=2d74c35dcbfeca50479d5fb41393c4314bd9b091" alt="alt text" class="md-img" loading="lazy"></p>
<hr data-line="118" class="code-line">
<p data-line="120" class="code-line">将来、世界のどこかにいる勇者が、</p>
<ul data-line="122" class="code-line">
<li data-line="122" class="code-line">会計学習オーバーレイ</li>
<li data-line="123" class="code-line">音楽分析オーバーレイ</li>
<li data-line="124" class="code-line">生物観察オーバーレイ</li>
<li data-line="125" class="code-line">研究データ探索オーバーレイ</li>
<li data-line="126" class="code-line">正体不明の個人研究オーバーレイ</li>
</ul>
<p data-line="128" class="code-line">などを作りたくなったとき、参考にできる実物を残しておきたかった。</p>
<p data-line="130" class="code-line">FXには、時系列がある。</p>
<p data-line="132" class="code-line">状態遷移がある。</p>
<p data-line="134" class="code-line">判断条件がある。</p>
<p data-line="136" class="code-line">見送った理由がある。</p>
<p data-line="138" class="code-line">期待結果と実行結果の差分がある。</p>
<p data-line="140" class="code-line">Studioくんに食べさせる教材として、妙に栄養価が高かった。</p>
<hr data-line="142" class="code-line">
<h3 id="%E5%8D%81%E6%95%B0%E5%B9%B4%E5%89%8D%E3%80%81%E7%A7%81%E3%81%AFfx%E3%81%A7%E7%B4%841000%E4%B8%87%E5%86%86%E3%82%92%E5%A4%B1%E3%81%A3%E3%81%9F" data-line="144" class="code-line">
<a class="header-anchor-link" href="#%E5%8D%81%E6%95%B0%E5%B9%B4%E5%89%8D%E3%80%81%E7%A7%81%E3%81%AFfx%E3%81%A7%E7%B4%841000%E4%B8%87%E5%86%86%E3%82%92%E5%A4%B1%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 十数年前、私はFXで約1000万円を失った</h3>
<p data-line="146" class="code-line">少しだけ、昔の話をする。</p>
<p data-line="148" class="code-line">私は十数年前、FXで1000万円近い損失を出した。</p>
<p data-line="150" class="code-line">当然だが、楽しくなかった。</p>
<p data-line="152" class="code-line">今回書いている「小さな失敗が楽しい」という話とは、まったく違う。</p>
<p data-line="154" class="code-line">当時の失敗は、私にとって大きすぎた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="156"><span class="line"><span>なぜ負けたのか</span></span>
<span class="line"><span>どこで判断を間違えたのか</span></span>
<span class="line"><span>何を見落としたのか</span></span>
<span class="line"><span>どの条件なら見送れたのか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="163" class="code-line">そうした問いへ分解できる大きさではなかった。</p>
<p data-line="165" class="code-line">ただ、</p>
<blockquote data-line="167" class="code-line">
<p data-line="167" class="code-line"><strong>FXで大きく負けた</strong></p>
</blockquote>
<p data-line="169" class="code-line">という一つの巨大な塊として残った。</p>
<p data-line="171" class="code-line">大きな失敗を前にすると、人間の頭には「なぜ？」より先に、</p>
<blockquote data-line="173" class="code-line">
<p data-line="173" class="code-line"><strong>どうしよう。</strong></p>
</blockquote>
<p data-line="175" class="code-line">が立ち上がる。</p>
<p data-line="177" class="code-line">損失。</p>
<p data-line="179" class="code-line">責任。</p>
<p data-line="181" class="code-line">生活。</p>
<p data-line="183" class="code-line">後悔。</p>
<p data-line="185" class="code-line">複数の問題が一度に押し寄せ、失敗を観察する余裕がなくなる。</p>
<p data-line="187" class="code-line">だから私は、十数年前の失敗を十分に理解できないまま、長い間そのままにしていた。</p>
<hr data-line="189" class="code-line">
<h3 id="%E6%98%94%E3%81%AE%E8%87%AA%E5%88%86%E3%81%8C%E8%A6%8B%E3%81%A6%E3%81%84%E3%81%9F%E3%82%82%E3%81%AE%E3%82%92%E3%80%81%E3%82%82%E3%81%86%E4%B8%80%E5%BA%A6%E4%BD%9C%E3%82%8A%E7%9B%B4%E3%81%99" data-line="191" class="code-line">
<a class="header-anchor-link" href="#%E6%98%94%E3%81%AE%E8%87%AA%E5%88%86%E3%81%8C%E8%A6%8B%E3%81%A6%E3%81%84%E3%81%9F%E3%82%82%E3%81%AE%E3%82%92%E3%80%81%E3%82%82%E3%81%86%E4%B8%80%E5%BA%A6%E4%BD%9C%E3%82%8A%E7%9B%B4%E3%81%99" aria-hidden="true"></a> 昔の自分が見ていたものを、もう一度作り直す</h3>
<p data-line="193" class="code-line">今回、FXシミュレーターで最初に目指したのは、必勝法を作ることではない。</p>
<p data-line="195" class="code-line">昔の自分が、チャートを見ながら何を判断していたのか。</p>
<p data-line="197" class="code-line">それを、再現可能な構造へ変えることだった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="199"><span class="line"><span>どの状態ならEntryするのか</span></span>
<span class="line"><span>どの状態なら待つのか</span></span>
<span class="line"><span>どこでOpportunityが失効するのか</span></span>
<span class="line"><span>どこでCloseするのか</span></span>
<span class="line"><span>何をNoTradeとするのか</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="207" class="code-line">人間の頭の中では、それらが曖昧につながっている。</p>
<p data-line="209" class="code-line">実際の相場では、いくつもの情報を同時に見て、</p>
<p data-line="211" class="code-line">「ここは行けそう」</p>
<p data-line="213" class="code-line">「これは遅い」</p>
<p data-line="215" class="code-line">「まだ待つ」</p>
<p data-line="217" class="code-line">と判断する。</p>
<p data-line="219" class="code-line">しかし、それをシミュレーターへ渡すには、分けなければならない。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="221"><span class="line"><span>観測事実</span></span>
<span class="line"><span>状態</span></span>
<span class="line"><span>判断軸</span></span>
<span class="line"><span>制約</span></span>
<span class="line"><span>Entry Gate</span></span>
<span class="line"><span>Entry Trigger</span></span>
<span class="line"><span>Anchor Lifecycle</span></span>
<span class="line"><span>Exit条件</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="232" class="code-line">言葉にする。</p>
<p data-line="234" class="code-line">JSONにする。</p>
<p data-line="236" class="code-line">コードにする。</p>
<p data-line="238" class="code-line">実行する。</p>
<p data-line="240" class="code-line">すると、自分の記憶とシミュレーターの結果がズレる。</p>
<p data-line="242" class="code-line">その瞬間、</p>
<blockquote data-line="244" class="code-line">
<p data-line="244" class="code-line"><strong>何故ズレたぁーーーー？？？</strong></p>
</blockquote>
<p data-line="246" class="code-line">が始まる。</p>
<hr data-line="248" class="code-line">
<h3 id="%E6%80%9D%E8%80%83%E6%8B%A1%E5%BC%B5%E3%81%AE%E5%85%A5%E5%8F%A3%E3%81%AF%E3%80%81%E3%80%8C%E8%89%AF%E3%81%84%E5%95%8F%E3%81%84%E3%80%8D%E3%81%A0%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F" data-line="250" class="code-line">
<a class="header-anchor-link" href="#%E6%80%9D%E8%80%83%E6%8B%A1%E5%BC%B5%E3%81%AE%E5%85%A5%E5%8F%A3%E3%81%AF%E3%80%81%E3%80%8C%E8%89%AF%E3%81%84%E5%95%8F%E3%81%84%E3%80%8D%E3%81%A0%E3%81%91%E3%81%A7%E3%81%AF%E3%81%AA%E3%81%8B%E3%81%A3%E3%81%9F" aria-hidden="true"></a> 思考拡張の入口は、「良い問い」だけではなかった</h3>
<p data-line="252" class="code-line">私はこれまで、思考拡張について考えてきた。</p>
<p data-line="254" class="code-line">良い問いを置く。</p>
<p data-line="256" class="code-line">AIから予想外の回答が返ってくる。</p>
<p data-line="258" class="code-line">違和感を見つける。</p>
<p data-line="260" class="code-line">その違和感を問いへ変える。</p>
<p data-line="262" class="code-line">そこから、自分一人では到達できなかった思考へ進む。</p>
<p data-line="264" class="code-line">おおむね、そういう流れを考えていた。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="266"><span class="line"><span>良い問い</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>AIの回答</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>違和感</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>思考探索</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>思考拡張</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="278" class="code-line">しかし、FXシミュレーターで起きていたことは少し違った。</p>
<p data-line="280" class="code-line">最初に良い問いを作ったわけではない。</p>
<p data-line="282" class="code-line">実行した。</p>
<p data-line="284" class="code-line">想定と違った。</p>
<p data-line="286" class="code-line">その差分が、問いを作った。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="288"><span class="line"><span>Expected</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>Actual</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>Diff</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>なぜ違う？</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>思考探索</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>思考拡張</span></span>
<span class="line"><span></span></span></code></pre></div><blockquote data-line="302" class="code-line">
<p data-line="302" class="code-line"><strong>問いが思考を起動することもある。<br>
しかし、差分が問いそのものを生み出すこともある。</strong></p>
</blockquote>
<p data-line="305" class="code-line">これは、AI駆動開発におけるテストコードの失敗と同じ構造である。</p>
<p data-line="307" class="code-line">テストが赤くなる。</p>
<p data-line="309" class="code-line">すると自然に考え始める。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="311"><span class="line"><span>実装が間違っている？</span></span>
<span class="line"><span>Expectedが間違っている？</span></span>
<span class="line"><span>前提条件が不足している？</span></span>
<span class="line"><span>制約が適用されていない？</span></span>
<span class="line"><span>責務の分け方が違う？</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="319" class="code-line">差分は、単なる比較結果ではない。</p>
<blockquote data-line="321" class="code-line">
<p data-line="321" class="code-line"><strong>思考を自動起動する装置</strong></p>
</blockquote>
<p data-line="323" class="code-line">なのかもしれない。</p>
<hr data-line="325" class="code-line">
<h3 id="%E4%BB%95%E4%BA%8B%E3%81%AE%E8%B5%A4%E3%81%84%E3%83%86%E3%82%B9%E3%83%88%E3%81%AF%E3%81%A4%E3%82%89%E3%81%84%E3%80%82%E3%81%A7%E3%82%82%E3%80%81%E8%B6%A3%E5%91%B3%E3%81%AE%E8%B5%A4%E3%81%84%E3%83%86%E3%82%B9%E3%83%88%E3%81%AF%E6%A5%BD%E3%81%97%E3%81%84" data-line="327" class="code-line">
<a class="header-anchor-link" href="#%E4%BB%95%E4%BA%8B%E3%81%AE%E8%B5%A4%E3%81%84%E3%83%86%E3%82%B9%E3%83%88%E3%81%AF%E3%81%A4%E3%82%89%E3%81%84%E3%80%82%E3%81%A7%E3%82%82%E3%80%81%E8%B6%A3%E5%91%B3%E3%81%AE%E8%B5%A4%E3%81%84%E3%83%86%E3%82%B9%E3%83%88%E3%81%AF%E6%A5%BD%E3%81%97%E3%81%84" aria-hidden="true"></a> 仕事の赤いテストはつらい。でも、趣味の赤いテストは楽しい</h3>
<p data-line="329" class="code-line">ただし、テストの失敗がいつも楽しいわけではない。</p>
<p data-line="331" class="code-line">仕事でテストが赤くなる。</p>
<p data-line="333" class="code-line">納期が迫っている。</p>
<p data-line="335" class="code-line">修正範囲が読めない。</p>
<p data-line="337" class="code-line">関係者への説明が必要になる。</p>
<p data-line="339" class="code-line">追加工数が発生する。</p>
<p data-line="341" class="code-line">そうなると、差分は思考の入口ではなく、</p>
<blockquote data-line="343" class="code-line">
<p data-line="343" class="code-line"><strong>早く消さなければならない障害</strong></p>
</blockquote>
<p data-line="345" class="code-line">に見えてしまう。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="347"><span class="line"><span>テスト失敗</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>手戻り</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>納期への影響</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>報告・説明</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>追加工数</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="359" class="code-line">本当は「なぜ違う？」と探索できるはずなのに、その余白がない。</p>
<p data-line="361" class="code-line">一方、趣味の世界では違う。</p>
<p data-line="363" class="code-line">FXシミュレーターが、思った場所でEntryしない。</p>
<p data-line="365" class="code-line">FRBの振動計測が、体感と一致しない。</p>
<p data-line="367" class="code-line">Studioくんへ機能を追加したら、別のテストが落ちた。</p>
<p data-line="369" class="code-line">そこで、</p>
<blockquote data-line="371" class="code-line">
<p data-line="371" class="code-line">えっ、なんで？</p>
</blockquote>
<p data-line="373" class="code-line">と立ち止まれる。</p>
<p data-line="375" class="code-line">条件を一つ変える。</p>
<p data-line="377" class="code-line">もう一度実行する。</p>
<p data-line="379" class="code-line">別の差分が出る。</p>
<p data-line="381" class="code-line">また考える。</p>
<blockquote data-line="383" class="code-line">
<p data-line="383" class="code-line"><strong>失敗が楽しいのではない。<br>
失敗から解決策を探索できる余白が楽しい。</strong></p>
</blockquote>
<p data-line="386" class="code-line">これが、趣味の研究の強さなのだと思う。</p>
<hr data-line="388" class="code-line">
<h3 id="%E7%9B%AE%E7%9A%84%E5%9B%BA%E5%AE%9A%E3%83%BB%E4%BD%93%E9%A8%93%E9%A7%86%E5%8B%95%E5%9E%8B%E7%A0%94%E7%A9%B6%E3%81%AE%E9%86%8D%E9%86%90%E5%91%B3" data-line="390" class="code-line">
<a class="header-anchor-link" href="#%E7%9B%AE%E7%9A%84%E5%9B%BA%E5%AE%9A%E3%83%BB%E4%BD%93%E9%A8%93%E9%A7%86%E5%8B%95%E5%9E%8B%E7%A0%94%E7%A9%B6%E3%81%AE%E9%86%8D%E9%86%90%E5%91%B3" aria-hidden="true"></a> 目的固定・体験駆動型研究の醍醐味</h3>
<p data-line="392" class="code-line">私は、FRBの研究を続ける中で、</p>
<blockquote data-line="394" class="code-line">
<p data-line="394" class="code-line"><strong>目的固定・体験駆動型研究</strong></p>
</blockquote>
<p data-line="396" class="code-line">という言葉を使うようになった。</p>
<p data-line="398" class="code-line">目的は固定する。</p>
<p data-line="400" class="code-line">しかし、そこへ至る方法は固定しない。</p>
<p data-line="402" class="code-line">FRBなら、</p>
<blockquote data-line="404" class="code-line">
<p data-line="404" class="code-line">人間が感じているロッドの振動差を、比較・可視化・共有できる形にしたい。</p>
</blockquote>
<p data-line="406" class="code-line">Studioくんなら、</p>
<blockquote data-line="408" class="code-line">
<p data-line="408" class="code-line">JSONやMarkdownに構造化された思考を、人間が認識し、AIと循環できるようにしたい。</p>
</blockquote>
<p data-line="410" class="code-line">FXシミュレーターなら、</p>
<blockquote data-line="412" class="code-line">
<p data-line="412" class="code-line">昔の自分が何を見ていたのかを、再現可能な判断構造へ変えたい。</p>
</blockquote>
<p data-line="414" class="code-line">目的は変わらない。</p>
<p data-line="416" class="code-line">しかし、進み方は体験によって変わる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="418"><span class="line"><span>小さく試す</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>差分を体験する</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>なぜ？が立ち上がる</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>仮説を作る</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>もう一度試す</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="430" class="code-line">最初から正解の道筋を決めない。</p>
<p data-line="432" class="code-line">失敗によって見えた景色から、次の一歩を決める。</p>
<p data-line="434" class="code-line">これが、目的固定・体験駆動型研究の醍醐味なのだと思う。</p>
<hr data-line="436" class="code-line">
<h3 id="frb%E3%82%82%E3%80%81studio%E3%81%8F%E3%82%93%E3%82%82%E3%80%81fx%E3%82%82%E3%80%81%E5%90%8C%E3%81%98%E3%81%93%E3%81%A8%E3%82%92%E3%81%97%E3%81%A6%E3%81%84%E3%81%9F" data-line="438" class="code-line">
<a class="header-anchor-link" href="#frb%E3%82%82%E3%80%81studio%E3%81%8F%E3%82%93%E3%82%82%E3%80%81fx%E3%82%82%E3%80%81%E5%90%8C%E3%81%98%E3%81%93%E3%81%A8%E3%82%92%E3%81%97%E3%81%A6%E3%81%84%E3%81%9F" aria-hidden="true"></a> FRBも、Studioくんも、FXも、同じことをしていた</h3>
<p data-line="440" class="code-line">振り返ってみると、私はずっと同じことをしていた。</p>
<h4 id="frb" data-line="442" class="code-line">
<a class="header-anchor-link" href="#frb" aria-hidden="true"></a> FRB</h4>
<p data-line="444" class="code-line">ロッドの固定方法を変える。</p>
<p data-line="446" class="code-line">振動が想定と変わる。</p>
<p data-line="448" class="code-line">体感とFFTが一致しない。</p>
<p data-line="450" class="code-line">なぜ違うのかを考える。</p>
<p data-line="452" class="code-line">条件を一つ変え、もう一度測る。</p>
<h4 id="studio%E3%81%8F%E3%82%93" data-line="454" class="code-line">
<a class="header-anchor-link" href="#studio%E3%81%8F%E3%82%93" aria-hidden="true"></a> Studioくん</h4>
<p data-line="456" class="code-line">機能を一つ追加する。</p>
<p data-line="458" class="code-line">テストが一つ落ちる。</p>
<p data-line="460" class="code-line">責務の置き場所が違うのかを考える。</p>
<p data-line="462" class="code-line">構造を少し直し、もう一度実行する。</p>
<h4 id="fx%E3%82%B7%E3%83%9F%E3%83%A5%E3%83%AC%E3%83%BC%E3%82%BF%E3%83%BC" data-line="464" class="code-line">
<a class="header-anchor-link" href="#fx%E3%82%B7%E3%83%9F%E3%83%A5%E3%83%AC%E3%83%BC%E3%82%BF%E3%83%BC" aria-hidden="true"></a> FXシミュレーター</h4>
<p data-line="466" class="code-line">ここでEntryすると思う。</p>
<p data-line="468" class="code-line">StudioくんはEntryしない。</p>
<p data-line="470" class="code-line">Gateか。</p>
<p data-line="472" class="code-line">Triggerか。</p>
<p data-line="474" class="code-line">Anchorか。</p>
<p data-line="476" class="code-line">ルールを一つ見直し、もう一度シミュレーションする。</p>
<p data-line="478" class="code-line">全部、同じだった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="480"><span class="line"><span>体験</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>小さな差分</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>問い</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>原因仮説</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>対策案</span></span>
<span class="line"><span>  ↓</span></span>
<span class="line"><span>再実験</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="494" class="code-line">技術分野は違う。</p>
<p data-line="496" class="code-line">釣り竿の振動。</p>
<p data-line="498" class="code-line">JSONアプリケーション。</p>
<p data-line="500" class="code-line">FXの過去チャート。</p>
<p data-line="502" class="code-line">しかし、思考が立ち上がる構造は同じだった。</p>
<hr data-line="504" class="code-line">
<h3 id="%E5%B0%8F%E3%81%95%E3%81%AA%E5%A4%B1%E6%95%97%E3%81%AF%E3%80%81%E3%81%AA%E3%81%9C%E6%A5%BD%E3%81%97%E3%82%81%E3%82%8B%E3%81%AE%E3%81%8B" data-line="506" class="code-line">
<a class="header-anchor-link" href="#%E5%B0%8F%E3%81%95%E3%81%AA%E5%A4%B1%E6%95%97%E3%81%AF%E3%80%81%E3%81%AA%E3%81%9C%E6%A5%BD%E3%81%97%E3%82%81%E3%82%8B%E3%81%AE%E3%81%8B" aria-hidden="true"></a> 小さな失敗は、なぜ楽しめるのか</h3>
<p data-line="508" class="code-line">ここでいう「小さな失敗」は、単に金額が小さい、コード量が少ないという意味ではない。</p>
<blockquote data-line="510" class="code-line">
<p data-line="510" class="code-line"><strong>何が違ったのかを認識でき、原因候補を考えられ、もう一度試せる大きさの失敗</strong></p>
</blockquote>
<p data-line="512" class="code-line">である。</p>
<p data-line="514" class="code-line">小さな失敗には、次の特徴がある。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="516"><span class="line"><span>差分が見える</span></span>
<span class="line"><span>原因候補を絞れる</span></span>
<span class="line"><span>修正案を考えられる</span></span>
<span class="line"><span>再実行できる</span></span>
<span class="line"><span>目的そのものは壊れていない</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="524" class="code-line">一方、大きな失敗では、</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="526"><span class="line"><span>どこから違うのか分からない</span></span>
<span class="line"><span>複数の前提が同時に崩れている</span></span>
<span class="line"><span>何から直せばよいか分からない</span></span>
<span class="line"><span>やり直しの範囲が見えない</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="533" class="code-line">となる。</p>
<p data-line="535" class="code-line">小さな失敗では、</p>
<blockquote data-line="537" class="code-line">
<p data-line="537" class="code-line"><strong>なぜ？</strong></p>
</blockquote>
<p data-line="539" class="code-line">が立ち上がる。</p>
<p data-line="541" class="code-line">大きな失敗では、</p>
<blockquote data-line="543" class="code-line">
<p data-line="543" class="code-line"><strong>どうしよう。</strong></p>
</blockquote>
<p data-line="545" class="code-line">が立ち上がる。</p>
<p data-line="547" class="code-line">この違いは、おそらく人間の認知限界にある。</p>
<blockquote data-line="549" class="code-line">
<p data-line="549" class="code-line"><strong>小さな失敗とは、人間の認知限界の内側に収まった失敗である。</strong></p>
</blockquote>
<p data-line="551" class="code-line">理解できる。</p>
<p data-line="553" class="code-line">比べられる。</p>
<p data-line="555" class="code-line">仮説を作れる。</p>
<p data-line="557" class="code-line">次を試せる。</p>
<p data-line="559" class="code-line">だから、失敗を脅威ではなく、探索材料として扱える。</p>
<hr data-line="561" class="code-line">
<h3 id="%E5%B0%8F%E3%81%95%E3%81%AA%E5%A4%B1%E6%95%97%E3%82%92%E7%B9%B0%E3%82%8A%E8%BF%94%E3%81%99%E3%81%BB%E3%81%A9%E3%80%81%E4%B8%96%E7%95%8C%E3%81%AE%E8%A7%A3%E5%83%8F%E5%BA%A6%E3%81%8C%E4%B8%8A%E3%81%8C%E3%82%8B" data-line="563" class="code-line">
<a class="header-anchor-link" href="#%E5%B0%8F%E3%81%95%E3%81%AA%E5%A4%B1%E6%95%97%E3%82%92%E7%B9%B0%E3%82%8A%E8%BF%94%E3%81%99%E3%81%BB%E3%81%A9%E3%80%81%E4%B8%96%E7%95%8C%E3%81%AE%E8%A7%A3%E5%83%8F%E5%BA%A6%E3%81%8C%E4%B8%8A%E3%81%8C%E3%82%8B" aria-hidden="true"></a> 小さな失敗を繰り返すほど、世界の解像度が上がる</h3>
<p data-line="565" class="code-line">最初は、FXの結果を大きな単位でしか見られなかった。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="567"><span class="line"><span>Entryした</span></span>
<span class="line"><span>Entryしなかった</span></span>
<span class="line"><span>勝った</span></span>
<span class="line"><span>負けた</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="574" class="code-line">しかし、小さな差分を繰り返し観察すると、同じに見えていたものを区別できるようになる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="576"><span class="line"><span>Entry Gateが成立していない</span></span>
<span class="line"><span>Triggerの確定が遅い</span></span>
<span class="line"><span>Anchorがすでに失効している</span></span>
<span class="line"><span>Opportunityを再利用している</span></span>
<span class="line"><span>Rule Laneが混ざっている</span></span>
<span class="line"><span>Entry前とEntry後の責務が混ざっている</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="585" class="code-line">世界そのものが変わったわけではない。</p>
<blockquote data-line="587" class="code-line">
<p data-line="587" class="code-line"><strong>以前は同じに見えていた現象へ、境界線を引けるようになった。</strong></p>
</blockquote>
<p data-line="589" class="code-line">これが、世界の解像度が上がるという感覚なのだと思う。</p>
<p data-line="591" class="code-line">小さな失敗を理解するたびに、答えを一つ覚えるだけではない。</p>
<p data-line="593" class="code-line">違和感の拾い方。</p>
<p data-line="595" class="code-line">原因候補の立て方。</p>
<p data-line="597" class="code-line">何を観測事実として分けるか。</p>
<p data-line="599" class="code-line">どの案を捨てるか。</p>
<p data-line="601" class="code-line">そうした判断回路が、自分の中へ残っていく。</p>
<blockquote data-line="603" class="code-line">
<p data-line="603" class="code-line"><strong>小さな差分を一つ理解するたび、世界に新しい境界線が一本増える。</strong></p>
</blockquote>
<p data-line="605" class="code-line">これが、小さな失敗が自分の血肉になるという感覚なのかもしれない。</p>
<hr data-line="607" class="code-line">
<h3 id="ai%E3%81%A8%E3%81%AE%E3%82%BA%E3%83%AC%E3%81%AF%E3%80%81%E3%81%95%E3%82%89%E3%81%AB%E6%A5%BD%E3%81%97%E3%81%84" data-line="609" class="code-line">
<a class="header-anchor-link" href="#ai%E3%81%A8%E3%81%AE%E3%82%BA%E3%83%AC%E3%81%AF%E3%80%81%E3%81%95%E3%82%89%E3%81%AB%E6%A5%BD%E3%81%97%E3%81%84" aria-hidden="true"></a> AIとのズレは、さらに楽しい</h3>
<p data-line="611" class="code-line">この感覚は、AI協働でも同じである。</p>
<p data-line="613" class="code-line">AIが、インシデントの設計案を出してくる。</p>
<p data-line="615" class="code-line">自分の想定と少し違う。</p>
<p data-line="617" class="code-line">以前なら、</p>
<blockquote data-line="619" class="code-line">
<p data-line="619" class="code-line">AI、分かってないなぁ。</p>
</blockquote>
<p data-line="621" class="code-line">で終わっていたかもしれない。</p>
<p data-line="623" class="code-line">しかし今は、ズレを見た瞬間に、すでに次の思考が立ち上がる。</p>
<div class="code-block-container"><pre class="shiki github-dark" style="background-color:#151e2c;color:#e1e4e8"><code class="code-line" data-line="625"><span class="line"><span>文脈か？</span></span>
<span class="line"><span>判断軸か？</span></span>
<span class="line"><span>制約か？</span></span>
<span class="line"><span></span></span></code></pre></div><p data-line="631" class="code-line">AIが、今回の目的を誤解したのか。</p>
<p data-line="633" class="code-line">同じ事実を見ているが、優先した判断軸が違うのか。</p>
<p data-line="635" class="code-line">越えてはいけない制約が共有されていないのか。</p>
<p data-line="637" class="code-line">あるいは、AI案の方が自分の案より綺麗なのか。</p>
<p data-line="639" class="code-line">原因候補が、ある程度構造化されている。</p>
<p data-line="641" class="code-line">だから、ズレが巨大な謎にならない。</p>
<blockquote data-line="643" class="code-line">
<p data-line="643" class="code-line"><strong>次の差分を読むための思考が、すでに準備されている。</strong></p>
</blockquote>
<p data-line="645" class="code-line">そのため、AIとの小さなズレすら面白い。</p>
<blockquote data-line="647" class="code-line">
<p data-line="647" class="code-line"><strong>適切な粒度のズレは、間違いではなく、思考への招待状になる。</strong></p>
</blockquote>
<p data-line="649" class="code-line">AIの案を正解か不正解かで採点するだけではない。</p>
<p data-line="651" class="code-line">人間とAIが、それぞれ何を見て、何を優先し、なぜ違う案へ進んだのかを比較する。</p>
<p data-line="653" class="code-line">そこから、自分の暗黙の判断軸が見つかることもある。</p>
<p data-line="655" class="code-line">古くなった制約に気づくこともある。</p>
<p data-line="657" class="code-line">両方を超える第三案が生まれることもある。</p>
<p data-line="659" class="code-line">AIとのズレは、修正対象であると同時に、思考拡張の材料でもある。</p>
<hr data-line="661" class="code-line">
<h3 id="%E3%81%93%E3%81%AE%E8%A9%B1%E3%81%AF%E3%80%81ai%E6%89%BF%E8%AA%8D%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%AE%E3%80%8C%E5%B0%8F%E3%81%95%E3%81%AA%E5%B7%AE%E5%88%86%E3%81%AE%E6%89%BF%E8%AA%8D%E3%80%8D%E3%81%B8%E7%B6%9A%E3%81%8F" data-line="663" class="code-line">
<a class="header-anchor-link" href="#%E3%81%93%E3%81%AE%E8%A9%B1%E3%81%AF%E3%80%81ai%E6%89%BF%E8%AA%8D%E9%A7%86%E5%8B%95%E9%96%8B%E7%99%BA%E3%81%AE%E3%80%8C%E5%B0%8F%E3%81%95%E3%81%AA%E5%B7%AE%E5%88%86%E3%81%AE%E6%89%BF%E8%AA%8D%E3%80%8D%E3%81%B8%E7%B6%9A%E3%81%8F" aria-hidden="true"></a> この話は、AI承認駆動開発の「小さな差分の承認」へ続く</h3>
<p data-line="665" class="code-line">この体験は、現在考えているAI承認駆動開発の、</p>
<blockquote data-line="667" class="code-line">
<p data-line="667" class="code-line"><strong>小さな差分を、連続的に人間が承認する</strong></p>
</blockquote>
<p data-line="669" class="code-line">という考え方へつながっていく。</p>
<p data-line="671" class="code-line">ただし、ここでいう「小さい」は、できるだけ細かく分割するという意味ではない。</p>
<p data-line="673" class="code-line">差分が細かすぎれば、承認回数が増える。</p>
<p data-line="675" class="code-line">人間がボトルネックになる。</p>
<p data-line="677" class="code-line">局所だけを見続け、全体像を見失う可能性もある。</p>
<p data-line="679" class="code-line">一方、差分が大きすぎれば、人間の認知限界を超える。</p>
<p data-line="681" class="code-line">何が変わったのかを理解できない。</p>
<p data-line="683" class="code-line">影響範囲を判断できない。</p>
<p data-line="685" class="code-line">結果として、承認が儀式になる。</p>
<p data-line="687" class="code-line">では、人間が承認すべき「小さな差分」とは、どのくらいの大きさなのか。</p>
<p data-line="689" class="code-line">現時点では、私はこう考え始めている。</p>
<blockquote data-line="691" class="code-line">
<p data-line="691" class="code-line"><strong>人間の認知限界以内で、もっとも大きな差分粒度を模索する。</strong></p>
</blockquote>
<p data-line="693" class="code-line">最小差分ではない。</p>
<p data-line="695" class="code-line">人間が変更理由、影響範囲、期待結果を理解し、承認または却下できる範囲で、最大の差分を探す。</p>
<p data-line="697" class="code-line">今回のFXシミュレーターは、この考えへ至る体験側の話である。</p>
<p data-line="699" class="code-line">「小さな差分の承認」を、開発方式としてどう設計するか。</p>
<p data-line="701" class="code-line">Expectedをどう置くのか。</p>
<p data-line="703" class="code-line">差分粒度をどう調整するのか。</p>
<p data-line="705" class="code-line">人間の認知限界をどう扱うのか。</p>
<p data-line="707" class="code-line">この続きは、<strong>AI承認駆動開発シリーズ</strong>で改めて掘り下げたい。</p>
<hr data-line="709" class="code-line">
<h3 id="1000%E4%B8%87%E5%86%86%E3%82%92%E3%80%81%E4%B8%96%E7%95%8C%E3%81%AE%E8%A7%A3%E5%83%8F%E5%BA%A6%E3%81%A8%E3%81%84%E3%81%86%E5%A0%B1%E9%85%AC%E3%81%A7%E5%8F%96%E3%82%8A%E6%88%BB%E3%81%99" data-line="711" class="code-line">
<a class="header-anchor-link" href="#1000%E4%B8%87%E5%86%86%E3%82%92%E3%80%81%E4%B8%96%E7%95%8C%E3%81%AE%E8%A7%A3%E5%83%8F%E5%BA%A6%E3%81%A8%E3%81%84%E3%81%86%E5%A0%B1%E9%85%AC%E3%81%A7%E5%8F%96%E3%82%8A%E6%88%BB%E3%81%99" aria-hidden="true"></a> 1000万円を、世界の解像度という報酬で取り戻す</h3>
<p data-line="713" class="code-line">十数年前、私はFXで1000万円近い損失を出した。</p>
<p data-line="715" class="code-line">当時は、その失敗が大きすぎた。</p>
<p data-line="717" class="code-line">どの判断が間違っていたのか。</p>
<p data-line="719" class="code-line">何を見ていたのか。</p>
<p data-line="721" class="code-line">何を見落としていたのか。</p>
<p data-line="723" class="code-line">理解可能な差分へ分解できなかった。</p>
<p data-line="725" class="code-line">今、Studioくんを使って、昔の判断を一つずつ再現している。</p>
<p data-line="727" class="code-line">ここではEntryすると思った。</p>
<p data-line="729" class="code-line">しかし、シミュレーターはEntryしなかった。</p>
<blockquote data-line="731" class="code-line">
<p data-line="731" class="code-line">何故ズレた？</p>
</blockquote>
<p data-line="733" class="code-line">Gateか。</p>
<p data-line="735" class="code-line">Triggerか。</p>
<p data-line="737" class="code-line">Anchorか。</p>
<p data-line="739" class="code-line">文脈か。</p>
<p data-line="741" class="code-line">判断軸か。</p>
<p data-line="743" class="code-line">制約か。</p>
<p data-line="745" class="code-line">十数年前には大きすぎて見えなかった失敗が、今は認知可能な小さな差分として見え始めている。</p>
<p data-line="747" class="code-line">失ったお金を取り戻したわけではない。</p>
<p data-line="749" class="code-line">1000万円分の価値があった、と美談にするつもりもない。</p>
<p data-line="751" class="code-line">ただ、あの巨大な失敗を、ようやく自分の血肉へ変え始めている。</p>
<blockquote data-line="753" class="code-line">
<p data-line="753" class="code-line"><strong>世界の解像度が上がるという別の報酬で、少しずつ取り戻している。</strong></p>
</blockquote>
<p data-line="755" class="code-line">そんな気分になっている。</p>
<hr data-line="757" class="code-line">
<h3 id="%E3%81%AA%E3%81%8A%E3%80%81%E5%88%A9%E7%9B%8A%E3%81%8C%E5%87%BA%E3%82%8B%E4%BF%9D%E8%A8%BC%E3%81%AF%E3%81%AA%E3%81%84" data-line="759" class="code-line">
<a class="header-anchor-link" href="#%E3%81%AA%E3%81%8A%E3%80%81%E5%88%A9%E7%9B%8A%E3%81%8C%E5%87%BA%E3%82%8B%E4%BF%9D%E8%A8%BC%E3%81%AF%E3%81%AA%E3%81%84" aria-hidden="true"></a> なお、利益が出る保証はない</h3>
<p data-line="761" class="code-line">ここまで、それらしいことを書いてきた。</p>
<p data-line="763" class="code-line">差分。</p>
<p data-line="765" class="code-line">思考拡張。</p>
<p data-line="767" class="code-line">認知限界。</p>
<p data-line="769" class="code-line">目的固定・体験駆動型研究。</p>
<p data-line="771" class="code-line">AI承認駆動開発。</p>
<p data-line="773" class="code-line">しかし、最後に大事なことを書いておく。</p>
<p data-line="775" class="code-line">FXシミュレーターは、まだ本番リリースしていない。</p>
<p data-line="777" class="code-line">利益が出る保証もない。</p>
<blockquote data-line="779" class="code-line">
<p data-line="779" class="code-line"><strong>今のところ増えたのは、利益ではなく、世界の解像度である。</strong></p>
</blockquote>
<p data-line="781" class="code-line">もう一つ、大事なことがある。</p>
<p data-line="783" class="code-line">このFXシミュレーターは、Studioくんのオーバーレイ開発サンプルとして作り始めた。</p>
<p data-line="785" class="code-line">Studioくん本体の開発規模は、約10KSである。</p>
<p data-line="787" class="code-line">ここでいうKSは、概算のソースコード規模である。</p>
<p data-line="789" class="code-line">そして現在。</p>
<p data-line="791" class="code-line">サンプルとして作り始めたFXシミュレーターは、その約2倍の開発規模になっている。</p>
<blockquote data-line="793" class="code-line">
<p data-line="793" class="code-line"><strong>サンプルとは何か。</strong></p>
</blockquote>
<p data-line="795" class="code-line">小さな差分は楽しい。</p>
<p data-line="797" class="code-line">失敗するたびに、もう一つ試したくなる。</p>
<p data-line="799" class="code-line">もう一つ状態を見たくなる。</p>
<p data-line="801" class="code-line">もう一つ判断理由を記録したくなる。</p>
<p data-line="803" class="code-line">その結果、</p>
<blockquote data-line="805" class="code-line">
<p data-line="805" class="code-line"><strong>楽しみすぎると、サンプルが本体を食べ始める。</strong></p>
</blockquote>
<p data-line="807" class="code-line">今日の研究は、ここまで。</p>
<p data-line="809" class="code-line">明日もStudioくんで実験を続ける。</p>
<hr data-line="811" class="code-line">
<p data-line="813" class="code-line"><a href="https://zenn.dev/frb_tamasub" target="_blank">AI駆動開発研究日誌や、思考拡張・AI駆動開発の記事はこちら</a></p>
<p data-line="815" class="code-line">この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。<br>
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。</p>
<ul data-line="818" class="code-line">
<li data-line="818" class="code-line"><a href="https://qiita.com/tamasub/items/2b6649748e1772b7eec1" target="_blank" rel="nofollow noopener noreferrer">FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言</a></li>
</ul>


---

# 2026-07-11 15:21:11 JST — FXシミュレーションを実行したら、ChatGPTが先に壊れた
- Platform: hatena
- URL: https://tamasub364.hatenablog.com/entry/2026/07/11/152111
- 更新日時: 2026-07-11 15:21:11 JST
- Tags: 

FXシミュレーションの画面を作ってもらっていた。いい感じに育ってきた。
こんなお願いをした。

> おぉーーーーーーーーーーーーーーーう。うごいたぁーーーーーーーーーーー。先に、要望１つ。今シュミレーション中の位置を縦線とか▽マークとかでわかるようにしてくれると、たぶん、脳がワクワクする。で、できれば、リアルタイムでエントリーとか表示してくれると、さらにわくわくしてまってられる笑　内容よりもワクワクを育てるほうを大切にしたいっ！！！！よろしく

～対応完了したものを俺は見た！！～

[f:id:tamasub364:20260711151429p:plain]

[f:id:tamasub364:20260711151456p:plain]

[f:id:tamasub364:20260711151528p:plain]

■GPTくん壊れたまま止まらないので、ストップボタンを押して止めた笑

[f:id:tamasub364:20260711151616p:plain]


</br>
</br>
</br>

---

[AI駆動開発研究日誌や、思考拡張・AI駆動開発の記事はこちら](https://zenn.dev/frb_tamasub)

この思考拡張・AI駆動開発の実例として、私はFRB（Fishing Rod Benchmark）という個人研究を続けている。
釣り竿の感度を振動として比較・可視化しようとする、一見おかしな研究だが、そこで起きているのは「差分」「再現性」「制約」を使ったAI協働そのものである。

* [FRB（Fishing Rod Benchmark）釣り竿の「感度」を数値化する話 宣言](https://qiita.com/tamasub/items/2b6649748e1772b7eec1)



