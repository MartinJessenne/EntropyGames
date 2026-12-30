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

/** Le jeu des mots : les mots de `length` lettres sans deux B d'affilée. */
export function allowedWords(length) {
  let words = ['']
  for (let i = 0; i < length; i++)
    words = words.flatMap(word => word.endsWith('B') ? [word + 'A'] : [word + 'A', word + 'B'])
  return words
}

/**
 * Un marcheur qui écrit un mot lettre par lettre. À pile ou face (`coin`), les lettres permises ont la même chance ;
 * sinon, chacune reçoit sa part des mots qui restent. Rend les choix, avec leur fraction, et la chance de chaque mot.
 */
export function walker(length, coin) {
  const words = allowedWords(length)
  const count = prefix => words.filter(word => word.startsWith(prefix)).length
  const choices = new Map()
  for (const word of words) {
    for (let i = 1; i <= length; i++) {
      const prefix = word.slice(0, i)
      const before = prefix.slice(0, -1)
      const options = ['A', 'B'].filter(letter => count(before + letter)).length
      choices.set(prefix, options === 1 ? [1, 1] : coin ? [1, options] : [count(prefix), count(before)])
    }
  }
  const chances = words.map(word => Array.from(word, (_, i) => choices.get(word.slice(0, i + 1)))
    .reduce((chance, [top, bottom]) => chance * top / bottom, 1))
  return { words, choices, chances }
}

/** Imprévisibilité d'une loi, en bits. */
export const entropy = chances => -chances.reduce((sum, q) => sum + q * Math.log2(q), 0)

const mapValues = (values, change) => Object.fromEntries(Object.entries(values).map(([d, x]) => [d, change(x)]))

/** Valeur w du jeu qui s'arrête avec probabilité `rate` après chaque tour : le point fixe de w = f((1 - rate) w). */
export function discounted(arcs, rate) {
  const f = x => mapValues(step(arcs, mapValues(x, Math.exp)), Math.log)
  let w = Object.fromEntries(STATES.map(d => [d, 0]))
  // Chaque passage multiplie l'erreur par 1 - rate : 40 / rate passages la ramènent sous e^-40.
  for (let pass = 0; pass < 40 / rate; pass++)
    w = f(mapValues(w, x => (1 - rate) * x))
  return w
}

/**
 * Despote envoie Peuple vers deux prisons (2 trajets, pour toujours) ou vers le jeu des mots (1 trajet, puis d2).
 * Rend ce que vaut chaque choix en logarithme, quand la partie s'arrête avec probabilité `rate` après chaque tour.
 */
export function prisonOrWords(arcs, rate) {
  const next = discounted(arcs, rate)
  return { prison: Math.log(2), words: (1 - rate) * next.d2 }
}

/** Le taux d'arrêt où le meilleur choix change : la prison en dessous, le jeu des mots au-dessus. */
export function switchRate(arcs) {
  let [low, high] = [0.05, 1]
  while (high - low > 1e-6) {
    const middle = (low + high) / 2
    const { prison, words } = prisonOrWords(arcs, middle)
    if (words > prison)
      low = middle
    else
      high = middle
  }
  return low
}
