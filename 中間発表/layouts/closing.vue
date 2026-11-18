<script setup lang="ts">
import { useSlideContext } from '@slidev/client'
import AgendaFooter from '../components/AgendaFooter.vue'
const { $page } = useSlideContext()
</script>

<template>
  <div class="slidev-layout closing">
    <div class="closing-heading"><slot /></div>
    <div class="closing-acknowledgements"><slot name="acknowledgements" /></div>
    <div class="cover-bottom">
      <div class="cover-author"><slot name="author" /></div>
      <div class="cover-logo"><img src="/images/university-of-miyazaki-logo.png" alt="宮崎大学" /></div>
      <div class="cover-affiliation"><slot name="affiliation" /></div>
    </div>
    <AgendaFooter :active="0" :page="$page" />
  </div>
</template>
