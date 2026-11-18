<script setup lang="ts">
import rows from '../data/reused-research-report/low-birth-weight.json'

// Rebuild the original dual-axis column/line chart from its numeric cache.
// The cached count is low-birth-weight infants, not total births.
const left = 145, right = 955, top = 35, bottom = 410
const x = (i: number) => left + (i + 0.5) * (right - left) / rows.length
const countY = (value: number) => bottom - value / 180000 * (bottom - top)
const shareY = (value: number) => bottom - value / 0.12 * (bottom - top)
const line = rows.map((row, i) => `${x(i)},${shareY(row.low_birth_weight_share)}`).join(' ')
</script>

<template>
  <svg viewBox="0 0 1096 557" class="rebuilt-birth-chart" role="img" aria-label="1951年から2023年の低出生体重児数と割合">
    <title>低出生体重児数とその割合</title>
    <desc>元PowerPointの9年分の数値から再描画　棒は低出生体重児数、折れ線は全出生に占める割合</desc>
    <g v-for="tick in [0, 30000, 60000, 90000, 120000, 150000, 180000]" :key="tick">
      <line :x1="left" :x2="right" :y1="countY(tick)" :y2="countY(tick)" stroke="#D9D9D9" />
      <text :x="left - 18" :y="countY(tick) + 10" text-anchor="end">{{ tick.toLocaleString('en-US') }}</text>
    </g>
    <g v-for="tick in [0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12]" :key="tick">
      <text :x="right + 20" :y="shareY(tick) + 10">{{ (tick * 100).toFixed(0) }}%</text>
    </g>
    <g v-for="(row, i) in rows" :key="row.year">
      <rect :x="x(i) - 17" :y="countY(row.low_birth_weight_count)" width="34" :height="bottom - countY(row.low_birth_weight_count)" fill="#b7b7b7">
        <title>{{ row.year }}年：低出生体重児数 {{ row.low_birth_weight_count.toLocaleString('en-US') }}人</title>
      </rect>
      <text :x="x(i)" y="455" text-anchor="middle">{{ row.year }}</text>
    </g>
    <polyline :points="line" fill="none" stroke="#555555" stroke-width="5" stroke-linejoin="round" />
    <circle v-for="(row, i) in rows" :key="`share-${row.year}`" :cx="x(i)" :cy="shareY(row.low_birth_weight_share)" r="4" fill="#555555">
      <title>{{ row.year }}年：低出生体重児割合 {{ (row.low_birth_weight_share * 100).toFixed(2) }}%</title>
    </circle>
    <rect x="155" y="502" width="28" height="24" fill="#b7b7b7" />
    <text x="194" y="525">低出生体重児数</text>
    <line x1="460" x2="506" y1="514" y2="514" stroke="#555555" stroke-width="5" />
    <text x="520" y="525">低出生体重児（2,500g未満）割合</text>
  </svg>
</template>

<style scoped>
.rebuilt-birth-chart { width: 100%; height: 100%; overflow: visible; }
.rebuilt-birth-chart text { fill: #151515; font-family: Meiryo, 'メイリオ', sans-serif; font-size: 30px; }
</style>
