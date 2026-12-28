---
partie: 2. Logarithme et existence
---

# Compter les trajets, ou parier dessus&nbsp;?

<div style="margin-top: 26px">

Peuple a $W$ trajets possibles. Un marcheur en tire <strong>un au hasard</strong>, et vous devez deviner lequel.

</div>

<div v-click="1">

Le plus dur à deviner est celui qui donne <strong>la même chance à tous</strong>. Son imprévisibilité, l’entropie, vaut alors $\log W$.

</div>

<div v-click="2" class="formal" style="margin-top: 32px">

$$\log(\text{nombre de trajets}) \;=\; \text{entropie du marcheur le plus imprévisible}$$

</div>

<p v-click="3" style="margin-top: 30px">Et cette entropie <strong>se paie tour par tour</strong> : des possibilités qui se multiplient deviennent des gains qui s’ajoutent.</p>

<!--
[1 min] C'est LE changement de point de vue de l'exposé, prendre son temps.

Remplacer « combien de trajets ? » par « à quel point est-il difficile de deviner le trajet ? ».
[clic] Uniforme = le plus imprévisible. Entropie de la loi uniforme sur W objets : log W.
[clic] Donc compter = mesurer l'imprévisibilité maximale.
[clic] phi^k devient k log phi : un gain de log phi à chaque tour. On connaît bien les jeux où l'on additionne des gains.
-->

---
layout: clip
partie: 2. Logarithme et existence
---

# Donner à chaque lettre sa part de l’avenir

<ManimClip name="marcheur" alt="Treize mots de cinq lettres : 8 commencent par A, 5 par B. Le marcheur écrit A avec probabilité 8/13, puis 1/φ à la limite" />

<!--
[1 min 15] Treize mots de cinq lettres sont permis. Un ticket chacun.

[clic] Que doit faire le marcheur à la première lettre ? PAS pile ou face : 8 tickets commencent par A, 5 par B. Écrire B oblige à écrire A ensuite, donc B mène à moins d'avenir.

[clic] On recommence à chaque ligne. Les billes tombent au hasard avec ces proportions : chaque mot en reçoit autant. (Les billes montrent des tirages équilibrés, pas une simulation statistique.)

[clic] Avec des mots très longs, 1/phi et 1/phi².
Phrase à retenir : il arbitre entre être imprévisible MAINTENANT et aller là où il restera beaucoup de liberté ENSUITE.
-->

---
partie: 2. Logarithme et existence
---

# Cet arbitrage a une formule, celle de Gibbs

$$\peuple{\log\sum_{d'} m_{pd'}\,e^{x_{d'}}} \;=\; \max_{q}\Big(\ \underbrace{\sum_{d'} q_{d'}\,x_{d'}}_{\text{liberté ensuite}}\ \underbrace{-\,S_p(q)}_{\text{imprévisible maintenant}}\Big)$$

<div v-click="1" class="cols" style="margin-top: 30px">
<div>

**La meilleure loi** donne à chaque issue sa part de l’avenir :

$$q_{d'} \propto m_{pd'}\,e^{x_{d'}}$$

</div>
<div>

**Le paiement** est l’entropie de $q$, si tous les poids valent 1 :

$$-S_p(q) = -\sum_{d'} q_{d'}\log\frac{q_{d'}}{m_{pd'}}$$

</div>
</div>

<div class="muted">

Ici $\log$ est le logarithme népérien, l’inverse de $e^x$. Diviser par $\ln 2$ pour lire des bits.

</div>

<p v-click="2" class="muted">Preuve au tableau, en trois lignes.</p>

<!--
[2 min avec le tableau] x_d' = log du nombre de trajets qui restent depuis d'. Lire les deux accolades avec les mots de la slide précédente AVANT de lire les symboles.
Dire le changement d'unité : la première partie comptait en bits (0,69 par lettre), ici log phi vaut 0,48.

[clic] La loi optimale : m·e^x compte les trajets qui passent par d'. C'est le 8/13 de tout à l'heure, et c'est un softmax.

[clic] AU TABLEAU :
1. Regrouper : Σ q x − S(q) = Σ q log( m e^x / q ).
2. Jensen, le log est concave : ≤ log Σ q · (m e^x / q) = log Σ m e^x.
3. Égalité quand m e^x / q ne dépend pas de d', donc q proportionnel à m e^x.
(La version écrite est en annexe.)
-->

---
partie: 2. Logarithme et existence
---

# <span class="p">Peuple</span> disparaît, le hasard prend sa place

<div class="rows" style="margin-top: 24px">
<div class="muted">Avant</div><div>Peuple prend <strong>toutes</strong> les issues, et on compte.</div>
<div v-click="1" class="muted">

Après

</div>
<div v-click="1">

<span class="t">Tribun</span> choisit une loi $q$, encaisse $-S_p(q)$, et le <strong>hasard</strong> tire l’issue.

</div>
</div>

<div v-click="2" class="formal" style="margin-top: 30px">

$$f_d(x) \;=\; \despote{\min_{t}}\ \tribun{\max_{p}\ \max_{q}}\Big(\ \underbrace{-S_p(q)}_{\text{gain du tour}} + \underbrace{\sum_{d'} q_{d'}\,x_{d'}}_{\text{moyenne de la suite}}\Big)$$

</div>

<div v-click="3" style="margin-top: 26px">

Un gain, plus la moyenne de la suite : c’est un <strong>jeu à paiement moyen</strong>, un objet classique, et $\log V^k = f^k(0)$.

</div>

<!--
[1 min] Réponse à la première question (2019) : non, le jeu n'est pas nouveau.

[clic] Tribun joue deux fois : la flèche, puis la loi. [clic] C'est l'équation de Bellman, à deux joueurs, sans facteur d'escompte.

[clic] Piège à dire : Tribun a maintenant une INFINITÉ de lois à sa disposition. Les théorèmes classiques supposent un nombre fini de choix. L'existence de la limite ne s'en déduit donc pas : c'est la deuxième question.
-->

---
layout: clip
partie: 2. Logarithme et existence
---

# Et si le gain par tour hésitait sans fin&nbsp;?

<ManimClip name="oscillation" alt="sin(ln λ) garde la même allure à tous les grossissements près de zéro ; une courbe sage devient plate et montre sa limite" />

<!--
[1 min] Les joueurs pourraient changer d'avis sans fin quand la partie s'allonge. λ petit = partie longue. On cherche la limite à gauche, en 0.

[clic] On zoome vers 0, environ 500 fois à chaque coup : EXACTEMENT la même courbe. Elle est bornée, et pourtant elle ne se fixe jamais. Ce danger est réel : Vigeral a construit un jeu dont la valeur n'a pas de limite.

[clic] Une courbe sage peut osciller aussi, mais un nombre fini de fois.

[clic] En zoomant, les oscillations sortent du cadre. Il reste un bout monotone : monotone et borné, donc une limite.
-->

---
partie: 2. Logarithme et existence
---

# On interdit les oscillations infinies

<TameSets />

<div class="cols" style="margin-top: 22px">
<div v-click="1">

**Une famille riche.** Polynômes, *et*, *ou*, *non*, *il existe* : on peut y décrire « le $w$ qui résout l’équation ».

</div>
<div v-click="2">

**Mais sage.** Sur la droite, seulement des unions finies d’intervalles. C’est une **structure o-minimale**.

</div>
</div>

<div v-click="3" class="formal" style="margin-top: 14px">

Notre $f$ n’emploie que $\min$, $\max$, sommes, $\exp$ et $\log$ : une telle structure la contient (Wilkie, <em>admis</em>). La courbe du gain par tour est donc sage.

</div>

<!--
[45 s] L'article de 2013. Donner le mot « o-minimal » seulement après les deux dessins.

[clic] Riche : le gain par tour n'a pas de formule, on ne le connaît que par une équation. Il faut une famille stable par « il existe ».
[clic] Sage : l'ensemble des zéros de sin(ln λ) est une infinité de points isolés, donc exclu.
[clic] ADMIS, le dire : le théorème de Wilkie (l'exponentielle est permise), et le fait qu'une fonction d'une variable y est monotone près de 0.

Si on demande qui a fait quoi : avec les polynômes seuls, c'est Bewley et Kohlberg, 1976, pour les jeux finis. Wilkie ajoute l'exponentielle en 1996, et le logarithme suit, car c'est son inverse. L'article de 2013 applique cela aux jeux.
-->

---
partie: 2. Logarithme et existence
---

# Remplacer k tours par un arrêt au hasard

<TwoHorizons />

<div class="cols" style="margin-top: 28px">
<div v-click="1">

**L’arrêt au hasard est facile.** S’arrêter avec probabilité $\lambda$ à chaque tour, c’est escompter :

$$w_\lambda = f\big((1-\lambda)\,w_\lambda\big)$$

contraction, donc une seule solution.

</div>
<div v-click="2">

**On compare les gains par tour.**

$$v_\lambda = \lambda\,w_\lambda \qquad \text{contre} \qquad \tfrac1k f^k(0)$$

avec $\lambda = 1/k$.

</div>
</div>

<!--
[1 min] L'idée de la preuve : remplacer un jeu difficile par un jeu facile qui dure à peu près autant.

Haut : k tours pleins. Bas : chaque tour a une chance de plus en plus faible d'être joué ; la durée moyenne est k.

[clic] L'escompte donne un facteur 1-λ < 1, donc une contraction, donc un point fixe unique.
Pourquoi 1-λ est DANS f : f contient déjà le gain du tour, qui est encaissé à coup sûr. Seule la suite risque de ne pas avoir lieu.
[clic] w est un gain total sur environ 1/λ tours, donc le gain PAR tour est λw. C'est la courbe v_λ dont on vient de parler.
-->

---
partie: 2. Logarithme et existence
---

# La croissance par tour existe

<v-clicks>

1. <strong>Elle reste bornée.</strong> Le gain par tour $v_\lambda$ ne dépasse pas $\|f(0)\|$.
2. <strong>Elle n’hésite pas.</strong> $v_\lambda$ est monotone près de 0 : elle converge, et son trajet total est fini.
3. <strong>L’écart s’efface.</strong> $f$ n’écarte jamais deux points : d’un tour au suivant, l’écart ne grossit que de ce dont $v_\lambda$ a bougé. Rapporté à $k$, il tend vers 0.

</v-clicks>

<div v-click="4" class="formal">

**Théorème** (2013). Si $f$ est non expansif et définissable, $\frac1k f^k(0)$ converge.

Dans tout jeu d’entropie, $V^\infty_d = \lim_k (V^k_d)^{1/k}$ existe pour chaque départ $d$.

</div>

<!--
[1 min] Une phrase par étape, sans calcul. La preuve complète est en annexe.

Non expansif : f est monotone et f(x+c) = f(x)+c, donc si x et y diffèrent d'au plus c, leurs images aussi.

[clic 4] Lire le théorème. Transition vers le troisième orateur : « elle existe. Reste à la calculer. »
-->
