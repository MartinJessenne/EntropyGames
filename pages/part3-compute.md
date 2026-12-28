---
partie: 3. Calcul et complexité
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
---

# N’importe quel essai encadre la réponse

<BracketChart />

<div v-click="3" class="formal" style="margin-top: 10px">

$$\min_d \frac{F_d(X)}{X_d}\ \le\ \text{croissance par tour}\ \le\ \max_d \frac{F_d(X)}{X_d} \qquad \text{pour tout } X > 0$$

</div>

<!--
[1 min] Dans le jeu des mots, F(a, b) = (a+b, a).

Essai (1,1) : un tour donne (2,1). Une coordonnée est multipliée par 2, l'autre par 1. La croissance est donc entre 1 et 2. On n'a presque rien fait et on a déjà une garantie.
[clic] On réinjecte le résultat : (2,1) donne (3,2), entre 1,5 et 2.
[clic] On continue : la réponse est prise en étau.

[clic] La formule (Collatz–Wielandt). Pourquoi : si chaque tour multiplie tout par au plus β, k tours multiplient par au plus β^k. L'algorithme sait donc à tout moment quelle erreur il commet.
-->

---
layout: clip
partie: 3. Calcul et complexité
---

# Mais on peut sauter sans fin par-dessus la solution

<ManimClip name="amortissement" alt="L'échange de deux coordonnées fait rebondir le point de part et d'autre de la diagonale ; amorti, il s'y pose et l'encadrement se referme" />

<!--
[1 min] Le plus petit exemple où ça casse : un opérateur qui échange deux coordonnées. Les solutions sont sur la diagonale.

[clic] On itère : le point saute par-dessus la diagonale, revient, sans fin. À droite, l'encadrement est juste, mais ne se resserre jamais.

[clic] Remède : ne pas aller jusqu'au bout du saut. Avec θ = 1/4, on fait trois quarts du chemin. L'écart est divisé par deux à chaque fois et l'encadrement se referme.
La réponse n'a pas changé : un point qui ne bouge pas avec le grand saut ne bouge pas non plus avec le petit.
-->

---
partie: 3. Calcul et complexité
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
<div v-click="2" class="big">Amortir</div><div v-click="2">garder une part θ de l’ancien point, pour ne pas sauter par-dessus</div>
</div>

<div v-click="3" class="formal" style="margin-top: 30px">

$$x \;\leftarrow\; f_\theta(x) - \max_d f_\theta(x)_d \qquad\text{avec}\qquad f_\theta = \theta\,\mathrm{Id} + (1-\theta)\,f$$

Converge si et seulement si $f(u) = \mu + u$ a une solution (<em>admis</em>). La croissance est alors $e^\mu$.

</div>

<!--
[1 min] Trois mots, trois problèmes réglés.

Itérer + recentrer = la méthode de la puissance pour les matrices, ici sur un opérateur non linéaire.
Amortir = Krasnoselskii–Mann.

[clic 3] f(u) = μ + u : un tour ajoute le même gain partout. Admis : théorème d'Ishikawa.
Mise en garde : dans notre exemple entier, d1 vaut 1 et d2 vaut phi, donc pas de solution commune. Il faut d'abord isoler d2 et d3.
-->

---
layout: clip
partie: 3. Calcul et complexité
---

# Amortir, c’est attendre un peu

<ManimClip name="promeneurs" alt="Deux promeneurs échangent leurs places sans fin ; dès que chacun peut attendre avec probabilité θ, ils finissent au même endroit" />

<!--
[1 min] Pourquoi l'amortissement marche-t-il en général, et à quelle vitesse ? Une fois les choix fixés, un jeton se promène au hasard d'état en état. Deux départs différents = deux promeneurs.

[clic 0] Ils se croisent sans fin, comme le point qui saute par-dessus la diagonale.

[clic] Amortir = rester sur place avec probabilité θ. L'un attend, l'autre arrive : même place, donc même avenir. Le départ est oublié, donc l'écart entre les deux états s'éteint.
-->

---
partie: 3. Calcul et complexité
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

<strong>Article de 2023</strong>

</div>
<div v-click="1" class="muted">

10 fois plus précis, un nombre fixe en plus

</div>
<div v-click="1">

de l’ordre de $|\log\varepsilon|$

</div>
</div>

<div v-click="2" class="formal" style="margin-top: 20px">

Nombre fini de choix, et rencontre toujours possible en $\ell$ tours au plus :

$$\operatorname{sp}\big(f_\theta^\ell(x) - f_\theta^\ell(y)\big)\ \le\ (1-\theta^\ell)\,\operatorname{sp}(x-y), \qquad \operatorname{sp}(x) = \max_i x_i - \min_i x_i$$

</div>

<div v-click="3" style="margin-top: 22px">

<span class="trouble">Attention :</span> avec beaucoup d’états, $1-\theta^\ell$ peut être très proche de 1.

Dans un jeu d’entropie, les lois $q$ sont une infinité : on amortit $F$ au lieu de $f$ <span class="muted">(annexe)</span>.

</div>

<!--
[1 min] [clic] Chaque décimale supplémentaire coûte le même prix.

[clic] D'où vient le facteur : après ℓ tours, il existe un état où CHACUN des deux promeneurs se trouve avec probabilité au moins θ^ℓ. Cette part commune s'annule, il reste au plus 1 - θ^ℓ de l'écart.
Hypothèse exacte : quels que soient les choix fixes, une seule classe finale (« unichain »), un nombre fini de choix, θ = p_min/(1+p_min).
Pour les jeux d'entropie, Tribun peut rendre une transition aussi improbable qu'il veut : pas de p_min > 0. L'article amortit alors F (slide 32).

[clic] Être honnête sur la limite.
-->

---
partie: 3. Calcul et complexité
---

# <span class="t">Tribun</span> est facile à calculer, <span class="d">Despote</span> non

<ConvexDuel />

<div v-click="1" class="cols" style="margin-top: 20px">
<div>

**Despote sans choix** : problème convexe, résolu en temps polynomial.

</div>
<div>

**Despote choisit en $s$ états** : on essaie ses $n^s$ politiques, au plus $n$ choix par état.

</div>
</div>

<p v-click="2"><strong>Théorème</strong> (2019). Temps polynomial quand le nombre d’états où Despote choisit est fixé. <span class="muted">Le cas général est ouvert.</span></p>

<!--
[1 min] Les courbes fines : ce que donne chaque choix possible. log-somme-exponentielle est convexe (Gibbs l'écrit comme un maximum de fonctions affines).

Tribun prend le max : on garde l'enveloppe du dessus, un seul creux. Despote prend le min : l'enveloppe du dessous, plusieurs creux.

[clic] D'où l'idée : optimisation convexe pour Tribun, énumération pour Despote. Un choix fixe par état lui suffit, donc il y a un nombre fini de politiques.
[clic] Admis : la méthode de l'ellipsoïde et l'écart minimal entre deux valeurs possibles. On sait que le problème est dans NP ∩ coNP.
-->

---
partie: 3. Calcul et complexité
---

# Un comptage, lu en logarithme, devient un jeu classique

<div class="rows" style="margin-top: 32px; row-gap: 26px">
<div class="big">Nouveau&nbsp;?</div><div>Non. Compter des trajets, c’est payer un marcheur pour son imprévisibilité.</div>
<div v-click="1" class="big">Existe&nbsp;?</div><div v-click="1">Oui. Les règles du jeu s’écrivent sans oscillation infinie, donc la croissance se fixe.</div>
<div v-click="2" class="big">Calculable&nbsp;?</div><div v-click="2">Oui, en itérant sans aller jusqu’au bout du saut. Vite en précision, pas toujours en taille.</div>
</div>

<p v-click="3" class="big" style="margin-top: 48px; font-weight: 400">Reste ouvert : un algorithme polynomial pour tous les jeux d’entropie.</p>

<!--
[40 s] Trois réponses, une phrase chacune. Finir sur la question ouverte, remercier, et rester sur cette slide pendant les questions.

Annexes : touche « g », puis le numéro (« o » pour la vue d'ensemble).
27 preuve de Gibbs
28 φ payé en entropie
29 preuve d'existence
30 curseur θ : « l'amortissement accélère-t-il ? »
31 facteur 1-θ^ℓ
32 amortir un jeu d'entropie
33 lexique
34 applications et sources
-->
