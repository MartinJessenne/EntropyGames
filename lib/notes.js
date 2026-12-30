/** Le script de l'exposé, lu dans les notes des slides. Le format est décrit dans README.md. */
import { readFileSync } from 'node:fs'

const PAGES = ['slides.md', 'pages/part1-game.md', 'pages/part2-log-existence.md', 'pages/part3-compute.md']
const DURATION = /^\[(?:(\d+) min)?(?: ?(\d+))?(?: s)?(?: avec le tableau)?\]/

/** Une entrée par slide parlée : son titre, sa durée en secondes, et sa note sans la durée. */
export function readNotes() {
  return PAGES
    .flatMap(page => [...readFileSync(new URL(`../${page}`, import.meta.url), 'utf8').matchAll(/^# ([^\n]*)\n(?:(?!^# ).)*?<!--\n(.*?)-->/gms)])
    .map(([, title, note]) => {
      const [, min = 0, s = 0] = note.match(DURATION)
      return {
        title: title.replace(/<[^>]*>/g, '').replaceAll('&nbsp;', '\u00A0'),
        seconds: 60 * min + Number(s),
        text: note.replace(DURATION, '').trim(),
      }
    })
}

/** Les mots à dire : ni les clics, ni les jeux de scène, ni les réponses aux questions. */
export const spokenWords = text => text.replace(/^>.*$|\*\(.*?\)\*|\[click\]/gm, '').split(/\s+/).filter(word => /[\p{L}\d]/u.test(word))
