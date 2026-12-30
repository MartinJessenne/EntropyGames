import assert from 'node:assert/strict'
import { existsSync, readFileSync } from 'node:fs'
import { test } from 'node:test'
import { discounted, entropy, longRunArcs, prisonOrWords, roundDown, roundUp, swapGaps, switchRate, valuesUpTo, walker, wordBrackets } from '../lib/game.js'
import { readNotes, spokenWords } from '../lib/notes.js'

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

test('à pile ou face, trois mots sortent deux fois plus souvent ; avec sa part des mots, chacun a la même chance', () => {
  const coin = walker(3, true)
  assert.deepEqual(coin.words, ['AAA', 'AAB', 'ABA', 'BAA', 'BAB'])
  assert.deepEqual(coin.chances, [1 / 8, 1 / 8, 1 / 4, 1 / 4, 1 / 4])
  const fair = walker(3, false)
  assert.deepEqual(fair.choices.get('A'), [3, 5])
  fair.chances.forEach(chance => assert.ok(Math.abs(chance - 1 / 5) < 1e-12))
  assert.ok(entropy(coin.chances) < entropy(fair.chances))
  assert.ok(Math.abs(entropy(fair.chances) - Math.log2(5)) < 1e-12)
})

test('le gain par tour d’une partie arrêtée au hasard tend vers log φ quand le taux d’arrêt tend vers 0', () => {
  const gaps = [1 / 6, 1 / 60, 1 / 600].map(rate => Math.abs(rate * discounted(graph.arcs, rate).d3 - Math.log(GOLDEN)))
  assert.ok(gaps[0] > gaps[1] && gaps[1] > gaps[2] && gaps[2] < 0.001)
})

test('Despote laisse jouer dans une partie courte, enferme dans une partie longue, et ne change d’avis qu’une fois', () => {
  const rate = switchRate(graph.arcs)
  for (let i = 1; i <= 100; i++) {
    const { prison, words } = prisonOrWords(graph.arcs, i / 100)
    assert.equal(prison < words, i / 100 < rate)
  }
  assert.equal(rate.toFixed(2), '0.44')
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
  const notes = readNotes()
  assert.equal(notes.length, 25)
  assert.equal(notes.reduce((sum, { seconds }) => sum + seconds, 0), 25 * 60)
})

test('chaque texte se dit dans sa durée, à 150 mots par minute au plus', () => {
  const tooLong = readNotes().filter(({ seconds, text }) => 60 * spokenWords(text).length / seconds > 150)
  assert.deepEqual(tooLong.map(({ title }) => title), [])
})
