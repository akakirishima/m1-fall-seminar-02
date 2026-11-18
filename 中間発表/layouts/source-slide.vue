<script setup lang="ts">
import { useSlideContext } from '@slidev/client'
import AgendaFooter from '../components/AgendaFooter.vue'
const { $page, $frontmatter } = useSlideContext()
</script>

<template>
  <div class="slidev-layout source-slide">
    <header class="lecture-title"><h1>{{ $frontmatter.sourceTitle }}</h1></header>
    <div class="lecture-rule" aria-hidden="true" />
    <slot />
    <AgendaFooter :active="1" :page="$page" />
  </div>
</template>
