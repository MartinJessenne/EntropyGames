# Jeux d'entropie — Soutenance SED

Support de présentation (Mines Paris — PSL, cours de Systèmes à Événements Discrets) autour de trois articles sur les jeux d'entropie :

- **Bolte, Gaubert, Vigeral (2013)** — *Definable zero-sum stochastic games* (existence de la croissance par tour, o-minimalité)
- **Akian, Gaubert, Grand-Clément, Guillaud (2019)** — *The operator approach to entropy games* (passage au logarithme, formule de Gibbs, complexité et asymétrie Despote/Tribun)
- **Akian, Gaubert, Naepels, Terver (2023)** — *Solving irreducible stochastic mean-payoff games and entropy games by relative Krasnoselskii–Mann iteration* (algorithme amorti et convergence géométrique)

---

## Format de la soutenance

- **Durée** : **25 minutes** en trinôme (~8–9 min par personne), suivies de **5 minutes de questions**.
- **Public visé** : étudiants ingénieurs non spécialistes du sujet + enseignant du cours.
- **Découpage proposé** :
  1. **Partie 1 (~8 min) — Le jeu** (`pages/part1-game.md`) : croissance par étape, mots sans deux `B` ($\varphi$), fable Despote / Tribun / Peuple, graphe exemple, opérateur $F$ et tableau des $V^k$.
  2. **Partie 2 (~9 min) — Logarithme & existence** (`pages/part2-log-existence.md`) : marcheur imprévisible, formule de Gibbs, équivalence jeu à paiement moyen, danger des oscillations ($\sin(\ln \lambda)$), idée d'o-minimalité et grandes étapes de la preuve d'existence.
  3. **Partie 3 (~8 min) — Calcul & complexité** (`pages/part3-compute.md`) : stratégies fixes optimales, encadrement de Collatz–Wielandt, itération recentrée et amortie (Krasnoselskii–Mann), vitesse géométrique, résultat de temps polynomial (2019) et questions ouvertes.

---

## Stack technique

| Briques | Outil | Rôle |
| :--- | :--- | :--- |
| **Slides** | **Slidev** (Markdown + KaTeX + Vue) | Rédaction légère en Markdown + LaTeX, fond sombre lisible, apparitions pas à pas (`v-click`), mode présentateur (notes + chrono), build statique hors ligne et export PDF de secours |
| **Schémas dynamiques** | **Composants Vue / SVG** (`components/`) | Mini-visualisations interactives manipulables en direct pendant l'exposé et les questions (graphe du jeu, amortissement $\theta$) |
| **Animations ponctuelles** | **Manim** (Python, `animations/`) | Uniquement pour 1–2 courts clips vidéo de morphing mathématique (ex. dérivation visuelle de Gibbs), pré-rendus dans `public/videos/` |
| **Collaboration & aperçu** | **GitHub + GitHub Pages** | Un fichier Markdown par partie (zéro conflit Git) ; déploiement automatique de l'aperçu web à chaque push sur `main` |

> **Pourquoi pas tout en Manim ?** Manim est idéal pour 1–2 clips de morphing d'équations, mais lourd pour le texte, les tableaux et le travail à trois. Les clips rendus sont déposés dans `public/videos/` pour que personne n'ait besoin d'installer Manim pour éditer ou compiler les slides.

---

## Structure prévue du dépôt

```text
EntropyGames/
├── slides.md                    # Point d'entrée Slidev (thème, titre, imports des 3 parties)
├── pages/
│   ├── part1-game.md            # Partie 1 : Le jeu
│   ├── part2-log-existence.md   # Partie 2 : Logarithme & existence
│   └── part3-compute.md         # Partie 3 : Calcul & complexité
├── components/                  # Composants SVG/JS interactifs (Slidev)
├── animations/                  # Scripts Python Manim (optionnels, hors build Slidev)
├── public/
│   ├── images/                  # Figures statiques (SVG/PNG)
│   └── videos/                  # Clips MP4 exportés depuis Manim
├── .github/workflows/deploy.yml # Build et publication automatique sur GitHub Pages
└── README.md
```

---

## Travailler à trois (asynchrone)

1. **Chacun édite son fichier** dans `pages/` (`part1-*.md`, `part2-*.md`, `part3-*.md`). Ne pas modifier les fichiers des autres parties sans prévenir.
2. **Sans installer Node** : pousser sur `main` (ou éditer directement sur GitHub) et vérifier le rendu sur l'URL GitHub Pages après ~30 s.
3. **En local** (aperçu instantané avec rechargement à chaud) :
   ```bash
   npm install
   npm run dev
   ```
4. **Pour la projection le jour J** (zéro dépendance Wi-Fi) :
   - Build statique local (`npm run build`) ouvert en plein écran dans un navigateur + mode présentateur (`p`).
   - Export PDF de secours (`npm run export`) conservé sur clé USB / bureau.

---

## Consignes globales de fond et de forme

### 1. Pédagogie — Intuition d'abord
- **Jamais de formule à froid.** Avant toute équation, poser le problème en mots et sur un petit exemple concret (mots sans « BB », graphe à 3 états, échange $(x_2, x_1)$).
- **Une idée par slide.** Pas de murs de texte ni de blocs de quatre équations simultanées : révéler étape par étape (`v-click`) pour garder tout l'amphi avec nous.
- **Écran vs. tableau.** Mettre à l'écran ce que le tableau fait mal (arbres, graphes, trajectoires, courbes de convergence, énoncés épurés) et **garder une preuve courte au tableau** (ex. preuve de la formule de Gibbs par Jensen en 3 lignes, ou encadrement multiplicatif) pour imposer un rythme humain et montrer la rigueur mathématique.
- **Dire clairement ce qui est admis.** Les théorèmes techniques lourds (Wilkie, monotonie des fonctions définissables, Ishikawa, preuve détaillée de la vitesse géométrique) peuvent être admis à l'oral à condition de l'annoncer explicitement.

### 2. Scènes visuelles prioritaires (esprit 3B1B)
Concentrer l'effort d'animation sur trois moments clés plutôt que de surcharger chaque slide :
1. **Partie 1** : arbre binaire des mots sans « BB » qui s'élague ($\to \varphi$), puis jeton sur le graphe Despote/Tribun/Peuple (et effet de couper la flèche $d_3 \to t_4$).
2. **Partie 2** : marcheur softmax sur $(d_2, d_3)$ ($1/\varphi$ vs $1/\varphi^2$) + contraste entre $\sin(\ln \lambda)$ qui oscille infiniment près de $0$ et une fonction o-minimale.
3. **Partie 3** : échange $(x_2, x_1)$ qui cycle sans fin, puis activation de l'amortissement $\theta > 0$ qui fait converger les deux promeneurs et referme l'encadrement.

### 3. Conventions de notation communes (obligatoires dans les 3 parties)

Pour éviter toute rupture entre les trois orateurs, tout le monde utilise exactement les mêmes symboles :

| Symbole | Sens |
| :--- | :--- |
| $d, t, p$ | États de **Despote** (min), **Tribun** (max) et **Peuple** (somme) |
| $m_{pd'} > 0$ | Poids (ou nombre de flèches) de $p$ vers $d'$ |
| $F(X)$ | Opérateur multiplicatif (nombre de trajets) : $F_d(X) = \min_t \max_p \sum_{d'} m_{pd'} X_{d'}$ |
| $f(x)$ | Opérateur en logarithme ($x = \log X$) : $f_d(x) = \min_t \max_p \log \sum_{d'} m_{pd'} e^{x_{d'}}$ |
| $V^k, V^\infty$ | Valeur à $k$ tours ($V^0 = \mathbf{1}, V^k = F(V^{k-1})$) et croissance par tour $\lim (V^k)^{1/k}$ |
| $\varphi$ | Nombre d'or $\frac{1+\sqrt{5}}{2}$ (croissance de l'exemple depuis $d_2, d_3$) |
| $S_p(q)$ | Entropie relative $\sum_{d'} q_{d'} \log(q_{d'} / m_{pd'})$ ; paiement de Tribun $= -S_p(q)$ |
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
