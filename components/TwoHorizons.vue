<script setup>
/**
 * Six tours pile : une chaîne de problèmes différents. Six tours en moyenne, arrêtés par un dé : une boucle sur le même
 * problème. Le nombre dans une case est le nombre de tours qui restent, en moyenne pour le dé.
 */
const TURNS = 6
const chain = Array.from({ length: TURNS }, (_, i) => ({ left: TURNS - i, x: 62 * i }))
</script>

<template>
  <div class="horizons">
    <figure>
      <h2>{{ TURNS }} tours pile</h2>
      <svg viewBox="0 0 424 114" role="img" aria-label="Tours restants : 6, puis 5, 4, 3, 2, 1, puis la fin">
        <defs>
          <marker id="horizon-tip" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M0 0 L10 5 L0 10 z" />
          </marker>
        </defs>
        <text x="0" y="46" class="muted">tours restants</text>
        <g v-for="{ left, x } in chain" :key="left" :transform="`translate(${x} 62)`">
          <rect width="38" height="44" rx="6" />
          <text x="19" y="29" text-anchor="middle" class="count">{{ left }}</text>
          <line x1="41" y1="22" x2="58" y2="22" />
        </g>
        <text :x="62 * TURNS + 3" y="90">fin</text>
      </svg>
      <p>À chaque tour, <strong>un autre problème</strong>.</p>
    </figure>
    <figure v-click="1">
      <h2>Après chaque tour, un dé : le 6 arrête tout</h2>
      <svg viewBox="0 0 424 114" role="img" aria-label="Tours restants : 6 en moyenne ; sans 6 au dé, on revient à la même case ; avec un 6, c'est la fin">
        <text x="0" y="82" class="muted">tours restants,</text>
        <text x="0" y="102" class="muted">en moyenne</text>
        <path d="M166 60 C196 -2 108 -2 138 58" class="loop" />
        <text x="190" y="32">pas de 6 : on recommence</text>
        <rect x="133" y="62" width="38" height="44" rx="6" class="same" />
        <text x="152" y="91" text-anchor="middle" class="count dark">{{ TURNS }}</text>
        <line x1="176" y1="84" x2="282" y2="84" />
        <text x="227" y="76" text-anchor="middle">un 6</text>
        <text x="292" y="90">fin</text>
      </svg>
      <p>Le dé oublie tout : <strong>toujours le même problème</strong>.</p>
    </figure>
  </div>
</template>

<style scoped>
.horizons { margin-top: 8px; display: grid; grid-template-columns: 1fr 1fr; gap: 40px; }
figure { margin: 0; }
.slidev-layout h2 { margin: 0; font: 600 21px/1.2 var(--display); white-space: nowrap; }
.slidev-layout figure p { margin: 6px 0 0; font-size: 20px; }
svg { display: block; width: 100%; overflow: visible; }
text { fill: var(--ink); font-size: 18px; }
.muted { fill: var(--muted); font-size: 16px; }
.count { font-size: 21px; font-weight: 600; font-variant-numeric: tabular-nums; }
.dark { fill: var(--bg); }
rect { fill: none; stroke: var(--ink); stroke-width: 2; }
rect.same { fill: var(--ink); }
line, .loop { fill: none; stroke: var(--muted); stroke-width: 2; marker-end: url(#horizon-tip); }
marker path { fill: var(--muted); }
</style>
