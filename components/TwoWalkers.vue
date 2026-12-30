<script setup>
/** Les cinq mots de trois lettres, tirés par deux marcheurs : à pile ou face, puis en donnant à chaque lettre sa part. */
import { entropy, french, walker } from '../lib/game.js'

const LENGTH = 3
const ROW = 45
const COLUMN = 74
const BAR = 420 // largeur d'une barre de probabilité 1

function panel(coin) {
  const { words, choices, chances } = walker(LENGTH, coin)
  const at = (prefix) => {
    const rows = words.flatMap((word, i) => word.startsWith(prefix) ? [i] : [])
    return { x: 12 + COLUMN * prefix.length, y: 24 + ROW * (rows[0] + rows.at(-1)) / 2 }
  }
  const nodes = [...choices].map(([prefix, [top, bottom]]) => {
    const from = at(prefix.slice(0, -1))
    const to = at(prefix)
    const slope = Math.abs(to.y - from.y) / 4 // une flèche raide pousse sa fraction plus loin
    const labelY = (from.y + to.y) / 2 + (to.y < from.y ? -4 - slope : 16 + slope)
    return { prefix, letter: prefix.at(-1), from, to, label: bottom > 1 ? `${top}/${bottom}` : '', labelY }
  })
  const highest = Math.max(...chances)
  const bars = words.map((word, i) => ({
    word, y: at(word).y, width: BAR * chances[i], label: `1/${Math.round(1 / chances[i])}`,
    tooLikely: chances[i] > 1.01 / words.length && chances[i] === highest,
  }))
  return { nodes, bars, bits: french(entropy(chances)), root: at('') }
}

const panels = [
  { ...panel(true), title: 'À pile ou face', verdict: 'Trois mots sortent deux fois plus souvent : on les devine mieux.' },
  { ...panel(false), title: 'À chaque lettre, sa part des mots', verdict: 'Tous les mots ont la même chance : on ne peut pas faire plus imprévisible.', best: true },
]
</script>

<template>
  <div class="walkers">
    <figure v-for="(p, i) in panels" :key="p.title" :class="{ later: i && $clicks < 2 }">
      <h2>{{ p.title }}</h2>
      <svg viewBox="0 0 424 230" role="img" :aria-label="`${p.title} : ${p.bars.map(b => `${b.word} ${b.label}`).join(', ')}`">
        <g v-for="n in p.nodes" :key="n.prefix">
          <line :x1="n.from.x" :y1="n.from.y" :x2="n.to.x" :y2="n.to.y" class="edge" />
          <text :x="(n.from.x + n.to.x) / 2 - 2" :y="n.labelY" class="share">{{ n.label }}</text>
        </g>
        <circle :cx="p.root.x" :cy="p.root.y" r="5" class="root" />
        <g v-for="n in p.nodes" :key="n.prefix" :class="n.letter">
          <circle :cx="n.to.x" :cy="n.to.y" r="13" />
          <text :x="n.to.x" :y="n.to.y + 5.5" class="letter">{{ n.letter }}</text>
        </g>
        <g v-click="i ? 2 : 1">
          <g v-for="b in p.bars" :key="b.word" :class="{ likely: b.tooLikely }">
            <rect x="264" :y="b.y - 11" :width="b.width" height="22" rx="3" />
            <text :x="264 + b.width + 9" :y="b.y + 6">{{ b.label }}</text>
          </g>
        </g>
      </svg>
      <p v-click="i ? 2 : 1">{{ p.verdict }}<br><span class="muted">Imprévisibilité : {{ p.bits }} bits{{ p.best ? ' = log₂ 5' : '' }}</span></p>
    </figure>
  </div>
</template>

<style scoped>
.walkers { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; }
figure { margin: 0; transition: opacity 0.35s ease; }
.later { opacity: 0; }
.slidev-layout h2 { margin: 0 0 6px; font: 600 23px/1.2 var(--display); }
.slidev-layout figure p { margin: 6px 0 0; font-size: 19px; }
svg { display: block; width: 100%; }
text { fill: var(--ink); font-size: 17px; font-variant-numeric: tabular-nums; }
.edge { stroke: var(--faint); stroke-width: 2; }
.share { fill: var(--muted); font-size: 16px; text-anchor: middle; }
.root { fill: var(--muted); }
.letter { font-size: 16px; font-weight: 600; text-anchor: middle; }
.A circle { fill: var(--ink); }
.A .letter { fill: var(--bg); }
.B circle { fill: var(--bg); stroke: var(--ink); stroke-width: 2; }
rect { fill: var(--ink); }
.likely rect { fill: var(--trouble); }
</style>
