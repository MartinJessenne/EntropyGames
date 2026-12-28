<script setup>
/** L'encadrement de la croissance se referme sur φ, un essai après l'autre. Une étape par clic. */
import { useSlideContext } from '@slidev/client'
import { computed, onMounted, onUnmounted } from 'vue'
import { french, roundDown, roundUp, wordBrackets } from '../lib/game.js'

const { $clicksContext } = useSlideContext()
const key = Symbol('bracket')
const STAGES = [1, 2, 6]
onMounted(() => $clicksContext.register(key, { max: STAGES.length - 1, delta: STAGES.length - 1 }))
onUnmounted(() => $clicksContext.unregister(key))

const rows = wordBrackets(STAGES.at(-1))
const shown = computed(() => STAGES[Math.min($clicksContext.current, STAGES.length - 1)])
const at = value => 190 + (value - 0.95) * 480
const golden = (1 + Math.sqrt(5)) / 2
</script>

<template>
  <svg viewBox="0 0 880 262" role="img" aria-label="Encadrements successifs de la croissance, de plus en plus étroits autour de 1,618">
    <text x="0" y="14" class="head">essai X</text>
    <text :x="at(1)" y="14" class="head">un tour multiplie chaque coordonnée par…</text>
    <line :x1="at(golden)" :x2="at(golden)" y1="26" y2="252" class="target" />
    <text :x="at(golden) + 8" y="252" class="phi">φ</text>
    <g v-for="(row, i) in rows" :key="i" class="row" :class="{ off: i >= shown }" :transform="`translate(0 ${46 + 35 * i})`">
      <text x="0" y="6">({{ row.x.join(', ') }})</text>
      <line :x1="at(row.low)" :x2="Math.max(at(row.high), at(row.low) + 1)" y1="0" y2="0" class="bar" />
      <line v-for="end in [row.low, row.high]" :key="end" :x1="at(end)" :x2="at(end)" y1="-9" y2="9" class="bar" />
      <text :x="at(row.low) - 9" y="6" text-anchor="end">{{ french(roundDown(row.low)) }}</text>
      <text :x="at(row.high) + 9" y="6">{{ french(roundUp(row.high)) }}</text>
    </g>
  </svg>
</template>

<style scoped>
text { fill: var(--ink); font-size: 18px; font-variant-numeric: tabular-nums; }
.head { fill: var(--muted); font-size: 16px; }
.phi { font: italic 22px KaTeX_Math, serif; }
.target { stroke: var(--ink); stroke-dasharray: 3 6; stroke-width: 1.5; }
.bar { stroke: var(--ink); stroke-width: 4; }
.row { transition: opacity 0.5s; }
.off { opacity: 0; }
</style>
