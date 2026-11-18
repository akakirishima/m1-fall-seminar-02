---
theme: default
title: 中間発表
info: 10分発表の作業用たたき台。研究進捗は確認後に記入する。
lang: ja
colorSchema: light
aspectRatio: 4/3
canvasWidth: 1200
transition: none
mdc: true
drawings:
  persist: false
themeConfig:
  footerText: 中間発表
defaults:
  layout: lecture
fonts:
  provider: none
  sans: 'Meiryo, メイリオ, sans-serif'
  mono: 'Meiryo, メイリオ, sans-serif'
layout: title-cover
---

# 映像データを用いた新生児の<br>運動特徴量抽出と時系列的評価に関する研究

::english::

A Study on Movement Feature Extraction and<br>Time-Series Evaluation of Neonates Using Video Data

::advisor::

指導教員：Thi Thi Zin 教授<br>副指導教員：横道 政裕 准教授、山場 久昭 准教授

::author::

松本 浩輝<br><small>Hiroki MATSUMOTO</small>

::affiliation::

宮崎大学 大学院工学研究科<br>工学専攻 先端情報コース 修士1年<br>情報処理システム研究室

---
layout: lecture
sectionTitle: もくじ
slideId: 2
class: agenda-slide
---

# もくじ

::content::

<div class="agenda-list">
  <div class="agenda-row"><span class="agenda-number">1.</span><span>研究背景と目的</span></div>
  <div class="agenda-row"><span class="agenda-number">2.</span><span>英論①</span></div>
  <div class="agenda-row"><span class="agenda-number">3.</span><span>英論②</span></div>
  <div class="agenda-row"><span class="agenda-number">4.</span><span>研究報告</span></div>
  <div class="agenda-row"><span class="agenda-number">5.</span><span>今後の展望</span></div>
</div>

<!-- 目安：20秒。1で運動観察の目的と、キーポイントの欠落・医療者の介入という課題から論文選択の理由を説明する。2はDossoらのNICUシーン解析、3はNiらの身体部位解析・姿勢推定をフローチャートの順に紹介する。4の研究報告で、自分の過去の取り組み、身体部位分割の比較、研究室映像への試験適用と残る課題、結論・研究目的への示唆をまとめる。5で今後の展望を述べる。後続ページはこの目次に合わせて今後構成する -->

---
layout: chapter-divider
sectionTitle: 1. 研究背景と目的
---

# 研究背景と目的

<!-- 章扉。説明は次のスライドから行う -->

---
layout: source-slide
sourceTitle: 研究背景
---

<ReusedBackground :source-page="4" />

<!-- 2026/10/19研究報告 p.4を流用。文章・図の位置と元画像を保持し、グラフは数値キャッシュから再描画。棒系列の「出生数」は低出生体重児数の誤表記のため訂正。元数値と出典はdata/reused-research-report/に保存 -->

---
layout: source-slide
sourceTitle: 研究背景
---

<ReusedBackground :source-page="5" />

<!-- 2026/10/19研究報告 p.5を流用。元写真・イラストはpublic/images/reused-research-report/を参照。図中の3対1はNICUの看護配置でありGCUへ一般化しない -->

---
layout: source-slide
sourceTitle: 研究背景
---

<ReusedBackground :source-page="6" />

<!-- 2026/10/19研究報告 p.6を流用。バイタル・身体運動の表と文章は編集可能なHTMLとして保持し、イラストは元画像を参照 -->

---
layout: source-slide
sourceTitle: 研究目的
---

<ReusedBackground :source-page="7" />

<!-- 2026/10/19研究報告 p.7を流用。研究目的、優位性、期待される効果は元資料の文章・配置を引き継ぐ。将来の効果を達成済みの結果とは扱わない -->

---
sectionTitle: 1. 研究背景と目的
class: story-slide
---

# これまでの処理と残る課題

::content::

<p>医療者の介入場面を事前に手作業で除外して解析</p>
<FlowChart class="story-flow" label="これまでの処理" :nodes="[
  { text: '入力\nデータ', kind: 'io', image: '/images/old-flow/入力画像.png', imageAlt: '入力された新生児の映像' },
  { text: '領域検出', image: '/images/old-flow/人物領域検出画像.png', imageAlt: '人物領域の検出例' },
  { text: '骨格推定', image: '/images/old-flow/骨格推定画像.png', imageAlt: '身体の骨格推定例' },
  { text: '特徴量\n抽出', image: '/images/old-flow/特徴量画像.png', imageAlt: '身体運動から抽出した特徴量' },
  { text: 'グラフ化', kind: 'terminal', image: '/images/old-flow/グラフ画像.png', imageAlt: '特徴量の可視化例' },
]" />
<h2 class="story-issues-title">まだできていないこと</h2>
<div class="issue-cards">
  <article class="issue-card">
    <img src="/images/issue-cards/generated-keypoint-gap.png" alt="一部の関節位置が取れず、動きの記録が途切れる様子を表したイラスト" />
    <div><strong>① 動きの記録が途切れる</strong><p>遮蔽などでキーポイントが<br>欠け、連続した運動の取得が<br>難しい</p></div>
  </article>
  <article class="issue-card">
    <img src="/images/issue-cards/generated-nicu-intervention.png" alt="医療者が新生児をケアしている場面を表したイラスト" />
    <div><strong>② 解析場面を自動で<br>選べていない</strong><p>医療者の介入と、新生児の<br>自発運動を分ける必要がある</p></div>
  </article>
</div>
<p class="story-source">自分の過去発表：2026/04/30「フローチャート」、2026/06/08「研究の問題」、2026/10/19「前回の課題」より整理</p>

<!-- 話す時間の目安：40秒。旧フローを横一段に簡略化。骨格推定から腕・脚関節角度などの特徴量を取得してきた。課題②の手作業による介入場面の除外は6月の英論発表で記載した現状であり、現在自動化済みとは扱わない -->

---
sectionTitle: 1. 研究背景と目的
class: story-slide
---

# 2つの課題を解決するための構想

::content::

<p>介入判定と身体部位分割を取り入れた、新しい処理を考える</p>
<FlowChart class="story-flow" label="新しい処理の構想" :gap="36" :nodes="[
  { text: '入力\nデータ', kind: 'io', image: '/images/old-flow/入力画像.png', imageAlt: '入力映像の例' },
  { text: '介入判定', emphasis: true, image: '/images/reused-research-report/image9.jpeg', imageAlt: 'NICUのシーンから介入を判定する対象例' },
  { text: '領域検出', image: '/images/old-flow/人物領域検出画像.png', imageAlt: '人物領域の検出例' },
  { text: '部位分割', emphasis: true, image: '/images/proposal-flow/正解の部位領.png', imageAlt: '身体部位の正解マスク（説明用）', caption: '正解マスク\n（説明用）' },
  { text: '特徴量\n抽出', image: '/images/old-flow/特徴量画像.png', imageAlt: '身体運動から抽出する特徴量の例' },
  { text: '可視化', kind: 'terminal', image: '/images/old-flow/グラフ画像.png', imageAlt: '特徴量の可視化例' },
]" />
<div class="paper-links">
  <article class="paper-link-card">
    <a class="paper-pdf-preview" href="/papers/rgb-d-scene-analysis-nicu.pdf" target="_blank" rel="noopener" aria-label="RGB-D scene analysis in the NICU の論文PDFを開く">
      <img src="/images/paper-intros/paper2-nicu-pdf-01.png" alt="論文PDFの1ページ目：RGB-D scene analysis in the NICU" />
      <span>PDF ↗</span>
    </a>
    <div class="paper-link-copy">
      <span class="paper-link-kicker">英論①</span>
      <strong>NICUシーン解析</strong>
      <p>介入を判定し、解析場面を<br>選ぶ考え方を学ぶ</p>
    </div>
  </article>
  <article class="paper-link-card">
    <a class="paper-pdf-preview" href="/papers/semi-supervised-body-parsing-pose.pdf" target="_blank" rel="noopener" aria-label="Semi-supervised Body Parsing and Pose Estimation の論文PDFを開く">
      <img src="/images/paper-intros/paper1-nispn-pdf-01.png" alt="論文PDFの1ページ目：Semi-supervised Body Parsing and Pose Estimation" />
      <span>PDF ↗</span>
    </a>
    <div class="paper-link-copy">
      <span class="paper-link-kicker">英論②</span>
      <strong>身体部位分割・姿勢推定</strong>
      <p>身体部位の領域も使って<br>動きを捉える方法を学ぶ</p>
    </div>
  </article>
</div>

::summary::

構想：部位分割を、領域の変化とキーポイント推定の両方に<br>活用する

::source::

<p class="story-source">英論①：Dosso et al., RGB-D scene analysis in the NICU　英論②：Ni et al., Semi-supervised Body Parsing and Pose Estimation</p>

<!-- 話す時間の目安：40秒。赤枠は旧フローに対して追加を検討する処理。全体は研究構想であり、完成したシステムではない。介入なしの場面を解析対象とする。身体部位分割から領域由来・キーポイント由来の特徴量を得る詳細は、研究報告で説明する。この対応を説明してから英論①へ進む -->

---
sectionTitle: 2. 英論①
class: paper-intro-slide
---

# 英論① NICUシーン解析

::content::

<div class="paper-intro">
  <figure class="paper-cover">
    <img src="/images/paper-intros/paper2-nicu-cover.png" alt="英論① RGB-D scene analysis in the NICU の発表資料表紙" />
    <figcaption>2026年6月8日<br>英論発表資料・1枚目</figcaption>
  </figure>
  <div class="paper-intro-copy">
    <p class="paper-kicker">英論①　カラー画像と深度画像</p>
    <h2>NICU内の場面を解析し、<br>何が起きているか捉える</h2>
    <p class="paper-intro-summary">NICUで起きている状況を画像から<br>把握し、看護記録を支援することを目指す</p>
    <p class="term-definition">カラー画像（Red, Green, Blue：RGB）と<br>深度（Depth：D）を組み合わせる</p>
    <div class="paper-connection"><span>論文の目的</span><strong>1枚の画像から5つの文脈を分類し、<br>説明文を生成する</strong></div>
  </div>
</div>

::source::

Yasmina Souley Dosso, Kim Greenwood, JoAnn Harrold, James R. Green, “RGB-D scene analysis in the NICU,” 2021

<!-- 英論①の導入。続く説明スライドで手法・結果を確認する -->

---
sectionTitle: 2. 英論①
class: paper-detail-slide
---

# 1枚の画像から5つの文脈を分類

::content::

<p class="paper-detail-lead">患者周辺の状況を個別の二値分類として推定し、シーンを説明する</p>
<div class="paper-context-grid">
  <article class="paper-context-card"><strong>照明</strong><span>明るい ／ 暗い</span></article>
  <article class="paper-context-card"><strong>光線療法</strong><span>治療中 ／ 自然光</span></article>
  <article class="paper-context-card"><strong>介入</strong><span>医療者の手・腕あり ／ なし</span></article>
  <article class="paper-context-card"><strong>在床</strong><span>患者あり ／ なし</span></article>
  <article class="paper-context-card"><strong>被覆状態</strong><span>覆われている ／ いない</span></article>
</div>
<FlowChart class="paper-flow" label="分類結果から文を生成する流れ" :height="80" :nodes="[
  { text: '5つの分類結果', kind: 'io' },
  { text: 'ルールベースの文生成', grow: 1.3 },
]" />
<p class="paper-example-sentence">例：低照度環境で、覆われていない患者が介入を受けている</p>
<p class="paper-source-line">Dosso et al., “RGB-D scene analysis in the NICU,” Computers in Biology and Medicine, 138 (2021), Sec. 3.4</p>

---
sectionTitle: 2. 英論①
class: paper-detail-slide
---

# 撮影データと分類方法

::content::

<div class="paper-data-strip">
  <article><strong>29名</strong><span>NICU入院児</span></article>
  <article><strong>最大6時間</strong><span>1名あたりの撮影</span></article>
  <article><strong>15,954枚</strong><span>30秒ごとに抽出</span></article>
  <article><strong>RGB-D</strong><span>Intel RealSense<br>SR300</span></article>
</div>
<div class="paper-method-grid">
  <article class="paper-method-card">
    <span>画像処理</span>
    <strong>照明・光線療法</strong>
    <p>色相・彩度・明度（Hue,<br>Saturation, Value：HSV）の<br>明度成分と、青・赤チャンネルの<br>差から特徴量を作り、大津の<br>しきい値で分類</p>
  </article>
  <article class="paper-method-card">
    <span>転移学習</span>
    <strong>介入・在床・被覆状態</strong>
    <p>画像分類用の深層学習モデル<br>VGG-16を用い、RGB・Depth・<br>RGB-D融合の入力方法を比較</p>
  </article>
</div>
<p class="paper-method-note">RGB-D融合は画像内での3チャンネル融合（RGBD3）や、<br>Depthを加えた4チャンネル入力（RGBD4）などを比較</p>
<p class="paper-source-line">Dosso et al., Sec. 3.1–3.6, Table 2</p>

---
sectionTitle: 2. 英論①
class: paper-detail-slide
---

# 5つの文脈分類と文生成の精度

::content::

<p class="paper-detail-lead">5項目それぞれの正解率と、分類結果を組み合わせた生成文全体の正解率</p>
<div class="paper-accuracy-layout">
  <table class="paper-accuracy-table">
    <thead><tr><th>分類する文脈</th><th>正解率</th></tr></thead>
    <tbody>
      <tr><td>照明</td><td>96.83%</td></tr>
      <tr><td>光線療法</td><td>99.83%</td></tr>
      <tr><td>介入</td><td>94.74%</td></tr>
      <tr><td>在床</td><td>97.67%</td></tr>
      <tr class="paper-accuracy-low"><td>被覆状態</td><td>91.46%</td></tr>
    </tbody>
  </table>
  <div class="paper-accuracy-summary">
    <span>生成文の評価</span>
    <strong>73.05%</strong>
    <b>5項目すべて正解</b>
    <hr>
    <strong>97.97%</strong>
    <b>5項目中4項目以上正解</b>
  </div>
</div>

::summary::

<div class="summary-detail">
  <strong>読み取り</strong>
  <p>5項目を個別に見ると高い正解率でも、すべて同時に当てると73.05%<br>誤りが最も多かったのは被覆状態</p>
</div>

::source::

<p class="paper-source-line">Dosso et al., Table 7. 項目別正解率と5項目を組み合わせた生成文の正解率</p>

---
sectionTitle: 3. 英論②
class: paper-intro-slide
---

# 英論② 身体部位分割・姿勢推定

::content::

<div class="paper-intro">
  <figure class="paper-cover">
    <img src="/images/paper-intros/paper1-nispn-cover.png" alt="英論② Semi-supervised Body Parsing and Pose Estimation の発表資料表紙" />
    <figcaption>2026年7月17日<br>英論発表資料・1枚目</figcaption>
  </figure>
  <div class="paper-intro-copy">
    <p class="paper-kicker">英論②　身体部位分割と姿勢推定</p>
    <h2>身体部位の領域情報を、<br>姿勢推定にどう生かすか</h2>
    <p class="term-definition">General Movement Assessment<br>（GMA）：乳児の全身運動の評価</p>
    <p class="paper-intro-summary">少数のラベル付き動画と未ラベル動画を<br>用い、身体部位分割・姿勢推定を行い、<br>その結果がGMA評価に役立つか検証する</p>
    <div class="paper-connection"><span>論文の目的</span><strong>身体部位の領域と姿勢を推定し、乳児の<br>運動評価を支援する</strong></div>
  </div>
</div>

::source::

Ni et al., “Semi-supervised Body Parsing and Pose Estimation for Enhancing Infant General Movement Assessment,” Medical Image Analysis, 2022

<!-- 英論②の導入。続く説明スライドで対象・方法・結果を確認する -->

---
sectionTitle: 3. 英論②
class: paper-detail-slide
---

# SiamParseNet（SPN）：2つの分岐を共同学習

::content::

<p class="paper-detail-lead">同じ動画から選んだフレームを使い、少数のラベルを未ラベルフレームにも<br>活用する</p>
<FlowChart class="spn-flowchart" label="SPNの入力と共有エンコーダ" :height="150" :gap="40" :joins="['plus', 'arrow']" :nodes="[
  { html: '<strong>ラベル付き<br>フレーム</strong><small>身体部位・姿勢の<br>正解あり</small>', kind: 'io', grow: 1.1 },
  { html: '<strong>未ラベル<br>フレーム</strong><small>正解ラベルなし</small>', kind: 'io' },
  { html: '<span>共有エンコーダ</span><strong>共通の画像特徴</strong>', grow: 1.1 },
]" />
<div class="spn-branches">
  <article><strong>直接推定分岐</strong><p>各フレームから身体部位と姿勢を<br>推定</p></article>
  <article><strong>伝播分岐</strong><p>フレーム間の対応を使い、<br>近傍フレームへ情報を伝える</p></article>
</div>
<p class="term-definition">姿勢の評価：Percentage of Correct Keypoints（PCK）<br>正解位置の近くにある関節点の割合</p>
<p class="paper-source-line">Ni et al., “Semi-supervised Body Parsing and Pose Estimation…,” Sec. 3.1–3.3, Fig. 2, Sec. 4.1（PCKの定義）</p>

---
sectionTitle: 3. 英論②
class: paper-detail-slide
---

# 学習画像の生成と分割結果の統合

::content::

<div class="paper-method-grid">
  <article class="paper-method-card">
    <span>学習データの拡張</span>
    <strong>Factorized Video Generative<br>Adversarial Network（FVGAN）</strong>
    <p>乳児の前景と背景を分け、<br>対象マスクに対応する<br>合成画像を作成<br>少数のラベル付き画像から<br>学習例を増やす</p>
  </article>
  <article class="paper-method-card">
    <span>身体部位分割の推論</span>
    <strong>Multi-source Inference（MSI）</strong>
    <p>短い区間ごとにキーフレームを<br>選び、直接推定と他フレームへの<br>伝播結果を組み合わせる</p>
  </article>
</div>
<FlowChart class="paper-flow" label="FVGAN、SPN、MSIを使う流れ" :gap="36" :nodes="[
  { text: 'ラベル付き\nフレーム', kind: 'io', grow: 1.15 },
  { text: 'FVGANで\n拡張' },
  { text: 'SPNで\n学習' },
  { text: 'MSIで\n動画分割' },
]" />
<p class="paper-source-line">Ni et al., Sec. 3.4–3.5, Fig. 3–5　MSIは身体部位分割の推論手順</p>

<!-- 略語の正式名称は原論文 https://arxiv.org/abs/2210.08054 と掲載PDFに照合 -->

---
sectionTitle: 3. 英論②
class: paper-detail-slide paper-results-slide
---

# 身体部位分割・姿勢推定とGMA評価

::content::

<dl class="metric-definitions">
  <div><dt>Area Under the Curve（AUC）</dt><dd>曲線下面積で表す識別性能<br>値が大きいほど識別性能が高い</dd></div>
  <div><dt>比較対象</dt><dd>RVOS：動画の領域分割モデル<br>Pose-ResNet：姿勢推定モデル</dd></div>
  <div class="metric-definition-wide"><dt>Dice</dt><dd>予測と正解の身体部位領域の重なり（背景を除く）</dd></div>
</dl>

<div class="paper-result-grid paper-result-grid-2">
  <article class="paper-result-card"><span>BHT（乳児動画）身体部位分割</span><strong>84.54</strong><small>平均Dice　RVOS 81.41</small></article>
  <article class="paper-result-card"><span>YouTube-Infant（YouTube上の<br>乳児動画）身体部位分割</span><strong>88.53</strong><small>平均Dice　RVOS 88.88</small></article>
</div>
<div class="paper-data-strip paper-pose-strip">
  <article><strong>99.12%</strong><span>姿勢 PCK@0.1<br>Pose-ResNet<br>97.78%</span></article>
  <article><strong>96.30%</strong><span>姿勢 PCK@0.05<br>Pose-ResNet<br>94.09%</span></article>
  <article><strong>79.35 → 96.46</strong><span>臨床GMA AUC<br>動画のみ → 動画＋姿勢＋分割</span></article>
</div>

::summary::

<div class="summary-detail">
  <strong>論文の結論</strong>
  <p>身体部位分割と姿勢推定の情報を加えることで、臨床GMA分類の性能が向上<br>分割精度はデータセットにより比較手法との優劣が異なる</p>
</div>

::source::

<p class="paper-source-line">Ni et al., Tables 2–7　姿勢は学習ラベルを30%除去した条件　BHTではSPN+FVGANがRVOSを上回る一方、YouTube-InfantではRVOSが上回る</p>

---
layout: chapter-divider
sectionTitle: 4. 研究報告
---

# 研究報告

<!-- 章扉。説明は次のスライドから行う -->

---
sectionTitle: 4. 研究報告
id: intervention-purpose
class: intervention-report
---

# 介入検知に向けた画像判定の試行

::content::

<p>運動解析の前に、医療者の手・腕が映る場面を選別したい</p>
<h2>今回試したこと</h2>
<p>赤外線（Infrared：IR）画像と質問文を<br>視覚言語モデル（Vision-Language Model：VLM）へ入力</p>
<FlowChart class="report-flow" label="今回試した画像判定の処理" :height="110" :nodes="[
  { text: 'IR画像\n＋質問文', kind: 'io' },
  { text: '追加学習なし\nQwen' },
  { text: '成人の手・腕\nあり／なし／判定不能', kind: 'io', grow: 1.6 },
]" />
<p>判定対象は<strong>成人の手・腕の映り込み</strong><br>接触や臨床的介入そのものは判定していない</p>

::summary::

まず画像1枚の「手・腕の可視性」を確かめる

::source::

第2回ゼミの研究方針v1.10／全画面試行：2026年11月10日

<!-- 目安30秒。介入がない場面を選ぶ前段の試行。対象は成人の手・腕の可視性で、接触・臨床的介入・自発運動の判定ではない。根拠：research_state.json、three_fullframe_20261110_01_infer。運動特徴量の改善は未検証 -->

---
sectionTitle: 4. 研究報告
id: intervention-conditions
class: intervention-report
---

# 予備検証の条件と確認方法

::content::

<InterventionPilot view="conditions" />

::summary::

全画面・1分に1枚の画像判定を試行

::source::

2026年11月10日の保存済み実行条件・質問文／qwen3.6:27b

<!-- 目安30秒。モデルは試行時のqwen3.6:27b、digest a50eda8ed977、temperature=0、batch_size=1。追加学習用の基盤モデルは未固定。質問文は保存コードから確認し、画面では制作ルールに従い句点のみ全角空白に置換。3人目は黒画像と元H5の照合が未完了。根拠：three_fullframe_20261110_01_extract / three_fullframe_20261110_01_infer のmanifestとcode_snapshot -->

---
sectionTitle: 4. 研究報告
id: intervention-results
class: intervention-report
---

# 結果：患者別の画像判定

::content::

<InterventionPilot view="metrics" />

::summary::

全画面の画像判定でも、見逃しを確認した

::source::

2026年11月11日の保存済み暫定比較／人の確認ラベルはQwen予測を見ながら作成

<!-- 目安35秒。数値はコピーした既存evidence.jsonから表示し、保存済みmetrics.jsonと一致を確認。再現率は保存済みrecallを百分率に整形。再推論・再採点なし。根拠：20261111_subject01_review_comparison_01 / 20261111_subject02_review_comparison_01。患者Aは開放型、Bは閉鎖型だが各1患者で型の効果は推定しない。精度の一般化や独立評価済みとは説明しない -->

---
sectionTitle: 4. 研究報告
id: intervention-examples
class: intervention-report
---

# 判定できた例と見逃した例

::content::

<InterventionPilot view="examples" />

::summary::

手・腕が見えても「なし」と判定される画像がある

::source::

同一患者Bの実画像／予測と人の確認ラベルは保存済みCSVに照合

<!-- 目安30秒。選択は第2回ゼミで掲載済みの検出成功B-0021と見逃しB-0018。Bの見逃し5枚のうち1例を示し、代表性や原因を断定しない。患者Aにも1枚の見逃しがある。元画像は明るさ・画素・切り抜き・縦横比を変えずバイト一致でコピー。新しい領域の正解や囲みは作成していない。asset-provenance.jsonにSHA-256を保持 -->

---
sectionTitle: 4. 研究報告
id: intervention-limits
class: intervention-report
---

# 今回の到達点と残る検証

::content::

<table class="report-table report-limits" aria-label="実施済みの試行と未検証の範囲">
  <thead><tr><th>今回確認できたこと</th><th>まだ確かめていないこと</th></tr></thead>
  <tbody>
    <tr><td>全画面の画像に対する<br>追加学習なしQwenの判定</td><td>固定した対象領域での判定と<br>区間の開始・終了の推定</td></tr>
    <tr><td>人が確認した2患者との<br>暫定比較</td><td>別患者で、モデル予測を見ずに<br>作成した参照ラベルによる評価</td></tr>
    <tr><td>一致例と見逃し例を<br>元画像に対応付けて確認</td><td>追加学習・論文手法との比較<br>完成品質と人の作業時間</td></tr>
  </tbody>
</table>
<p class="report-limit-note">1分に1枚では、短い映り込みや区間の開始・終了を評価できない</p>

::summary::

画像判定の試行から、区間指定支援の検証へ進む

::source::

第2回ゼミの研究方針v1.10・予備検証の保存済み実行記録

<!-- 目安25秒。今回の結果は開発用の画像判定。固定ROI、区間検出、追加学習、論文手法との比較、完成品質と作業負担削減は未検証。全フレーム連続処理や自発運動の抽出ができたとは扱わない -->

---
sectionTitle: 5. 今後の展望
id: intervention-next
class: intervention-report
---

# 今後の展望

::content::

<ul>
  <li>撮影環境ごとに対象領域（Region of Interest：ROI）を固定し、<br>時刻付きの判定から区間候補を作る</li>
  <li>人が区間候補を確認・修正し、完成品質と作業時間を測る</li>
  <li>患者を分けて、手作業・学習なし・追加学習・論文手法を比較する</li>
  <li>選別した映像を、身体部位分割と運動特徴量の抽出につなぐ</li>
</ul>

::summary::

確認・修正まで含め、区間指定の作業負担を評価する

::source::

第2回ゼミの研究方針v1.10／品質基準・患者分割・比較条件は最終評価前に固定

<!-- 目安25秒。ROI境界、区間化、品質の許容値、基盤モデルは未固定。学習なしと追加学習は同じ基盤・条件を使う。下流の運動解析への接続は今後の方針で、特徴量の改善や臨床的有用性を確認した結果ではない -->

---
layout: closing
---

# ご清聴ありがとうございました

::acknowledgements::

本研究において貴重な実データをご提供いただきました宮崎大学<br>
医学部教授<strong>児玉由紀先生</strong>、撮影に協力いただいた<br>
<strong>新生児およびその保護者の皆様</strong>に心から感謝申し上げます<br>
また、撮影キット作成に多大なご協力をいただきました<br>
ものづくりセンターの<strong>矢野康之さん</strong>に心から感謝申し上げます

::author::

松本 浩輝<br><small>Hiroki MATSUMOTO</small>

::affiliation::

宮崎大学 大学院工学研究科<br>工学専攻 先端情報コース 修士1年<br>情報処理システム研究室
