<script setup>
/** Un choix de Despote dont le meilleur côté dépend de la durée de la partie ; le taux où il change est calculé. */
import graph from '../data/graph.json'
import { french, switchRate } from '../lib/game.js'

const rate = switchRate(graph.arcs)
const LEFT = 14
const at = value => LEFT + 860 * value
const pieces = [
  { from: 0, to: rate, label: 'enfermer', kind: 'first' },
  { from: rate, to: 1, label: 'laisser jouer', kind: 'second' },
]
</script>

<template>
  <svg viewBox="0 0 888 92" role="img" :aria-label="`Enfermer est le meilleur choix pour λ inférieur à ${french(rate)}, laisser jouer au-dessus`">
    <g v-for="p in pieces" :key="p.label" :class="p.kind">
      <rect :x="at(p.from) + 2" y="4" :width="at(p.to) - at(p.from) - 4" height="44" rx="5" />
      <text :x="(at(p.from) + at(p.to)) / 2" y="33" text-anchor="middle">{{ p.label }}</text>
    </g>
    <text :x="LEFT" y="78" class="small">λ → 0 : partie très longue</text>
    <text :x="at(rate)" y="78" class="small" text-anchor="middle">{{ french(rate) }}</text>
    <text :x="at(1)" y="78" class="small" text-anchor="end">λ = 1 : un seul tour</text>
  </svg>
</template>

<style scoped>
svg { display: block; width: 100%; }
rect { fill: none; stroke: var(--despote); stroke-width: 2; }
.first rect { fill: var(--despote); }
text { fill: var(--ink); font-size: 20px; font-weight: 600; }
.first text { fill: var(--bg); }
.small { fill: var(--muted); font-size: 16px; font-weight: 400; }
</style>
