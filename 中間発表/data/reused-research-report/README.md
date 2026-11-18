# 背景・目的の流用元

流用元は `D:\研究室関係\20261019_研究報告1_松本浩輝.pptx` の4～7ページ。
4月30日の研究報告にも同じ背景・目的があるため、更新後の10月版を採用した。

- `background-slides.json`：元スライドから取得した文章、文字装飾、配置、表、画像参照
- `low-birth-weight.csv` / `.json`：元グラフに保存された9年分の数値
- `sources.json`：PPTXのSHA-256、各画像の元メンバー名・SHA-256・Web参照先、グラフ修正の記録
- 元画像の保存先：`public/images/reused-research-report/`
- 再抽出：`scripts/reuse_background_sources.py`
- 再描画：`components/LowBirthWeightChart.vue`
- 配置：`components/ReusedBackground.vue` / `layouts/source-slide.vue`

Webスライド4～7枚目で使用。スライド全体のスクリーンショットは使用していない。
写真とイラストは元PPTXに埋め込まれたファイルを変更せずに取り出し、元の切り抜き・回転を表示時に適用する。
確認した既存Web素材フォルダには、同じSHA-256の元画像はなかった。

## グラフの扱い

元グラフはExcelの外部ブック`Book2`へのリンクで、Excel本体はPPTX内に埋め込まれていない。
PPTXの`ppt/charts/chart1.xml`に保存された数値キャッシュから、1951～2023年の9点を抽出した。
画像から数値を読み取ったり、未知の値を補完したりしていない。

元の棒系列名「出生数」は、実数が低出生体重児数だったため「低出生体重児数」へ訂正した。
2023年の70,151人は厚生労働省の次の資料でも確認した。
https://www.mhlw.go.jp/content/10900000/001591353.pdf

棒グラフは0を起点とした。折れ線の比率は元の数値をそのまま使用。
全期間で単調に増加する系列ではないため、まとめを「低出生体重児の割合は近年約1割」とした。
グラフ上の写真と数値・凡例は別の要素として保持している。

## 看護配置の注記

元図中の3対1はNICUの看護配置を示す。GCUへ一般化しないよう注記した。
確認資料： https://www.mhlw.go.jp/stf/shingi2/0000161127_00099.html
