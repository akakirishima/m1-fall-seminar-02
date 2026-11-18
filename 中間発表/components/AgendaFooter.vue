<script setup lang="ts">
defineProps<{ active: number; page: number | string }>()
const items = ['研究背景と目的', '英論①', '英論②', '研究報告', '今後の展望']
</script>

<template>
  <footer class="agenda-progress" aria-label="発表の目次">
    <ol>
      <li v-for="(item, index) in items" :key="item" :class="{ current: active === index + 1 }">
        {{ item }}
      </li>
    </ol>
    <div class="agenda-progress-credit"><span>Hiroki Matsumoto,</span><span>University of Miyazaki</span></div>
    <span class="agenda-progress-page">{{ page }}</span>
  </footer>
</template>
