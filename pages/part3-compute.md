---
partie: 3. Calcul et complexité
article: 2019 · Comment jouer ?
---

# Même endroit, même problème, même coup

<p>Quand la partie peut s’arrêter à tout moment avec la même probabilité λ, avoir déjà joué longtemps ne change rien. <strong>Un choix fixe par état suffit.</strong></p>

<div v-click="1">
<p style="margin: 6px 0 10px">Mais lequel&nbsp;? Ajoutons au jeu un état où <span class="d">Despote</span> hésite entre deux flèches :</p>
<div class="rows" style="row-gap: 6px; margin-bottom: 18px">
<div class="d">Enfermer Peuple</div><div>2 trajets tout de suite, puis la prison : jamais plus de 2</div>
<div class="d">Le laisser jouer</div><div>1 seul trajet tout de suite, puis le jeu des mots : × φ à chaque tour</div>
</div>
</div>

<PolicyStrip v-click="2" />

<p v-click="3" style="margin-top: 14px">Un nombre fini de choix et d’intervalles : près de 0, <strong>le meilleur choix ne change plus</strong>. Il reste optimal dans la partie sans fin.</p>

<!--
[1 min] *(Orateur 3)*

Merci. On sait que la réponse existe. Mais comment joue-t-on pour l'obtenir ? Rappelez-vous le dé : tant que la partie continue, on est toujours devant le même problème. Même endroit, donc même coup. Chacun peut se contenter d'un choix fixe par état, sans mémoire.

[click] Mais lequel ? Ajoutons un état où Despote hésite. Soit il enferme Peuple : deux trajets tout de suite, puis plus rien ne bouge. Soit il le laisse jouer : un seul trajet tout de suite, mais ensuite, fois phi à chaque tour.

[click] Si la partie est courte, il laisse jouer. Si elle est longue, il enferme. Et il ne change d'avis qu'une seule fois, à lambda égale zéro virgule quarante-quatre.

[click] En général, c'est pareil : un nombre fini de choix, un nombre fini d'intervalles. Près de zéro, le meilleur choix ne bouge plus, et il reste optimal dans la partie sans fin.

> Si on demande : c'est l'o-minimalité qui donne le nombre fini d'intervalles. On dit « optimale au sens de Blackwell ».
>
> Piège : on compte les flèches du jeu de départ, pas les lois q, qui sont une infinité. Une fois les flèches fixées, Gibbs donne la meilleure loi.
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
[1 min]

Passons au calcul. Dans le jeu des mots, un tour transforme le couple a, b en a plus b, a. J'essaie au hasard : un, un. Un tour donne deux, un. La première coordonnée a doublé, la deuxième n'a pas bougé. La croissance est donc entre un et deux. On n'a presque rien calculé, et on a déjà une garantie.

[click] Je réinjecte le résultat. Deux, un donne trois, deux : la réponse est entre un et demi et deux.

[click] Et on continue. À chaque essai, elle est prise en étau.

[click] La formule dit cela pour n'importe quel jeu : le plus petit et le plus grand facteur encadrent la croissance. Pourquoi ? Si un tour multiplie tout par au plus bêta, k tours multiplient par au plus bêta puissance k. L'algorithme sait donc à tout moment quelle erreur il commet.

> Si on demande le nom : encadrement de Collatz–Wielandt.
-->

---
layout: clip
partie: 3. Calcul et complexité
article: 2023 · Comment la calculer ?
---

# La réponse existe, mais l’itération peut la rater

<ManimClip name="amortissement" alt="L'échange de deux coordonnées fait rebondir le point de part et d'autre de la diagonale ; amorti, il s'y pose et l'encadrement se referme" />

<!--
[1 min 10]

Malheureusement, l'étau peut ne jamais se refermer. Attention, ce n'est pas l'oscillation de tout à l'heure : ici, la réponse existe. C'est l'algorithme qui tourne en rond. Voici le plus petit exemple : un opérateur qui échange deux coordonnées. Les solutions sont sur la diagonale, là où les deux sont égales.

[click] On itère. Le point saute par-dessus la diagonale, revient, saute encore. À droite, l'encadrement est juste, mais il ne se resserre jamais.

[click] Le remède est simple : ne pas aller jusqu'au bout du saut. On garde un quart de l'ancien point, et on fait trois quarts du chemin. Cette fois, l'écart est divisé par deux à chaque itération, et l'encadrement se referme. A-t-on changé la réponse ? Non : un point qui ne bouge pas avec le grand saut ne bouge pas non plus avec le petit.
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
[1 min]

L'algorithme répète donc trois gestes. Un : itérer. On ajoute un tour devant, en appliquant f.

[click] Deux : recentrer. Les valeurs grandissent sans fin, alors on retire le maximum à chaque étape. Seuls comptent les écarts entre états. Pour une matrice, c'est la méthode de la puissance.

[click] Trois : amortir. On garde une part thêta de l'ancien point, pour ne pas sauter par-dessus la solution. C'est l'itération de Krasnoselskii et Mann, une méthode connue.

[click] Les trois gestes tiennent sur une ligne. Et cela converge exactement quand il existe un point u où un tour ajoute le même gain, mu, à tous les états. Ce résultat, on l'admet. La croissance vaut alors exponentielle de mu.

> Si on demande : le résultat admis est le théorème d'Ishikawa. Dans notre exemple entier, d1 vaut 1 et d2 vaut φ, donc il n'y a pas de solution commune : il faut d'abord isoler d2 et d3.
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
[40 s]

Alors, que fait l'article de 2023 ? Il donne la vitesse. Avant, pour être dix fois plus précis, il fallait dix fois plus d'itérations.

[click] Maintenant, il suffit d'un nombre fixe d'itérations en plus. Chaque décimale coûte le même prix.

[click] Les conditions : un nombre fini de choix et, quels qu'ils soient, une seule région où le jeton puisse rester pour toujours.

[click] Soyons honnêtes : avec beaucoup d'états, ce nombre fixe peut être énorme.

[click] Et comme nos lois sont une infinité, l'article doit adapter l'amortissement. C'est en annexe.

> Si on demande pourquoi une seule région suffit : deux promeneurs qui peuvent attendre finissent par se rencontrer (slides 31 et 32).
>
> Pour un jeu d'entropie : Tribun peut rendre une transition aussi improbable qu'il veut. L'article amortit F au lieu de f, et demande que tous les états communiquent (slide 33).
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
[1 min]

Dernière question : quand ce calcul est-il vraiment rapide ? En gris, ce que rapporte chaque choix possible : des courbes convexes, en forme de creux. Tribun prend le maximum. Il garde le dessus, et il n'y a qu'un seul creux : on descend, et on y est. Despote prend le minimum. Il garde le dessous, et là, il y a plusieurs creux : on peut se perdre.

[click] Si Despote n'a aucun choix, il reste donc un seul problème convexe, résolu en temps polynomial. S'il a quelques choix, on les essaie tous : un problème convexe par politique, et on garde la plus petite valeur.

[click] C'est le théorème de 2019 : le calcul est polynomial quand le nombre d'états où Despote choisit est fixé. Dans le cas général, personne ne sait.

> Si on demande : log-somme-exponentielle est convexe, car Gibbs l'écrit comme un maximum de fonctions affines. Admis : la méthode de l'ellipsoïde et l'écart minimal entre deux valeurs possibles. Le problème est dans NP ∩ coNP.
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
[1 min 10]

Résumons : un article, une phrase. 2019 : compter des trajets, c'est payer un marcheur pour son imprévisibilité. Et le calcul est rapide si Despote choisit en peu d'états.

[click] 2013 : la croissance par tour existe, parce que la courbe ne peut pas osciller sans fin.

[click] 2023 : on la calcule avec une méthode connue, et une vitesse maintenant garantie. C'est rapide en précision, pas toujours en taille.

[click] Il reste une question ouverte : existe-t-il un algorithme polynomial pour tous les jeux d'entropie ?

[click] Et si vous ne gardez qu'une chose, gardez celle-ci. *(lentement)* On compte des trajets. Le logarithme en fait un jeu où l'on gagne un peu à chaque tour. Ce gain moyen existe. Et on sait le calculer. *(pause)* Merci de votre attention. Nous sommes prêts pour vos questions.

> Rester sur cette slide pendant les questions. Annexes : touche « g », puis le numéro (« o » pour la vue d'ensemble).
>
> 26 plusieurs flèches : d'où vient l'entropie relative · 27 preuve de Gibbs · 28 φ payé en entropie · 29 preuve d'existence · 30 curseur θ : « l'amortissement accélère-t-il ? » · 31 les deux promeneurs · 32 facteur 1 − θ^ℓ · 33 amortir un jeu d'entropie · 34 lexique · 35 applications et sources
-->
