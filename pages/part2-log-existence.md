---
partie: 2. Logarithme et existence
article: 2019 · Est-ce un jeu nouveau ?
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
article: 2019 · Est-ce un jeu nouveau ?
---

# Le marcheur ne joue pas à pile ou face

<ManimClip name="marcheur" alt="Treize mots de cinq lettres : 8 commencent par A, 5 par B. Le marcheur écrit A avec probabilité 8/13, puis 1/φ à la limite" />

<p v-click="3" class="retenir">Il arbitre : être imprévisible <strong>maintenant</strong>, ou garder plus de liberté <strong>ensuite</strong>.</p>

<style>
.slidev-layout .retenir { position: absolute; inset: auto 46px 36px; margin: 0; text-align: center; }
</style>

<!--
[1 min 15] Treize mots de cinq lettres sont permis. Un ticket chacun.

[clic] AVANT de cliquer, demander : « à la première lettre, il joue à pile ou face ? » Non : 8 tickets commencent par A, 5 par B. Écrire B oblige à écrire A ensuite, donc B mène à moins d'avenir.

[clic] On recommence à chaque ligne. Les billes tombent au hasard avec ces proportions : chaque mot en reçoit autant. (Les billes montrent des tirages équilibrés, pas une simulation statistique.)

[clic] Avec des mots très longs, 1/phi et 1/phi².
Lire la phrase affichée. Piège : il ne cherche pas la lettre la moins prévisible, ce serait pile ou face. C'est le mot ENTIER qui doit être le moins prévisible possible.
-->

---
partie: 2. Logarithme et existence
article: 2019 · Est-ce un jeu nouveau ?
---

# Cet arbitrage a une formule, celle de Gibbs

$$\peuple{\log\sum_{d'} e^{x_{d'}}} \;=\; \max_{q}\Big(\ \underbrace{\sum_{d'} q_{d'}\,x_{d'}}_{\text{liberté ensuite}} \;+\; \underbrace{H(q)}_{\text{imprévisible maintenant}}\Big)$$

<div v-click="1" class="cols" style="margin-top: 30px">
<div>

**La meilleure loi** donne à chaque issue sa part de l’avenir :

$$q_{d'} \propto e^{x_{d'}}$$

</div>
<div>

**L’imprévisibilité** de ce tour est l’entropie de $q$ :

$$H(q) = -\sum_{d'} q_{d'}\log q_{d'}$$

</div>
</div>

<div class="muted">

Ici $\log$ est le logarithme népérien, l’inverse de $e^x$. Diviser par $\ln 2$ pour lire des bits.

</div>

<p v-click="2" class="muted">Preuve au tableau, en trois lignes.</p>

<!--
[1 min 40 avec le tableau] x_d' = log du nombre de trajets qui restent depuis d'. Lire les deux accolades avec les mots de la slide précédente AVANT de lire les symboles.
Dire le changement d'unité : la première partie comptait en bits (0,69 par lettre), ici log phi vaut 0,48.

[clic] La loi optimale : e^x compte les trajets qui passent par d'. C'est le 8/13 de tout à l'heure, et c'est un softmax.

[clic] AU TABLEAU :
1. Regrouper : Σ q x + H(q) = Σ q log( e^x / q ).
2. Jensen, le log est concave : ≤ log Σ q · (e^x / q) = log Σ e^x.
3. Égalité quand e^x / q ne dépend pas de d', donc q proportionnel à e^x.
(La version écrite, avec des poids, est slide 27.)
-->

---
partie: 2. Logarithme et existence
article: 2019 · Est-ce un jeu nouveau ?
---

# <span class="p">Peuple</span> disparaît, le hasard prend sa place

<div class="rows" style="row-gap: 12px">
<div class="muted">Avant</div><div>Peuple prend <strong>toutes</strong> les issues, et on compte.</div>
<div v-click="1" class="muted">

Après

</div>
<div v-click="1">

<span class="t">Tribun</span> choisit la loi $q$ (c’est un max), encaisse $H(q)$, et le <strong>hasard</strong> tire l’issue.

</div>
</div>

<div v-click="2" class="formal" style="margin-top: 14px">

$$f_d(x) \;=\; \despote{\min_{t}}\ \tribun{\max_{p}\ \max_{q}}\Big(\ \underbrace{H(q)}_{\text{gain du tour}} + \underbrace{\sum_{d'} q_{d'}\,x_{d'}}_{\text{moyenne de la suite}}\Big)$$

</div>

<div v-click="3" style="margin-top: 14px">

Un gain, plus la moyenne de la suite : c’est un <strong>jeu à paiement moyen</strong>, et $\log V^k = f^k(0)$.

</div>

<p v-click="4"><span class="trouble">Mais</span> Tribun a une <strong>infinité</strong> de lois ; les théorèmes classiques en supposent un nombre fini.</p>

<Fil v-click="5" :step="2" />

<!--
[1 min 30] Réponse à la première question (2019) : non, le jeu n'est pas nouveau.

[clic] Bien dire qui fait quoi. Ce n'est PAS Peuple qui choisit la loi : Peuple a disparu. Tribun joue deux fois, la flèche puis la loi, et le hasard tire selon cette loi.
[clic] C'est l'équation de Bellman, à deux joueurs, sans facteur d'escompte.

[clic] « Paiement moyen » : on regarde le gain moyen par tour, (1/k) log V^k.

[clic] LE piège. On ne peut pas dire « jeu classique, donc théorèmes classiques » : Tribun a une INFINITÉ de lois à sa disposition. L'existence de la limite ne se déduit donc pas des résultats connus : c'est la deuxième question.

[clic] Le fil : « On compte des trajets. Le logarithme en fait un jeu où l'on gagne un peu à chaque tour. » Reste : ce gain moyen existe-t-il ?

Si on demande : dans l'article, chaque flèche a un poids, et le gain devient une entropie relative, ou Kullback–Leibler (slide 26). L'idée du marcheur s'appuie sur Donsker et Varadhan et sur le contrôle sensible au risque ; l'article de 2019 l'étend à deux joueurs.
-->

---
layout: clip
partie: 2. Logarithme et existence
article: 2013 · La croissance existe-t-elle ?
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
article: 2013 · La croissance existe-t-elle ?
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

**1976**, nombre fini de choix : des polynômes suffisent.

**2013** : on admet aussi $\exp$ et $\log$, dont notre $f$ a besoin. La courbe du gain par tour reste sage (Wilkie, <em>admis</em>).

</div>

<!--
[1 min] L'article de 2013. Donner le mot « o-minimal » seulement après les deux dessins.

[clic] Riche : le gain par tour n'a pas de formule, on ne le connaît que par une équation. Il faut une famille stable par « il existe ».
[clic] Sage : l'ensemble des zéros de sin(ln λ) est une infinité de points isolés, donc exclu.
[clic] Pourquoi un nouvel article ? En 1976, Bewley et Kohlberg règlent le cas d'un nombre fini de choix : des équations polynomiales décrivent tout, donc pas d'oscillation sans fin. Avec une infinité de lois, l'exponentielle et le logarithme apparaissent. 2013 garde le raisonnement et élargit la famille de fonctions.
ADMIS, le dire : le théorème de Wilkie (l'exponentielle est permise), et le fait qu'une fonction d'une variable y est monotone près de 0.

Si on demande : Wilkie ajoute l'exponentielle en 1996, et le logarithme suit, car c'est son inverse.
-->

---
partie: 2. Logarithme et existence
article: 2013 · La croissance existe-t-elle ?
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
article: 2013 · La croissance existe-t-elle ?
---

# La croissance par tour existe

<v-clicks>

1. <strong>Elle reste bornée.</strong> Le gain par tour $v_\lambda$ ne dépasse pas $\|f(0)\|$.
2. <strong>Elle n’hésite pas.</strong> $v_\lambda$ est monotone près de 0 : elle converge, et son trajet total est fini.
3. <strong>L’écart s’efface.</strong> $f$ n’écarte jamais deux points : d’un tour au suivant, l’écart ne grossit que de ce dont $v_\lambda$ a bougé. Rapporté à $k$, il tend vers 0.

</v-clicks>

<div v-click="4" class="formal">

**Théorème** (2013). Si $f$ est non expansif et définissable dans une telle structure, $\frac1k f^k(0)$ converge.

Dans tout jeu d’entropie, $V^\infty_d = \lim_k (V^k_d)^{1/k}$ existe pour chaque départ $d$.

</div>

<Fil v-click="5" :step="3" />

<!--
[1 min] Une phrase par étape, sans calcul. La preuve complète est en annexe.

Non expansif : f est monotone et f(x+c) = f(x)+c, donc si x et y diffèrent d'au plus c, leurs images aussi.

[clic 4] Lire le théorème.

[clic 5] Le fil : « On compte des trajets. Le logarithme en fait un jeu où l'on gagne un peu à chaque tour. Ce gain moyen existe. » Transition vers le troisième orateur : « reste à le calculer ».
-->
