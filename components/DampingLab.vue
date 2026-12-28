<script setup>
/** Régler θ et voir l'écart de l'échange (x2, x1) s'éteindre, ou non. */
import { computed, ref } from 'vue'
import { french, swapGaps } from '../lib/game.js'

const theta = ref(0)
const gaps = computed(() => swapGaps(theta.value, 14))
const px = k => 46 + 54 * k
const py = gap => 125 - 98 * gap
const path = computed(() => gaps.value.map((gap, k) => `${k ? 'L' : 'M'}${px(k)} ${py(gap)}`).join(''))
const factor = computed(() => Math.abs(2 * theta.value - 1))
</script>

<template>
  <div>
    <svg viewBox="0 0 860 262" role="img" aria-label="Écart entre les deux coordonnées à chaque itération">
      <line x1="30" x2="830" y1="125" y2="125" class="axis" />
      <text x="8" y="31">1</text><text x="8" y="131">0</text><text x="0" y="229">−1</text>
      <text x="830" y="258" text-anchor="end">itération</text>
      <path :d="path" class="trace" :class="{ stuck: factor === 1 }" />
      <circle v-for="(gap, k) in gaps" :key="k" :cx="px(k)" :cy="py(gap)" r="5.5" class="dot" :class="{ stuck: factor === 1 }" />
    </svg>
    <label @click.stop>
      <span>θ = {{ french(theta) }}</span>
      <input v-model.number="theta" type="range" min="0" max="0.95" step="0.05" @keydown.stop>
      <span class="out">écart multiplié par {{ french(2 * theta - 1).replace('-', '−') }}</span>
    </label>
  </div>
</template>

<style scoped>
text { fill: var(--muted); font-size: 16px; }
.axis { stroke: var(--faint); stroke-width: 1.5; }
.trace { fill: none; stroke: var(--ink); stroke-width: 2.5; }
.trace.stuck { stroke: var(--trouble); }
.dot { fill: var(--ink); }
.dot.stuck { fill: var(--trouble); }
label { display: grid; grid-template-columns: 90px 1fr 290px; gap: 22px; align-items: center; font-size: 20px; font-variant-numeric: tabular-nums; }
input { accent-color: var(--ink); height: 28px; }
.out { text-align: right; }
</style>
