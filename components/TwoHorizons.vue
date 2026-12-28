<script setup>
/** Deux façons de jouer longtemps : k tours exactement, ou un arrêt possible après chaque tour. */
const k = 10
const survive = n => (1 - 1 / k) ** n
</script>

<template>
  <svg viewBox="0 0 880 126" role="img" aria-label="Dix tours pleins, puis des tours de moins en moins probables">
    <text x="0" y="33">k tours</text>
    <circle v-for="n in k" :key="n" :cx="250 + 25 * (n - 1)" cy="27" r="8.5" class="turn" />
    <text x="0" y="98">arrêt au hasard, proba 1/k</text>
    <circle v-for="n in 25" :key="n" :cx="250 + 25 * (n - 1)" cy="92" r="8.5" class="turn" :opacity="survive(n - 1)" />
  </svg>
</template>

<style scoped>
text { fill: var(--ink); font-size: 18px; }
.turn { fill: var(--ink); }
</style>
