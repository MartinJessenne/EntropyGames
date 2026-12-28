/** Le jeu de l'exemple (data/graph.json), résolu pour n'importe quel ensemble de flèches. */

export const STATES = ['d1', 'd2', 'd3']

const exits = (arcs, node) => arcs.filter(arc => arc.startsWith(node)).map(arc => arc.slice(2))

/** Ajoute un tour devant : somme sur Peuple, maximum pour Tribun, minimum pour Despote. */
export function step(arcs, values) {
  const people = p => exits(arcs, p).reduce((sum, d) => sum + values[d], 0)
  const tribune = t => Math.max(...exits(arcs, t).map(people))
  return Object.fromEntries(STATES.map(d => [d, Math.min(...exits(arcs, d).map(tribune))]))
}

/** Valeurs V^0, …, V^k : nombre de trajets de k tours depuis chaque état. */
export function valuesUpTo(arcs, turns) {
  const all = [Object.fromEntries(STATES.map(d => [d, 1]))]
  while (all.length <= turns)
    all.push(step(arcs, all.at(-1)))
  return all
}

/** Les flèches que suit une partie longue depuis `start`, quand les deux adversaires jouent au mieux. */
export function longRunArcs(arcs, start) {
  const values = valuesUpTo(arcs, 30).at(-1)
  const people = p => exits(arcs, p).reduce((sum, d) => sum + values[d], 0)
  const best = (options, score, better) => options.reduce((a, b) => better(score(b), score(a)) ? b : a)
  const tribune = t => best(exits(arcs, t), people, (x, y) => x > y)
  const used = new Set()
  const seen = new Set()
  const queue = [start]
  while (queue.length) {
    const d = queue.pop()
    if (seen.has(d))
      continue
    seen.add(d)
    const t = best(exits(arcs, d), option => people(tribune(option)), (x, y) => x < y)
    const p = tribune(t)
    used.add(d + t).add(t + p)
    for (const next of exits(arcs, p)) {
      used.add(p + next)
      queue.push(next)
    }
  }
  return used
}

/** Itère l'échange (x2, x1) amorti par theta ; rend la suite des écarts x1 - x2 en partant de (0, 1). */
export function swapGaps(theta, turns) {
  const gaps = [-1]
  while (gaps.length <= turns)
    gaps.push((2 * theta - 1) * gaps.at(-1))
  return gaps
}

/** Encadrements de la croissance dans le jeu des mots, en itérant F(a, b) = (a + b, a) depuis (1, 1). */
export function wordBrackets(turns) {
  let x = [1, 1]
  return Array.from({ length: turns }, () => {
    const image = [x[0] + x[1], x[0]]
    const ratios = image.map((value, i) => value / x[i])
    const row = { x, low: Math.min(...ratios), high: Math.max(...ratios) }
    x = image
    return row
  })
}

/** Arrondis à deux décimales qui gardent l'encadrement vrai : vers le bas, puis vers le haut. */
export const roundDown = value => Math.floor(value * 100 + 1e-9) / 100
export const roundUp = value => Math.ceil(value * 100 - 1e-9) / 100

export const french = (value, digits = 2) => value.toFixed(digits).replace('.', ',')
