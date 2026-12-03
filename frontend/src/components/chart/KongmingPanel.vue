<script setup lang="ts">
import { computed } from 'vue'
import type { KongmingChart } from '@/api/chartKinds'
import { isEn } from '@/i18n/terms'

const props = defineProps<{ chart: KongmingChart }>()

const poemLines = computed(() => props.chart.lot.poem.match(/[^，。；]+[，。；]?/g) ?? [])

const toneClass = computed(() => {
  const tone = props.chart.reading.tone
  if (tone.includes('吉')) return 'chip--primary'
  if (tone.includes('凶')) return 'chip--accent'
  return ''
})
</script>

<template>
  <div class="space-y-3">
    <section class="border-t border-line-strong pt-3">
      <div class="flex items-baseline justify-between gap-2">
        <p class="font-serif text-[20px]">{{ isEn() ? `Lot #${chart.lot.number}` : `第 ${chart.lot.number} 签` }}</p>
        <span class="chip shrink-0" :class="toneClass">{{ chart.lot.fortune }}</span>
      </div>
      <p class="mt-1 text-[12px] text-ink-2">
        {{ chart.lot.palace }} · {{ chart.lot.hexagram }} → {{ chart.lot.changed }}
        <span class="text-muted">（{{ chart.lot.line }}）</span>
      </p>
      <p v-if="chart.question" class="mt-1.5 text-[12px] leading-[1.6] text-muted">
        {{ isEn() ? 'Question: ' : '所问：' }}{{ chart.question }}
      </p>
    </section>

    <section class="border-y border-line px-4 py-5">
      <p class="text-[13px] text-muted">{{ isEn() ? 'Oracle Poem' : '签文' }}</p>
      <div class="mt-2 space-y-1 text-center font-serif text-[18px] leading-[1.9] tracking-[0.06em]">
        <p v-for="(line, i) in poemLines" :key="i">{{ line }}</p>
      </div>
    </section>

    <section class="space-y-2 border-l-2 border-line-strong py-1 pl-3">
      <div class="flex flex-wrap items-center gap-1.5">
        <span class="text-[13px]">{{ isEn() ? 'Tone · ' : '基调 · ' }}{{ chart.reading.tone }}</span>
        <span v-for="k in chart.reading.keywords" :key="k" class="chip">{{ k }}</span>
      </div>
      <p class="text-[13px] leading-[1.7] text-ink-2">{{ chart.reading.advice }}</p>
    </section>

    <section class="border-t border-line pt-3">
      <p class="text-[13px] text-muted">{{ isEn() ? 'Derivation' : '取签过程' }}</p>
      <p class="mt-1 text-[12px] leading-[1.7]">{{ chart.calculation.detail }}</p>
    </section>

    <p class="px-1 text-[13px] leading-[1.6] text-muted">{{ chart.disclaimer }}</p>
  </div>
</template>
