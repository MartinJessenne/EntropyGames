<script setup>
/** Le maximum de fonctions convexes garde un seul creux ; leur minimum en a plusieurs. */
const bowls = [x => 0.55 * (x + 1.1) ** 2 + 0.15, x => 0.7 * (x - 0.2) ** 2 + 0.45, x => 0.6 * (x - 1.3) ** 2 + 0.05]
const xs = Array.from({ length: 161 }, (_, i) => -2.4 + i * 0.03)
const line = f => xs.map((x, i) => `${i ? 'L' : 'M'}${(x + 2.4) * 77} ${190 - 48 * f(x)}`).join('')
const panels = [
  { who: 'Tribun', color: 'var(--tribun)', pick: Math.max, note: 'un seul creux : on y descend' },
  { who: 'Despote', color: 'var(--despote)', pick: Math.min, note: 'plusieurs creux : on peut s’y perdre' },
]
</script>

<template>
  <div class="duel">
    <figure v-for="p in panels" :key="p.who">
      <svg viewBox="0 0 370 196" role="img" :aria-label="`${p.who} : ${p.note}`">
        <path v-for="(f, i) in bowls" :key="i" :d="line(f)" class="thin" />
        <path :d="line(x => p.pick(...bowls.map(f => f(x))))" class="thick" :stroke="p.color" />
      </svg>
      <figcaption><b :style="{ color: p.color }">{{ p.who }} prend le {{ p.who === 'Tribun' ? 'max' : 'min' }}</b><br>{{ p.note }}</figcaption>
    </figure>
  </div>
</template>

<style scoped>
.duel { display: grid; grid-template-columns: 1fr 1fr; gap: 60px; }
figure { margin: 0; }
svg { display: block; height: 160px; margin: 0 auto; }
.thin { fill: none; stroke: var(--faint); stroke-width: 1.5; }
.thick { fill: none; stroke-width: 4; }
figcaption { text-align: center; margin-top: 8px; line-height: 1.4; }
</style>
