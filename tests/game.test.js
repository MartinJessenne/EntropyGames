import assert from 'node:assert/strict'
import { existsSync, readFileSync } from 'node:fs'
import { test } from 'node:test'
import { longRunArcs, roundDown, roundUp, swapGaps, valuesUpTo, wordBrackets } from '../lib/game.js'

const read = path => JSON.parse(readFileSync(new URL(path, import.meta.url)))
const graph = read('../data/graph.json')
const clips = read('../data/clips.json')
const GOLDEN = (1 + Math.sqrt(5)) / 2
const pages = ['part1-game', 'part2-log-existence', 'part3-compute', 'annexes']
  .map(name => readFileSync(new URL(`../pages/${name}.md`, import.meta.url), 'utf8')).join('\n')

test('le jeu de l’article donne Fibonacci depuis d2 et d3, et 1 depuis la prison d1', () => {
  assert.deepEqual(valuesUpTo(graph.arcs, 5).map(v => [v.d1, v.d2, v.d3]),
    [[1, 1, 1], [1, 2, 1], [1, 3, 2], [1, 5, 3], [1, 8, 5], [1, 13, 8]])
})

test('sans la flèche d3 → t4, le nombre de trajets double à chaque tour', () => {
  const cut = graph.arcs.filter(arc => arc !== 'd3t4')
  assert.deepEqual(valuesUpTo(cut, 5).map(v => v.d2), [1, 2, 4, 8, 16, 32])
})

test('les flèches suivies à long terme sont celles que le graphe déclare optimales', () => {
  const used = new Set(['d1', 'd2'].flatMap(start => [...longRunArcs(graph.arcs, start)]))
  assert.deepEqual([...used].filter(arc => arc[0] !== 'p').sort(), [...graph.best].sort())
})

test('l’encadrement contient toujours le nombre d’or et se resserre', () => {
  const rows = wordBrackets(8)
  rows.forEach(({ low, high }) => assert.ok(low <= GOLDEN && GOLDEN <= high))
  rows.forEach(({ low, high }) => assert.ok(roundDown(low) <= GOLDEN && GOLDEN <= roundUp(high)))
  assert.ok(rows.at(-1).high - rows.at(-1).low < 0.01)
})

test('sans amortir, l’écart garde sa taille ; amorti, il s’éteint', () => {
  assert.ok(swapGaps(0, 9).every(gap => Math.abs(gap) === 1))
  assert.ok(Math.abs(swapGaps(0.25, 9).at(-1)) < 0.01)
})

test('aucune formule dans un bloc HTML d’une ligne, où elle resterait en texte brut', () => {
  assert.deepEqual(pages.split('\n').filter(line => /^<(p|div|li|td|h\d)\b.*\$/.test(line)), [])
})

test('chaque clip cité existe, avec une image fixe par arrêt', () => {
  const used = [...pages.matchAll(/<ManimClip name="(\w+)"/g)].map(match => match[1])
  assert.deepEqual([...used].sort(), Object.keys(clips).sort())
  for (const name of used) {
    assert.ok(existsSync(new URL(`../public/videos/${name}.webm`, import.meta.url)))
    clips[name].forEach((_, i) => assert.ok(existsSync(new URL(`../public/videos/${name}-${i}.png`, import.meta.url))))
  }
})

test('les durées écrites dans les notes font 25 minutes', () => {
  const talk = ['../slides.md', '../pages/part1-game.md', '../pages/part2-log-existence.md', '../pages/part3-compute.md']
    .map(path => readFileSync(new URL(path, import.meta.url), 'utf8')).join('\n')
  const spoken = [...talk.matchAll(/^\[(?:(\d+) min)?(?: ?(\d+))?(?: s)?(?: avec le tableau)?\]/gm)]
  const seconds = spoken.reduce((sum, [, min = 0, s = 0]) => sum + 60 * min + Number(s), 0)
  assert.equal(spoken.length, 25)
  assert.equal(seconds, 25 * 60)
})
