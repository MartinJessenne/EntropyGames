<script setup>
/** Le graphe du jeu, résolu en direct. Retirer la flèche d3 → t4 prive Despote de son meilleur coup. */
import { computed, ref } from 'vue'
import graph from '../data/graph.json'
import { longRunArcs, valuesUpTo } from '../lib/game.js'

const ARROW = 'd3t4'
const removed = ref(false)
const arcs = computed(() => removed.value ? graph.arcs.filter(arc => arc !== ARROW) : graph.arcs)
const used = computed(() => longRunArcs(arcs.value, 'd2'))
const counts = computed(() => valuesUpTo(arcs.value, 6).map(v => v.d2))
const factor = computed(() => removed.value ? '2' : '1,618…')

const x = { d: 40, t: 200, p: 360, e: 520 }
const y = {
  d1: 38, d2: 118, d3: 198, t1: 24, t2: 92, t3: 160, t4: 228, p1: 24, p2: 92, p3: 160, p4: 228, e1: 38, e2: 118, e3: 198,
}
const color = { d: 'var(--despote)', t: 'var(--tribun)', p: 'var(--peuple)', e: 'var(--despote)' }

const lines = computed(() => graph.arcs.map((arc) => {
  const [from, to] = [arc.slice(0, 2), arc[2] === 'd' ? `e${arc[3]}` : arc.slice(2)]
  const [x1, y1, x2, y2] = [x[from[0]], y[from], x[to[0]], y[to]]
  const length = Math.hypot(x2 - x1, y2 - y1)
  const [ux, uy] = [(x2 - x1) / length, (y2 - y1) / length]
  return {
    arc, from, x1: x1 + 19 * ux, y1: y1 + 19 * uy, x2: x2 - 25 * ux, y2: y2 - 25 * uy,
    on: used.value.has(arc), cut: removed.value && arc === ARROW,
  }
}))
</script>

<template>
  <div class="game">
    <svg viewBox="0 0 560 254" role="img" aria-label="Graphe du jeu, avec les flèches suivies depuis d2">
      <defs>
        <marker v-for="role in ['d', 't', 'p', 'off']" :id="`tip-${role}`" :key="role" viewBox="0 0 10 10" refX="4" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto">
          <path d="M0 0 10 5 0 10z" :fill="color[role] ?? 'var(--faint)'" />
        </marker>
      </defs>
      <line
        v-for="l in lines" :key="l.arc" v-bind="{ x1: l.x1, y1: l.y1, x2: l.x2, y2: l.y2 }"
        :stroke="l.on ? color[l.from[0]] : 'var(--faint)'" :stroke-width="l.on ? 3 : 1.5"
        :stroke-dasharray="l.cut ? '3 7' : undefined" :marker-end="`url(#tip-${l.on ? l.from[0] : 'off'})`" :opacity="l.cut ? 0.7 : 1"
      />
      <g v-for="(cy, name) in y" :key="name" :stroke="color[name[0]]">
        <rect v-if="name[0] === 'p'" :x="x.p - 16" :y="cy - 16" width="32" height="32" rx="5" class="node" />
        <circle v-else :cx="x[name[0]]" :cy="cy" r="17" class="node" />
        <text :x="x[name[0]]" :y="cy + 5.5" :fill="color[name[0]]" class="label">{{ name[0] === 'e' ? 'd' : name[0] }}<tspan dy="4" class="index">{{ name[1] }}</tspan></text>
      </g>
    </svg>
    <div class="side">
      <button type="button" @click.stop="removed = !removed">
        {{ removed ? 'Remettre' : 'Retirer' }} la flèche d₃ → t₄
      </button>
      <p class="tag">Trajets depuis d₂</p>
      <p class="counts">{{ counts.slice(1).join('  ') }}</p>
      <p class="factor" :class="{ hot: removed }">×&#8239;{{ factor }}</p>
      <p class="tag">par tour</p>
    </div>
  </div>
</template>

<style scoped>
.game { display: grid; grid-template-columns: 1fr 230px; gap: 34px; align-items: center; }
.node { fill: var(--bg); stroke-width: 2; }
.label { text-anchor: middle; font: italic 17px KaTeX_Math, serif; stroke: none; }
line { transition: stroke 0.3s; }
/* Une classe, car UnoCSS lirait l'attribut font-size comme une taille à lui. */
.index { font-size: 12px; }
button { font: inherit; font-size: 16px; font-weight: 600; color: var(--bg); background: var(--despote); border: 0; border-radius: 6px; padding: 9px 14px; margin-bottom: 22px; cursor: pointer; white-space: nowrap; }
button:focus-visible { outline: 3px solid var(--ink); outline-offset: 2px; }
.tag { margin: 0; color: var(--muted); font-size: 16px; }
.counts { margin: 2px 0 14px; font-size: 21px; white-space: pre; font-variant-numeric: tabular-nums; }
.factor { margin: 0; font: 700 44px/1.1 var(--display); }
</style>
