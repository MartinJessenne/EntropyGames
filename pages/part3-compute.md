---
partie: 3. Calcul et complexité
article: 2019 · Comment jouer ?
---

# Même endroit, même problème, même coup

<p>Quand la partie peut s’arrêter à tout moment avec la même probabilité, avoir déjà joué longtemps ne change rien. <strong>Un choix fixe par état suffit.</strong></p>

<div v-click="1" style="margin-top: 26px">
<p>Quelle paire de flèches, une par joueur et par état, est la meilleure, selon le taux d’arrêt λ&nbsp;?</p>
<PolicyStrip />
</div>

<p v-click="2" style="margin-top: 14px">Un nombre fini de flèches, donc de paires, et un nombre fini d’intervalles : près de 0, <strong>une même paire gagne toujours</strong>. Elle reste optimale dans la partie sans fin.</p>

<!--
[1 min] On sait que la croissance existe ; comment jouer pour l'obtenir ?

Intuition : pas de mémoire utile. C'est la politique stationnaire de l'apprentissage par renforcement.

[clic] Danger : la meilleure paire dépend de λ, elle pourrait changer sans fin quand λ tend vers 0. (Le découpage dessiné est un exemple.)
[clic] L'o-minimalité ressert : chaque paire est optimale sur une union FINIE d'intervalles, et il y a un nombre fini de paires. Donc un premier intervalle touche 0. On dit « optimale au sens de Blackwell ».
Piège : on compte les FLÈCHES du jeu de départ, pas les lois q, qui sont une infinité. Une fois les flèches fixées, Gibbs donne la meilleure loi : il n'y a plus rien à choisir.
-->

---
partie: 3. Calcul et complexité
article: 2023 · Comment la calculer ?
---

# N’importe quel essai encadre la réponse

<BracketChart />

<div v-click="3" class="formal" style="margin-top: 10px">

$$\min_d \frac{F_d(X)}{X_d}\ \le\ \text{croissance par tour}\ \le\ \max_d \frac{F_d(X)}{X_d} \qquad \text{pour tout } X > 0$$

</div>

<!--
[1 min] La croissance existe, c'est acquis depuis 2013. L'encadrement sert à la TROUVER, pas à montrer qu'elle existe.

Dans le jeu des mots, F(a, b) = (a+b, a).

Essai (1,1) : un tour donne (2,1). Une coordonnée est multipliée par 2, l'autre par 1. La croissance est donc entre 1 et 2. On n'a presque rien fait et on a déjà une garantie.
[clic] On réinjecte le résultat : (2,1) donne (3,2), entre 1,5 et 2.
[clic] On continue : la réponse est prise en étau.

[clic] La formule (Collatz–Wielandt). Pourquoi : si chaque tour multiplie tout par au plus β, k tours multiplient par au plus β^k. L'algorithme sait donc à tout moment quelle erreur il commet.
-->

---
layout: clip
partie: 3. Calcul et complexité
article: 2023 · Comment la calculer ?
---

# La réponse existe, mais l’itération peut la rater

<ManimClip name="amortissement" alt="L'échange de deux coordonnées fait rebondir le point de part et d'autre de la diagonale ; amorti, il s'y pose et l'encadrement se referme" />

<!--
[1 min 10] Ne pas confondre avec l'oscillation de tout à l'heure : là, c'est la réponse elle-même qui risquait de ne pas exister. Ici elle existe, et c'est l'algorithme qui tourne en rond.

Le plus petit exemple où ça casse : un opérateur qui échange deux coordonnées. Les solutions sont sur la diagonale.

[clic] On itère : le point saute par-dessus la diagonale, revient, sans fin. À droite, l'encadrement est juste, mais ne se resserre jamais.

[clic] Remède : ne pas aller jusqu'au bout du saut. Avec θ = 1/4, on fait trois quarts du chemin. L'écart est divisé par deux à chaque fois et l'encadrement se referme.
La réponse n'a pas changé : un point qui ne bouge pas avec le grand saut ne bouge pas non plus avec le petit.
-->

---
partie: 3. Calcul et complexité
article: 2023 · Comment la calculer ?
---

# L’algorithme : trois gestes répétés

<div class="rows" style="margin-top: 28px; row-gap: 22px">
<div class="big">

Itérer

</div>
<div>

ajouter un tour devant : appliquer $f$

</div>
<div v-click="1" class="big">Recentrer</div><div v-click="1">retirer le maximum, sinon tout part à l’infini. Seuls comptent les écarts entre états.</div>
<div v-click="2" class="big">Amortir</div><div v-click="2">garder une part θ de l’ancien point, pour ne pas sauter par-dessus <span class="muted">(Krasnoselskii–Mann, méthode connue)</span></div>
</div>

<div v-click="3" class="formal" style="margin-top: 30px">

$$x \;\leftarrow\; f_\theta(x) - \max_d f_\theta(x)_d \qquad\text{avec}\qquad f_\theta = \theta\,\mathrm{Id} + (1-\theta)\,f$$

Converge si et seulement si $f(u) = \mu + u$ a une solution (<em>admis</em>). Croissance : $e^\mu$.

</div>

<!--
[1 min] Trois mots, trois problèmes réglés.

Itérer + recentrer = la méthode de la puissance pour les matrices, ici sur un opérateur non linéaire.
Amortir = Krasnoselskii–Mann. La méthode est connue : l'article de 2023 ne l'invente pas, il prouve sa vitesse (slide suivante).
Chacun son rôle : amortir empêche de tourner en rond ; la croissance, elle, se lit sur l'encadrement.

[clic 3] f(u) = μ + u : un tour ajoute le même gain partout. Admis : théorème d'Ishikawa.
Mise en garde : dans notre exemple entier, d1 vaut 1 et d2 vaut phi, donc pas de solution commune. Il faut d'abord isoler d2 et d3.
-->

---
partie: 3. Calcul et complexité
article: 2023 · Comment la calculer ?
---

# Dix fois plus précis, pour un coût fixe

<div class="rows three" style="margin-top: 26px">
<div class="muted">Pour une précision ε</div><div></div><div class="muted">itérations</div>
<div>

Bornes connues

</div>
<div class="muted">

10 fois plus précis, 10 fois plus long

</div>
<div>

de l’ordre de $1/\varepsilon$

</div>
<div v-click="1">

<strong>Nouveau, 2023</strong>

</div>
<div v-click="1" class="muted">

10 fois plus précis, un nombre fixe en plus

</div>
<div v-click="1">

de l’ordre de $|\log\varepsilon|$

</div>
</div>

<div v-click="2" class="formal" style="margin-top: 34px">

**Vitesse garantie** si les choix sont en nombre fini et si, quels qu’ils soient, une seule région peut retenir le jeton pour toujours.

</div>

<p v-click="3" style="margin-top: 24px"><span class="trouble">Attention :</span> avec beaucoup d’états, ce nombre fixe peut être énorme.</p>

<p v-click="4">Dans un jeu d’entropie, les lois sont une infinité : l’article adapte l’amortissement. <span class="muted">(annexe)</span></p>

<!--
[40 s] L'apport de 2023 n'est pas l'amortissement, c'est sa VITESSE.

[clic] Chaque décimale supplémentaire coûte le même prix.

[clic] Hypothèse exacte : quels que soient les choix fixes, une seule classe finale (« unichain »), et un nombre fini de choix. Pourquoi cela suffit : deux promeneurs qui peuvent attendre finissent par se rencontrer (slides 31 et 32, pour les questions).

[clic] Être honnête sur la limite : vite en précision, pas toujours en taille.

[clic] Tribun peut rendre une transition aussi improbable qu'il veut, donc le théorème ne s'applique pas tel quel. L'article amortit F au lieu de f, et demande que tous les états communiquent (slide 33).
-->

---
partie: 3. Calcul et complexité
article: 2019 · Quand le calcul est-il rapide ?
---

# <span class="t">Tribun</span> est facile à calculer, <span class="d">Despote</span> non

<ConvexDuel />

<div v-click="1" class="cols" style="margin-top: 20px">
<div>

**Despote sans choix** : <strong>un</strong> problème convexe, résolu en temps polynomial.

</div>
<div>

**Un choix parmi $n$, en $s$ états** : au plus $n^s$ problèmes convexes, un par politique.

</div>
</div>

<p v-click="2"><strong>Théorème</strong> (2019). Temps polynomial quand le nombre d’états où Despote choisit est fixé. <span class="muted">Le cas général est ouvert.</span></p>

<!--
[1 min] Les courbes fines : ce que donne chaque choix possible. log-somme-exponentielle est convexe (Gibbs l'écrit comme un maximum de fonctions affines).

Tribun prend le max : on garde l'enveloppe du dessus, un seul creux. Despote prend le min : l'enveloppe du dessous, plusieurs creux.

[clic] D'où l'idée : on fixe une politique de Despote, il ne reste que Tribun, donc un problème convexe. On recommence pour chaque politique, et on garde la plus petite valeur. Despote peut donc avoir de vrais choix, à condition que ce soit en peu d'états. Un choix fixe par état lui suffit, donc il y a un nombre fini de politiques.
[clic] Admis : la méthode de l'ellipsoïde et l'écart minimal entre deux valeurs possibles. On sait que le problème est dans NP ∩ coNP.
-->

---
partie: 3. Calcul et complexité
---

# Un comptage, lu en logarithme, devient un jeu à paiement moyen

<div class="rows" style="margin-top: 6px; row-gap: 18px">
<div class="big">2019</div><div>Compter des trajets, c’est <strong>payer un marcheur pour son imprévisibilité</strong>. Et le calcul est polynomial si Despote choisit en un nombre fixé d’états.</div>
<div v-click="1" class="big">2013</div><div v-click="1">La croissance par tour <strong>existe</strong> : pas d’oscillation sans fin.</div>
<div v-click="2" class="big">2023</div><div v-click="2">Une méthode connue, l’amortissement, avec une <strong>vitesse garantie</strong> : vite en précision, pas toujours en taille.</div>
</div>

<p v-click="3" style="margin-top: 26px"><strong>Reste ouvert :</strong> un algorithme polynomial pour tous les jeux d’entropie.</p>

<Fil v-click="4" :step="4" />

<!--
[1 min 10] Un article, une phrase. Ralentir : c'est ce que l'amphi doit emporter.

2019 : le marcheur, et le calcul rapide quand Despote a peu d'états où choisir.
[clic] 2013 : la réponse existe.
[clic] 2023 : on la calcule, avec une garantie de vitesse quand les états communiquent assez.

[clic] La question ouverte.

[clic] Finir sur le fil, en entier : « On compte des trajets. Le logarithme en fait un jeu où l'on gagne un peu à chaque tour. Ce gain moyen existe. Et on sait le calculer. » Remercier, et rester sur cette slide pendant les questions.

Annexes : touche « g », puis le numéro (« o » pour la vue d'ensemble).
26 plusieurs flèches : d'où vient l'entropie relative
27 preuve de Gibbs
28 φ payé en entropie
29 preuve d'existence
30 curseur θ : « l'amortissement accélère-t-il ? »
31 les deux promeneurs
32 facteur 1-θ^ℓ
33 amortir un jeu d'entropie
34 lexique
35 applications et sources
-->
