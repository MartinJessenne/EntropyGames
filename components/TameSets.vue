<script setup>
/** Où une fonction change de signe : une infinité de points qui s'accumulent en 0, ou un nombre fini d'intervalles. */
const left = 20
const width = 370
const zeros = Array.from({ length: 9 }, (_, n) => left + width * Math.exp(-Math.PI * n / 6))
const spans = [[0.02, 0.2], [0.34, 0.52], [0.8, 0.98]]
</script>

<template>
  <svg viewBox="0 0 860 74" role="img" aria-label="À gauche, une infinité de points qui s'accumulent en zéro ; à droite, trois intervalles">
    <g>
      <line :x1="left" :x2="left + width" y1="26" y2="26" class="axis" />
      <circle v-for="z in zeros" :key="z" :cx="z" cy="26" r="5" class="wild" />
      <text :x="left - 2" y="34" class="dots">…</text>
      <text :x="left" y="66">s’annule une infinité de fois : exclu</text>
    </g>
    <g transform="translate(450 0)">
      <line :x1="left" :x2="left + width" y1="26" y2="26" class="axis" />
      <line v-for="[a, b] in spans" :key="a" :x1="left + width * a" :x2="left + width * b" y1="26" y2="26" class="tame" />
      <text :x="left" y="66">un nombre fini d’intervalles : permis</text>
    </g>
  </svg>
</template>

<style scoped>
.axis { stroke: var(--faint); stroke-width: 2; }
.wild { fill: var(--trouble); }
.tame { stroke: var(--ink); stroke-width: 9; stroke-linecap: round; }
text { fill: var(--muted); font-size: 18px; }
.dots { fill: var(--trouble); font-size: 24px; text-anchor: end; }
</style>
