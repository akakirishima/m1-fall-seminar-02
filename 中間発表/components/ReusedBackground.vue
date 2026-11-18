<script setup lang="ts">
import slides from '../data/reused-research-report/background-slides.json'
import LowBirthWeightChart from './LowBirthWeightChart.vue'
const props = defineProps<{ sourcePage: number }>()
const page = (slides as any)[String(props.sourcePage)]
const align = (value: string) => ({ ctr: 'center', r: 'right', just: 'justify' }[value] || 'left')
const box = (item: any) => ({ left: `${item.x}px`, top: `${item.y}px`, width: `${item.width}px`, height: `${item.height}px`, transform: item.rotation ? `rotate(${item.rotation}deg)` : undefined })
const neutralFill = (fill: string | undefined) => ({ '#F07800': '#d9d9d9', '#F79646': '#d9d9d9', '#FCDDCF': '#ededed', '#FDEFE9': '#f5f5f5' }[fill?.toUpperCase() || ''] || fill)
const accentColor = (color: string | undefined) => ({ '#0070C0': '#ed7d31', '#FF0000': '#ed7d31', '#F07800': '#ed7d31', '#FFFFFF': '#151515' }[color?.toUpperCase() || ''] || color)
const isSource = (item: any) => /^\[\d+\]/.test(item.text || '')
const run = (r: any, source = false) => ({ fontSize: `${source ? 15 : Math.max(r.size || 30, 30)}px`, fontWeight: r.bold ? '700' : '400', color: accentColor(r.color) || '#151515' })
const paragraphStyle = (p: any, source = false) => ({ textAlign: align(p.align), fontSize: `${source ? 15 : Math.max(...p.runs.map((r: any) => r.size || 30), 30)}px` })
const textStyle = (item: any) => ({ ...box(item), background: item.fill, border: item.stroke !== 'transparent' ? `${item.strokeWidth}px solid ${accentColor(item.stroke)}` : undefined,
  borderRadius: undefined,
  clipPath: item.geometry === 'rightArrow' ? 'polygon(0 25%, 50% 25%, 50% 0, 100% 50%, 50% 100%, 50% 75%, 0 75%)' : item.geometry === 'mathPlus' ? 'polygon(40% 0, 60% 0, 60% 40%, 100% 40%, 100% 60%, 60% 60%, 60% 100%, 40% 100%, 40% 60%, 0 60%, 0 40%, 40% 40%)' : undefined,
  justifyContent: item.anchor === 'ctr' ? 'center' : item.anchor === 'b' ? 'flex-end' : 'flex-start',
  alignItems: item.anchor === 'ctr' ? 'center' : undefined,
  padding: `${item.insets?.tIns ?? 0}px ${item.insets?.rIns ?? 0}px ${item.insets?.bIns ?? 0}px ${item.insets?.lIns ?? 0}px` })
const pictureStyle = (item: any) => {
  if (/image1[012]\.svg$/.test(item.src || '')) return { width: '100%', height: '100%', left: '0', top: '0', objectFit: 'contain' as const }
  const c = item.crop || {}, w = 1 - (c.l || 0) - (c.r || 0), h = 1 - (c.t || 0) - (c.b || 0)
  return { width: `${100 / w}%`, height: `${100 / h}%`, left: `${-(c.l || 0) / w * 100}%`, top: `${-(c.t || 0) / h * 100}%`, transform: `scale(${item.flipH ? -1 : 1}, ${item.flipV ? -1 : 1})` }
}
const cellWidth = (item: any, col: number, span: number) => item.columns.slice(col, col + span).reduce((a: number, b: number) => a + b, 0)
const cellTop = (item: any, row: number) => item.rows.slice(0, row).reduce((sum: number, r: any) => sum + r.height, 0)
const cellHeight = (item: any, row: number, span: number) => item.rows.slice(row, row + span).reduce((sum: number, r: any) => sum + r.height, 0)
</script>

<template>
  <div class="reused-background" :aria-label="`2026年10月19日資料の${sourcePage}ページを流用`">
    <template v-for="(item, index) in page.objects" :key="index">
      <LowBirthWeightChart v-if="item.kind === 'chart'" class="reused-object" :style="box(item)" />
      <div v-else-if="item.kind === 'pic'" class="reused-object reused-picture" :style="{ ...box(item), borderRadius: item.geometry === 'ellipse' ? '50%' : undefined }">
        <img :src="item.src" alt="過去の研究報告で使用した画像" :style="pictureStyle(item)" />
      </div>
      <div v-else-if="item.kind === 'sp'" class="reused-object reused-text" :class="{ 'reused-source': isSource(item), 'nicu-terms': sourcePage === 5 && index === 1, 'nicu-admission': sourcePage === 5 && item.text?.startsWith('低出生体重児など'), 'nicu-problem': sourcePage === 5 && item.text === '課題' }" :style="{ ...textStyle(item), background: neutralFill(item.fill) }">
        <p v-for="(p, pi) in item.paragraphs" :key="pi" :style="paragraphStyle(p, isSource(item))"><span v-if="p.bullet">{{ p.bullet }} </span><span v-for="(r, ri) in p.runs" :key="ri" :style="run(r, isSource(item))">{{ r.text.replaceAll('。', '') }}</span></p>
      </div>
      <div v-else-if="item.kind === 'table'" class="reused-object reused-table" :style="box(item)">
        <template v-for="(row, rowIndex) in item.rows" :key="rowIndex">
          <template v-for="(cell, colIndex) in row.cells" :key="colIndex">
            <div v-if="!cell.merged" class="reused-cell" :style="{
              left: `${cellWidth(item, 0, colIndex)}px`, top: `${cellTop(item, rowIndex)}px`,
              width: `${cellWidth(item, colIndex, cell.gridSpan)}px`, height: `${cellHeight(item, rowIndex, cell.rowSpan)}px`,
              background: neutralFill(cell.fill || (rowIndex === 0 ? '#F79646' : rowIndex % 2 ? '#FCDDCF' : '#FDEFE9')),
              justifyContent: cell.anchor === 'ctr' ? 'center' : cell.anchor === 'b' ? 'flex-end' : 'flex-start',
              alignItems: cell.anchor === 'ctr' ? 'center' : undefined
            }">
              <p v-for="(p, pi) in cell.paragraphs" :key="pi" :style="paragraphStyle(p)"><span v-if="p.bullet">{{ p.bullet }} </span><span v-for="(r, ri) in p.runs" :key="ri" :style="run(r)">{{ r.text }}</span></p>
            </div>
          </template>
        </template>
      </div>
    </template>
    <p v-if="sourcePage === 5" class="reused-staffing-note">※図中の3名はNICUの<br>看護配置を示す</p>
  </div>
</template>

<style scoped>
.reused-background { position: absolute; inset: 0; font-family: Meiryo, 'メイリオ', sans-serif; color: #151515; }
.reused-object { position: absolute; box-sizing: border-box; }
.reused-text { display: flex; flex-direction: column; overflow: visible; }
.reused-text p, .reused-cell p { margin: 0; padding: 0; white-space: pre-wrap; font-family: inherit; font-size: 30px; line-height: 1.05; }
.reused-picture { overflow: hidden; }
.reused-picture img { position: absolute; max-width: none; max-height: none; object-fit: fill; }
.reused-cell { position: absolute; box-sizing: border-box; display: flex; flex-direction: column; padding: 5px 8px; border: 1px solid white; overflow: hidden; }
.reused-staffing-note { position: absolute; top: 360px; left: 700px; margin: 0; font-size: 30px; line-height: 1.2; color: #656565; width: 445px; }
.reused-text.nicu-terms { width: 710px !important; top: 106px !important; height: 140px !important; }
.nicu-terms p { white-space: normal; }
.reused-text.nicu-admission { top: 240px !important; height: 75px !important; }
.reused-text.nicu-problem { top: 320px !important; }
</style>
