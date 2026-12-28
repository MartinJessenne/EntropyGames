<script setup>
/** Chaque paire de choix fixes est la meilleure sur quelques intervalles de taux ; près de 0, il n'en reste qu'une. */
const cuts = [0, 0.27, 0.42, 0.5, 0.74, 1]
const pairs = ['A', 'B', 'C', 'B', 'D']
const at = value => 20 + 800 * value
</script>

<template>
  <svg viewBox="0 0 860 104" role="img" aria-label="L'axe des taux découpé en cinq intervalles, une seule paire de choix près de zéro">
    <g v-for="(pair, i) in pairs" :key="i">
      <rect :x="at(cuts[i]) + 2" y="8" :width="at(cuts[i + 1]) - at(cuts[i]) - 4" height="46" rx="5" :class="{ first: i === 0 }" />
      <text :x="(at(cuts[i]) + at(cuts[i + 1])) / 2" y="38" text-anchor="middle" :class="{ dark: i === 0 }">{{ i === 0 ? 'toujours la paire A' : pair }}</text>
    </g>
    <text x="20" y="86" class="small">λ → 0 : partie très longue</text>
    <text x="820" y="86" class="small" text-anchor="end">λ = 1 : un seul tour</text>
  </svg>
</template>

<style scoped>
rect { fill: none; stroke: var(--faint); stroke-width: 2; }
rect.first { fill: var(--ink); stroke: var(--ink); }
text { fill: var(--ink); font-size: 18px; }
text.dark { fill: var(--bg); font-weight: 600; }
text.small { fill: var(--muted); font-size: 16px; }
</style>
