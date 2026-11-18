<script setup lang="ts">
import { useSlideContext } from '@slidev/client'
import AgendaFooter from '../components/AgendaFooter.vue'
const { $page, $frontmatter, $slidev } = useSlideContext()
const active = Number(String($frontmatter.sectionTitle ?? '').match(/^\s*(\d)/)?.[1] ?? 0)
</script>

<template>
  <div class="slidev-layout lecture" :class="$frontmatter.class">
    <header class="lecture-title"><slot /></header>
    <div class="lecture-rule" aria-hidden="true" />
    <main class="lecture-content"><slot name="content" /></main>
    <div v-if="$slots.summary" class="lecture-summary"><slot name="summary" /></div>
    <div v-if="$slots.source" class="lecture-source"><slot name="source" /></div>
    <AgendaFooter :active="active" :page="$frontmatter.slideId ?? $page" />
  </div>
</template>
