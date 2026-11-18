<script setup lang="ts">
/*
 * 工程図の共通部品
 * 記号：入出力は平行四辺形（io）、処理は長方形（process）、終了は端子形（terminal）
 * 矢印は前の記号の境界から次の記号の境界までつなぐ
 *
 * PowerPoint出力：平行四辺形と矢印は alt が「pptx:」で始まる画像として出る
 * scripts/native_flow_shapes.py がそれを編集可能な図形・コネクターへ置き換える
 */
import { computed, nextTick, onBeforeUnmount, onMounted, reactive, ref } from 'vue'

type Kind = 'io' | 'process' | 'terminal'
interface FlowNode {
  text?: string
  html?: string
  kind?: Kind
  emphasis?: boolean
  grow?: number
  image?: string
  imageAlt?: string
  caption?: string
}

const props = withDefaults(defineProps<{
  nodes: FlowNode[]
  joins?: ('arrow' | 'plus')[]
  height?: number
  gap?: number
  label?: string
}>(), { height: 96, gap: 44 })

const SLANT = 22
const LINE = { normal: { fill: '#f2f2f2', line: '#777777', width: 2 }, emphasis: { fill: '#fff4eb', line: '#ed7d31', width: 3 } }
const ARROW = { color: '#555555', width: 3, head: 14, box: 24 }

const kindOf = (n: FlowNode): Kind => n.kind ?? 'process'
const joinOf = (i: number) => props.joins?.[i] ?? 'arrow'
const paint = (n: FlowNode) => (n.emphasis ? LINE.emphasis : LINE.normal)

const columns = computed(() => props.nodes
  .map((n, i) => `${n.grow ?? 1}fr${i < props.nodes.length - 1 ? ` ${props.gap}px` : ''}`)
  .join(' '))
const hasImages = computed(() => props.nodes.some(n => n.image))
const hasCaptions = computed(() => props.nodes.some(n => n.caption))

const svgUri = (svg: string) => `data:image/svg+xml;utf8,${encodeURIComponent(svg)}`

// 平行四辺形は実寸で描く（縦横別の拡大で線や傾きが変形しないように）
const nodeEls = ref<HTMLElement[]>([])
const sizes = reactive<Record<number, { w: number; h: number }>>({})
let observer: ResizeObserver | undefined
const measure = () => {
  nodeEls.value.forEach((el) => {
    if (!el) return
    const i = Number(el.dataset.index)
    sizes[i] = { w: el.offsetWidth, h: el.offsetHeight }
  })
}
onMounted(async () => {
  await nextTick()
  measure()
  observer = new ResizeObserver(measure)
  nodeEls.value.forEach(el => el && observer!.observe(el))
})
onBeforeUnmount(() => observer?.disconnect())

const slantOf = (i: number) => Math.min(SLANT, (sizes[i]?.h ?? props.height) * 0.4)

const ioSrc = (i: number) => {
  const size = sizes[i]
  if (!size) return ''
  const { w, h } = size
  const p = paint(props.nodes[i])
  const s = slantOf(i)
  const d = p.width / 2
  const pts = `${s + d},${d} ${w - d},${d} ${w - s - d},${h - d} ${d},${h - d}`
  return svgUri(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><polygon points="${pts}" fill="${p.fill}" stroke="${p.line}" stroke-width="${p.width}" stroke-linejoin="miter"/></svg>`)
}
const ioAlt = (i: number) => {
  const p = paint(props.nodes[i])
  const h = sizes[i]?.h ?? props.height
  return `pptx:parallelogram;slant=${(slantOf(i) / h).toFixed(4)};fill=${p.fill.slice(1)};line=${p.line.slice(1)};lw=${p.width}`
}

// 矢印は平行四辺形の斜辺の中点まで伸ばす
const overlap = (i: number) => (kindOf(props.nodes[i]) === 'io' ? slantOf(i) / 2 : 0)
const arrowGeom = (i: number) => {
  const left = overlap(i)
  const right = overlap(i + 1)
  const w = props.gap + left + right
  return { left, right, w }
}
const arrowSrc = (i: number) => {
  const { w } = arrowGeom(i)
  const { color, width, head, box } = ARROW
  const y = box / 2
  return svgUri(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${box}" viewBox="0 0 ${w} ${box}"><line x1="0" y1="${y}" x2="${w - head + 1}" y2="${y}" stroke="${color}" stroke-width="${width}"/><polygon points="${w - head},${y - 7} ${w},${y} ${w - head},${y + 7}" fill="${color}"/></svg>`)
}
const arrowAlt = `pptx:arrow;color=${ARROW.color.slice(1)};lw=${ARROW.width}`

const textHtml = (n: FlowNode) => n.html ?? (n.text ?? '').split('\n').map(s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]!))).join('<br>')
</script>

<template>
  <div class="flowchart" role="img" :aria-label="label" :style="{ gridTemplateColumns: columns }">
    <template v-for="(node, i) in nodes" :key="`n${i}`">
      <div
        :ref="el => { if (el) nodeEls[i] = el as HTMLElement }"
        :data-index="i"
        class="flow-node"
        :class="[`flow-${kindOf(node)}`, { 'flow-emphasis': node.emphasis }]"
        :style="{ gridColumn: i * 2 + 1, gridRow: 1, minHeight: `${height}px` }"
      >
        <img v-if="kindOf(node) === 'io' && sizes[i]" class="flow-shape" :src="ioSrc(i)" :alt="ioAlt(i)" />
        <div class="flow-text" v-html="textHtml(node)" />
      </div>
      <div
        v-if="i < nodes.length - 1"
        class="flow-join"
        :class="joinOf(i) === 'plus' ? 'flow-plus' : 'flow-arrow'"
        :style="{ gridColumn: i * 2 + 2, gridRow: 1 }"
      >
        <template v-if="joinOf(i) === 'plus'">＋</template>
        <img
          v-else
          :src="arrowSrc(i)"
          :alt="arrowAlt"
          :style="{ left: `${-arrowGeom(i).left}px`, width: `${arrowGeom(i).w}px`, height: `${ARROW.box}px`, top: `calc(50% - ${ARROW.box / 2}px)` }"
        />
      </div>
      <div v-if="hasImages" class="flow-image" :style="{ gridColumn: i * 2 + 1, gridRow: 2 }">
        <img v-if="node.image" :src="node.image" :alt="node.imageAlt ?? ''" />
      </div>
      <div v-if="hasCaptions && node.caption" class="flow-caption" :style="{ gridColumn: i * 2 + 1, gridRow: 3 }">{{ node.caption }}</div>
    </template>
  </div>
</template>

<style>
.flowchart { display: grid; align-items: stretch; column-gap: 0; row-gap: 10px; }
.flow-node { position: relative; box-sizing: border-box; display: flex; align-items: center; justify-content: center; padding: 6px 10px; color: #151515; font-size: 30px; line-height: 1.2; text-align: center; }
.flow-process, .flow-terminal { border: 2px solid #777777; background: #f2f2f2; }
.flow-terminal { border-radius: 999px; }
.flow-process.flow-emphasis, .flow-terminal.flow-emphasis { border: 3px solid #ed7d31; background: #fff4eb; }
.flow-io { padding: 6px 26px; }
.flow-emphasis { font-weight: 700; }
.flow-shape { position: absolute; inset: 0; width: 100%; height: 100%; }
.flow-text { position: relative; z-index: 1; }
.flow-join { position: relative; z-index: 2; display: flex; align-items: center; justify-content: center; }
.flow-arrow img { position: absolute; display: block; max-width: none; }
.flow-plus { color: #151515; font-size: 34px; font-weight: 700; }
.flow-image { display: flex; align-items: center; justify-content: center; }
.flow-image img { display: block; width: 100%; height: 90px; object-fit: contain; }
.flow-caption { color: #151515; font-size: 30px; line-height: 1.2; text-align: center; white-space: pre-line; }
</style>
