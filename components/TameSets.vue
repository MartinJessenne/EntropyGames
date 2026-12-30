<script setup>
/**
 * L'ensemble des λ où une courbe dépasse un niveau, posé sur l'axe : une infinité de morceaux si elle oscille
 * sans fin, un nombre fini si elle est sage. Les bords des morceaux sont les zéros exacts des deux courbes.
 */
const WIDTH = 384
const LEVEL = 44
const HEIGHT = 35
const AXIS = 114

const wild = s => Math.sin(6 * Math.log(s))
const wildPieces = Array.from({ length: 14 }, (_, i) => [Math.exp(-Math.PI * (i + 1) / 3), Math.exp(-Math.PI * (i + 1) / 3 + Math.PI / 6)])

// Polynôme de Tchebychev de degré 5, lu à partir d'un de ses sommets : la courbe arrive à plat en 0.
const START = Math.cos(2 * Math.PI / 5)
const tame = (s) => {
  const t = START - (1 + START) * s
  return 16 * t ** 5 - 20 * t ** 3 + 5 * t
}
const zero = n => (START - Math.cos(n * Math.PI / 10)) / (1 + START)
const tamePieces = [[0, zero(5)], [zero(7), zero(9)]]

const trace = (f, xs) => xs.map((s, i) => `${i ? 'L' : 'M'}${(WIDTH * s).toFixed(2)} ${(LEVEL - HEIGHT * f(s)).toFixed(2)}`).join('')
const dense = Array.from({ length: 1400 }, (_, i) => Math.exp(-7 * (1 - i / 1399)))
const even = Array.from({ length: 200 }, (_, i) => i / 199)

const panels = [
  { name: 'wild', path: trace(wild, dense), pieces: wildPieces, note: 'une infinité de morceaux : exclu' },
  { name: 'tame', path: trace(tame, even), pieces: tamePieces, note: 'un nombre fini de morceaux : permis' },
]
</script>

<template>
  <svg viewBox="0 0 888 150" role="img" aria-label="Les λ où la courbe dépasse un niveau : une infinité de morceaux à gauche, deux à droite">
    <g v-for="(p, i) in panels" :key="p.name" :class="p.name" :transform="`translate(${20 + 460 * i} 0)`">
      <rect v-for="[a, b] in p.pieces" :key="a" :x="WIDTH * a" :width="WIDTH * (b - a)" y="4" :height="AXIS - 4" class="band" />
      <line x1="0" :x2="WIDTH" :y1="LEVEL" :y2="LEVEL" class="level" />
      <path :d="p.path" class="curve" />
      <line x1="0" :x2="WIDTH" :y1="AXIS" :y2="AXIS" class="axis" />
      <line v-for="[a, b] in p.pieces" :key="b" :x1="WIDTH * a" :x2="WIDTH * b" :y1="AXIS" :y2="AXIS" class="piece" />
      <text x="0" y="144" text-anchor="middle">0</text>
      <text :x="WIDTH / 2" y="144" text-anchor="middle" class="note">{{ p.note }}</text>
      <text :x="WIDTH" y="144" text-anchor="middle" class="lambda">λ</text>
    </g>
  </svg>
</template>

<style scoped>
svg { display: block; width: 100%; }
text { fill: var(--muted); font-size: 17px; }
.note { fill: var(--ink); font-size: 18px; }
.lambda { font-style: italic; }
.axis { stroke: var(--faint); stroke-width: 2; }
.level { stroke: var(--muted); stroke-width: 1.5; stroke-dasharray: 4 6; }
.curve { fill: none; stroke: var(--ink); stroke-width: 2.5; stroke-linejoin: round; }
.piece { stroke: var(--ink); stroke-width: 9; }
.band { fill: var(--ink); opacity: 0.09; }
.wild .curve, .wild .piece { stroke: var(--trouble); }
.wild .band { fill: var(--trouble); }
</style>
