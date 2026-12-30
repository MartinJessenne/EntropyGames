# Jeux d'entropie — Soutenance SED

Support de présentation (Mines Paris — PSL, cours de Systèmes à Événements Discrets) autour de trois articles sur les jeux d'entropie :

- **Bolte, Gaubert, Vigeral (2013)** — *Definable zero-sum stochastic games* (existence de la croissance par tour, o-minimalité)
- **Akian, Gaubert, Grand-Clément, Guillaud (2019)** — *The operator approach to entropy games* (passage au logarithme, formule de Gibbs, complexité et asymétrie Despote/Tribun)
- **Akian, Gaubert, Naepels, Terver (2023)** — *Solving irreducible stochastic mean-payoff games and entropy games by relative Krasnoselskii–Mann iteration* (algorithme amorti et convergence géométrique)

---

## Format de la soutenance

- **Durée** : **25 minutes** en trinôme (7 à 9 min 30 par personne), suivies de **5 minutes de questions**.
- **Public visé** : étudiants ingénieurs non spécialistes du sujet + enseignant du cours.
- **Découpage proposé** :
  1. **Partie 1 (8 min 15) — Le jeu** (`pages/part1-game.md`) : croissance par étape, mots sans deux `B` ($\varphi$), fable Despote / Tribun / Peuple, graphe exemple, opérateur $F$ et tableau des $V^k$.
  2. **Partie 2 (9 min 25) — Logarithme & existence** (`pages/part2-log-existence.md`) : marcheur imprévisible, formule de Gibbs, équivalence jeu à paiement moyen, danger des oscillations ($\sin(\ln \lambda)$), idée d'o-minimalité et grandes étapes de la preuve d'existence.
  3. **Partie 3 (7 min) — Calcul & complexité** (`pages/part3-compute.md`) : stratégies fixes optimales, encadrement de Collatz–Wielandt, itération recentrée et amortie (Krasnoselskii–Mann), vitesse géométrique, résultat de temps polynomial (2019) et questions ouvertes.

Avec les 20 secondes de la page de titre, les durées écrites dans les notes font exactement 25 minutes. `npm test` le vérifie : allonger une slide oblige à en raccourcir une autre.

### Le fil

Une phrase revient mot pour mot à la fin des étapes, avec un cran de plus (`<Fil :step="n" />`) : « On compte des trajets. Le logarithme en fait un jeu où l'on gagne un peu à chaque tour. Ce gain moyen existe. Et on sait le calculer. » Le pied de page rappelle l'article dont on parle (`article:` en tête de slide).

---

## Démarrer

```bash
npm install
npm run dev        # aperçu avec rechargement à chaud
npm test           # nombres affichés, durée totale, clips présents, formules bien composées
npm run build      # site statique dans dist/
npm run preview    # sert dist/ en local, sans réseau
npm run export     # PDF de secours : dist/jeux-entropie.pdf
npm run script     # texte à dire, une partie par orateur : dist/script.pdf
```

Pendant l'exposé : `espace` ou `→` pour avancer, `o` pour la vue d'ensemble, `g` pour aller à un numéro. Le mode présentateur (icône dans la barre du bas, ou `/#/presenter/1`) montre le script et le chronomètre.

### Le script

Les notes de chaque slide contiennent le texte exact à dire, et le mode présentateur surligne le passage du clic en cours. Pour l'imprimer : `npm run script`.

| Dans une note | Sens |
| :--- | :--- |
| `[1 min 15]` | Durée de la slide, en première ligne |
| `[click]` | Cliquer, puis dire la suite |
| `*(laisser deux secondes)*` | Un geste ou un silence, pas un texte à dire |
| `> Si on demande…` | Réponse prête pour les questions, à ne pas dire pendant l'exposé |

`npm test` vérifie que chaque texte se dit dans sa durée, à 150 mots par minute au plus.

**Le jour J** : `npm run build && npm run preview`, sans Wi-Fi. Ouvrir `dist/index.html` par un double-clic ne marche pas : le navigateur refuse de charger les modules hors d'un serveur. Garder aussi le PDF sur une clé.

---

## Stack technique

| Brique | Outil | Rôle |
| :--- | :--- | :--- |
| **Slides** | **Slidev** (Markdown + KaTeX + Vue) | Texte, formules, apparitions pas à pas, mode présentateur |
| **Animations** | **Manim** (`animations/`) | Cinq clips courts, avancés clic par clic |
| **Schémas** | **Composants Vue / SVG** (`components/`) | Figures, et deux démonstrations à manipuler : retirer une flèche à Despote, régler θ |
| **Aperçu** | **GitHub Pages** | Publication à chaque push sur `main` |

### Les cinq clips

| Clip | Ce qu'il fait voir |
| :--- | :--- |
| `mots` | Une règle coupe des branches, le facteur par lettre tombe de 2 à φ |
| `jetons` | Le jeton se dédouble quand Peuple a le choix : compter les jetons, c'est compter les trajets |
| `oscillation` | sin(6 ln λ) se reproduit à chaque zoom ; une courbe sage finit par se poser |
| `amortissement` | Sauter par-dessus la solution, ou s'arrêter en chemin |
| `promeneurs` | Deux promeneurs se croisent sans fin, sauf si l'un peut attendre |

Les vidéos rendues sont dans Git : personne n'a besoin de Manim pour éditer les slides. Pour en modifier une (il faut [uv](https://docs.astral.sh/uv/) et ffmpeg) :

```bash
cd animations
uv run python render.py Mots --quick   # brouillon
uv run python render.py Mots           # rendu final
```

Dans une scène, `self.step()` marque un arrêt. Le script écrit la vidéo, une image fixe par arrêt (pour le PDF) et les instants des arrêts dans `data/clips.json`, que `<ManimClip name="mots" />` lit pour avancer d'une étape par clic.

---

## Structure du dépôt

```text
slides.md                    # page de titre et réglages, importe les parties
pages/part1-game.md          # partie 1 : le jeu
pages/part2-log-existence.md # partie 2 : logarithme et existence
pages/part3-compute.md       # partie 3 : calcul et complexité
pages/annexes.md             # pour les questions
components/  layouts/  styles/  slide-top.vue
lib/game.js                  # le jeu résolu en JavaScript, utilisé par les composants
lib/notes.js                 # le script lu dans les notes, pour les tests et l'impression
scripts/print-script.js      # le script en PDF, une partie par orateur
data/graph.json              # le graphe de l'exemple, commun à Manim et aux composants
animations/                  # scènes Manim
public/videos/               # clips rendus et images fixes
```

---

## Travailler à trois

1. **Chacun édite son fichier** dans `pages/`. Prévenir avant de toucher à celui d'un autre.
2. **Sans installer Node** : éditer sur GitHub et regarder l'aperçu publié.
3. **Une formule dans un bloc HTML** (`<div>`, `<p>`) doit être séparée des balises par une ligne vide, sinon elle s'affiche en texte brut. `npm test` le signale.

---

## Consignes globales de fond et de forme

### 1. Pédagogie — Intuition d'abord
- **Jamais de formule à froid.** Avant toute équation, poser le problème en mots et sur un petit exemple concret (mots sans « BB », graphe à 3 états, échange $(x_2, x_1)$).
- **Une idée par slide.** Pas de murs de texte ni de blocs de quatre équations simultanées : révéler étape par étape (`v-click`) pour garder tout l'amphi avec nous.
- **Écran vs. tableau.** Mettre à l'écran ce que le tableau fait mal (arbres, graphes, trajectoires, courbes de convergence, énoncés épurés) et **garder une preuve courte au tableau** (ex. preuve de la formule de Gibbs par Jensen en 3 lignes, ou encadrement multiplicatif) pour imposer un rythme humain et montrer la rigueur mathématique.
- **Dire clairement ce qui est admis.** Les théorèmes techniques lourds (Wilkie, monotonie des fonctions définissables, Ishikawa, preuve détaillée de la vitesse géométrique) peuvent être admis à l'oral à condition de l'annoncer explicitement.

### 2. Couleurs
Orange pour **Despote**, bleu pour **Tribun**, vert pour **Peuple**, y compris dans les formules (`\despote{…}`, `\tribun{…}`, `\peuple{…}`). Ces couleurs ne servent à rien d'autre. Le jaune signale ce qui coince : oscillation, cycle.

### 3. Conventions de notation communes (obligatoires dans les 3 parties)

Pour éviter toute rupture entre les trois orateurs, tout le monde utilise exactement les mêmes symboles :

| Symbole | Sens |
| :--- | :--- |
| $d, t, p$ | États de **Despote** (min), **Tribun** (max) et **Peuple** (somme) |
| $F(X)$ | Opérateur multiplicatif (nombre de trajets) : $F_d(X) = \min_t \max_p \sum_{p \to d'} X_{d'}$ |
| $f(x)$ | Opérateur en logarithme ($x = \log X$) : $f_d(x) = \min_t \max_p \log \sum_{p \to d'} e^{x_{d'}}$ |
| $V^k, V^\infty$ | Valeur à $k$ tours ($V^0 = \mathbf{1}, V^k = F(V^{k-1})$) et croissance par tour $\lim (V^k)^{1/k}$ |
| $\varphi$ | Nombre d'or $\frac{1+\sqrt{5}}{2}$ (croissance de l'exemple depuis $d_2, d_3$) |
| $H(q)$ | Entropie $-\sum_{d'} q_{d'} \log q_{d'}$ ; c'est le paiement de Tribun |
| $m_{pd'} > 0$ | **Annexes seulement.** Poids (ou nombre de flèches) de $p$ vers $d'$ ; tous égaux à 1 dans l'exposé |
| $S_p(q)$ | **Annexes seulement.** Entropie relative $\sum_{d'} q_{d'} \log(q_{d'} / m_{pd'})$ ; avec des poids, le paiement devient $-S_p(q)$ |
| $\lambda \in ]0, 1[$ | Taux d'arrêt / escompte du jeu auxiliaire ($w_\lambda = f((1-\lambda)w_\lambda)$) |
| $f_\theta$ | Opérateur amorti : $f_\theta = \theta\,\mathrm{Id} + (1 - \theta) f$, avec $\theta \in ]0, 1[$ |
| $\operatorname{sp}(x)$ | Semi-norme de Hilbert (écart) : $\max_i x_i - \min_i x_i$ |

### 4. Lexique des articles (pour les 5 min de questions)
Le jury utilisera souvent les termes originaux des papiers :
- *Shapley operator* = opérateur monotone qui commute avec les constantes
- *turn-based / perfect information* vs *concurrent* = chacun voit le coup précédent vs choix simultanés
- *mean payoff / escape rate* = croissance par tour en logarithme
- *ergodic equation* = $f(u) = \mu + u$ (ou $F(X) = \rho X$)
- *Collatz–Wielandt certificates* = encadrement par les rapports $F_d(X)/X_d$
- *unichain / irreducible* = une seule classe finale / tous les états communiquent
