<script setup lang="ts">
import { useSlideContext } from '@slidev/client'
import AgendaFooter from '../components/AgendaFooter.vue'
const { $page, $frontmatter } = useSlideContext()
const active = Number(String($frontmatter.sectionTitle ?? '').match(/^\s*(\d)/)?.[1] ?? 0)
</script>

<template>
  <div class="slidev-layout chapter-divider">
    <div class="chapter-divider-title"><slot /></div>
    <div class="chapter-divider-rule" aria-hidden="true" />
    <AgendaFooter :active="active" :page="$page" />
  </div>
</template>
