import { defineKatexSetup } from '@slidev/types'

// Dans une formule, chaque opération porte la couleur du joueur qui la décide (voir styles/index.css).
export default defineKatexSetup(() => ({
  macros: {
    '\\despote': '\\textcolor{##ff9152}{#1}',
    '\\tribun': '\\textcolor{##62b0ff}{#1}',
    '\\peuple': '\\textcolor{##63d8a6}{#1}',
    '\\sp': '\\operatorname{sp}',
  },
}))
