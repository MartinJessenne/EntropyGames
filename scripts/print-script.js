/** Imprime le script de l'exposé dans dist/script.pdf, une partie par orateur : npm run script */
import { mkdirSync, readFileSync } from 'node:fs'
import { chromium } from 'playwright-chromium'
import { readNotes } from '../lib/notes.js'

const root = new URL('../', import.meta.url)
const font = weight => readFileSync(new URL(`node_modules/@fontsource/atkinson-hyperlegible-next/files/atkinson-hyperlegible-next-latin-${weight}-normal.woff2`, root), 'base64')
const face = weight => `@font-face { font-family: Atkinson; font-weight: ${weight}; src: url(data:font/woff2;base64,${font(weight)}); }`
const clock = seconds => `${Math.floor(seconds / 60)}:${String(seconds % 60).padStart(2, '0')}`

const SPEAKER = /^\*\((Orateur \d)\)\*\s*/

/** Un paragraphe de note en HTML : réponse à une question, passage précédé d'un clic, ou texte à dire. */
function paragraph(block) {
  const html = block.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replace(/\*(\(.*?\))\*/g, '<i>$1</i>')
    .replace(/ (?=[:;?!»])|(?<=«) /g, '\u00A0')
  if (html.startsWith('>'))
    return `<aside>${html.split('\n').map(line => line.replace(/^> ?/, '')).join('<br>').replace(/(<br>){2,}/g, '<br>')}</aside>`
  return html.startsWith('[click]') ? `<p class="click"><b>clic</b>${html.slice(7)}</p>` : `<p>${html}</p>`
}

let elapsed = 0
const parts = []
readNotes().forEach(({ title, seconds, text }, i) => {
  const speaker = text.match(SPEAKER)?.[1]
  if (speaker)
    parts.push({ speaker, start: elapsed, slides: [] })
  const part = parts.at(-1)
  part.slides.push(`<section><h2><span>${i + 1}</span> ${title} <small>${clock(seconds)} · commence à ${clock(elapsed)}</small></h2>
    ${text.replace(SPEAKER, '').split(/\n{2,}/).map(paragraph).join('')}</section>`)
  elapsed += seconds
  part.end = elapsed
})

const html = `<!doctype html><html lang="fr"><meta charset="utf-8"><title>Script de l’exposé</title><style>
  ${face(400)} ${face(600)}
  body { margin: 0; color: #111; font: 12pt/1.42 Atkinson, sans-serif; }
  article + article { break-before: page; }
  h1 { margin: 0 0 16pt; font-size: 20pt; font-weight: 600; } h1 small, h2 small { color: #666; font-size: 10pt; font-weight: 400; }
  h2 { margin: 17pt 0 5pt; font-size: 13.5pt; font-weight: 600; break-after: avoid; } h2 span { color: #666; margin-right: 4pt; }
  p { margin: 0 0 6pt 38pt; break-inside: avoid; } b { font-weight: 600; }
  .click b { float: left; margin-left: -38pt; padding: 0 5pt; border: 1pt solid #111; border-radius: 4pt; font-size: 9.5pt; }
  i { color: #666; } aside { margin: 8pt 0 0 38pt; padding-left: 9pt; border-left: 2pt solid #bbb; color: #555; font-size: 10.5pt; line-height: 1.4; break-inside: avoid; }
</style>${parts.map(({ speaker, start, end, slides }) => `<article><h1>${speaker} <small>de ${clock(start)} à ${clock(end)}</small></h1>${slides.join('')}</article>`).join('')}</html>`

mkdirSync(new URL('dist/', root), { recursive: true })
const browser = await chromium.launch()
const page = await browser.newPage()
await page.setContent(html)
await page.pdf({
  path: new URL('dist/script.pdf', root).pathname, format: 'A4', margin: { top: '14mm', bottom: '16mm', left: '17mm', right: '17mm' },
  displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: '<div style="width:100%;text-align:center;font:8pt sans-serif;color:#666"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
})
await browser.close()
console.log('dist/script.pdf')
