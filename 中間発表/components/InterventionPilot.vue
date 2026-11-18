<script setup lang="ts">
import evidence from '../local_data/intervention-pilot/evidence.json'
defineProps<{ view: 'conditions' | 'metrics' | 'examples' }>()
const patients = evidence.patients
const percent = (value: number) => `${(value * 100).toFixed(1)}%`
const examples = [
  { id: 'B-0021', title: '検出できた例' },
  { id: 'B-0018', title: '見逃した例' },
]
const label = (value: string) => ({ present: 'あり', absent: 'なし', uncertain: '判定不能' }[value] || value)
const promptLines = evidence.prompt.split('。').map(s => s.trim()).filter(Boolean)
const frames = evidence.frames as Record<string, { qwen: string; human: string }>
</script>

<template>
  <section class="intervention-pilot" :data-pilot-view="view">
    <template v-if="view === 'conditions'">
      <table class="report-table report-conditions" aria-label="予備検証の条件">
        <tbody>
          <tr><th>モデル</th><td>{{ evidence.config.model }}（手元のPCでモデルを動かすOllamaで実行）<br>温度 {{ evidence.config.temperature }}／追加学習なし</td></tr>
          <tr><th>対象</th><td>人の確認済み2患者の全画面画像<br>3人目は黒画像の確認が未完了のため掲載対象外</td></tr>
          <tr><th>画像の抽出</th><td>撮影開始から翌0:00まで、60秒刻み<br>各1分枠で最初に復号できる画像を使用</td></tr>
          <tr><th>参照ラベル</th><td>Qwenの予測を見ながら、人が全画像を確認・修正</td></tr>
        </tbody>
      </table>
      <h2 class="report-question-heading">実行時の質問文</h2>
      <!-- 保存済みの質問文を文ごとに改行して表示（句点は表示しない。文言は変更しない） -->
      <p class="report-question"><template v-for="(line, i) in promptLines" :key="i"><br v-if="i">{{ line }}</template></p>
    </template>

    <template v-else-if="view === 'metrics'">
      <p>人が「手・腕あり」と確認した画像のうち、何枚を拾えたか</p>
      <table class="report-table report-metrics" aria-label="患者別の暫定比較結果">
        <thead><tr><th>対象</th><th>全画像</th><th>人：あり</th><th>拾えた</th><th>見逃し</th><th>誤検知</th><th>再現率</th></tr></thead>
        <tbody>
          <tr v-for="patient in patients" :key="patient.id">
            <th>{{ patient.display }}</th><td>{{ patient.metrics.n }}</td>
            <td>{{ patient.metrics.tp + patient.metrics.fn }}</td><td>{{ patient.metrics.tp }}</td>
            <td class="report-emphasis">{{ patient.metrics.fn }}</td><td>{{ patient.metrics.fp }}</td>
            <td class="report-emphasis">{{ percent(patient.metrics.recall) }}</td>
          </tr>
        </tbody>
      </table>
      <p class="report-metric-definition">再現率：人が「あり」とした画像のうち、モデルが拾えた割合</p>
      <p>人はQwenの予測を見ながら確認・修正した<br><strong>独立した最終評価ではない</strong></p>
      <p>開放型・閉鎖型の保育器が各1患者のため、保育器の種類の効果は比較できない</p>
    </template>

    <template v-else-if="view === 'examples'">
      <div class="report-example-pair">
        <figure v-for="example in examples" :key="example.id">
          <h2>{{ example.title }}</h2>
          <img :src="`/local-reference/intervention-pilot/${example.id}.png`" :alt="`患者B ${example.id} Qwen：${label(frames[example.id].qwen)} 人：${label(frames[example.id].human)}`" :data-evidence-id="example.id">
          <figcaption>患者B／{{ example.id }}<br><strong>Qwen：{{ label(frames[example.id].qwen) }}　人：{{ label(frames[example.id].human) }}</strong></figcaption>
        </figure>
      </div>
      <p class="report-example-note">同じ患者の全画面画像を掲載<br>ぼけや重なりは画像上の観察であり、見逃しの原因は未確定</p>
    </template>
  </section>
</template>
