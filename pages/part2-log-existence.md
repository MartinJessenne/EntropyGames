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
[1 min] *(Orateur 2)*

Merci. On va changer de question. Jusqu'ici, on demandait : combien de trajets ? Imaginez maintenant un marcheur qui en tire un au hasard, sans vous dire lequel. À vous de parier. La nouvelle question, c'est : à quel point est-il difficile à deviner ?

[click] Le pire pour vous, c'est qu'il donne la même chance à tous les trajets. Son imprévisibilité, qu'on appelle l'entropie, vaut alors le logarithme du nombre de trajets.

[click] Donc compter les trajets, ou mesurer le marcheur le plus imprévisible, c'est la même chose, au logarithme près.

[click] Pourquoi faire ce détour ? Parce qu'un logarithme transforme les produits en sommes. Des trajets qui se multiplient à chaque tour deviennent un gain qui s'ajoute à chaque tour. Et les jeux où l'on additionne des gains, on les connaît bien.
-->

---
partie: 2. Logarithme et existence
article: 2019 · Est-ce un jeu nouveau ?
---

# Le marcheur ne joue pas à pile ou face

<TwoWalkers />

<p v-click="3" style="margin-top: 14px; text-align: center">Il arbitre : être imprévisible <strong>maintenant</strong>, ou garder plus de liberté <strong>ensuite</strong>.</p>

<!--
[1 min 15]

Mais comment être aussi imprévisible, quand on avance lettre par lettre ? Reprenons les mots de trois lettres sans deux B d'affilée. Il y en a cinq. Première idée : jouer chaque lettre à pile ou face. Est-ce que les cinq mots ont la même chance ? *(laisser trois secondes)*

[click] Non. Après un B, le A est forcé. Ces mots-là ont un tirage de moins, donc ils sortent deux fois plus souvent. Et vous, vous pariez dessus.

[click] La bonne méthode : donner à chaque lettre sa part des mots. Trois mots sur cinq commencent par A, donc on tire A trois fois sur cinq. Puis on recommence avec les mots qui restent. À la fin, chaque mot a exactement une chance sur cinq. On ne peut pas faire plus imprévisible.

[click] Regardez le prix à payer : la première lettre est un peu plus facile à deviner qu'à pile ou face. Le marcheur arbitre. Soit il est imprévisible maintenant, soit il garde plus de liberté pour la suite.

> Si on demande pour des mots très longs : la part de A tend vers 1/φ, environ 0,62.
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
[1 min 40 avec le tableau]

Cet arbitrage a une formule, celle de Gibbs. À gauche, en vert, le logarithme du comptage. Ici, x d prime, c'est le logarithme du nombre de trajets qui restent depuis d prime. À droite, le marcheur choisit sa loi q pour maximiser deux termes : la liberté qu'il garde ensuite, et son imprévisibilité maintenant. À partir d'ici, le logarithme est népérien.

[click] La meilleure loi donne à chaque issue sa part de l'avenir : q est proportionnel à exponentielle de x. Ce sont nos trois cinquièmes de tout à l'heure. Vous avez peut-être reconnu un softmax.

[click] La preuve tient en trois lignes. *(Aller au tableau, écrire en parlant.)*

Un : je rassemble les deux termes. J'obtiens la somme des q fois le logarithme de : exponentielle de x, divisé par q.

Deux : le logarithme est concave. Donc, par Jensen, la moyenne des logarithmes est plus petite que le logarithme de la moyenne. Les q se simplifient, et il reste le logarithme de la somme des exponentielles.

Trois : on a égalité quand le rapport est constant, donc quand q est proportionnel à exponentielle de x. C'est exactement la formule.

> À écrire au tableau :
>
> 1. Σ q x + H(q) = Σ q log(eˣ / q)
> 2. ≤ log Σ q · (eˣ / q) = log Σ eˣ
> 3. égalité ⇔ q ∝ eˣ
>
> Si on demande l'unité : log φ vaut 0,69 en bits et 0,48 en népérien. La version avec des poids est slide 27.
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
[1 min 30]

On remplace, dans notre jeu. Avant, Peuple prenait toutes les issues à la fois, et on comptait.

[click] Après, Peuple a disparu. Attention à qui fait quoi : la loi q, c'est Tribun qui la choisit, parce que c'est un maximum, et que c'est lui qui maximise. Il joue donc deux fois : d'abord la flèche, puis la loi. Ensuite, le hasard tire l'issue selon cette loi.

[click] Voici l'opérateur, en logarithme. Despote minimise, Tribun maximise deux fois. Dans la parenthèse, il y a d'abord le gain du tour : c'est l'entropie de la loi choisie. Puis la moyenne de ce qui vient ensuite. C'est l'équation de Bellman d'un jeu à deux joueurs.

[click] Un jeu où l'on regarde le gain moyen par tour, cela porte un nom : c'est un jeu à paiement moyen. Donc non, ce n'est pas un jeu nouveau. C'est la réponse de 2019.

[click] On a envie de dire : jeu classique, donc théorèmes classiques, donc c'est fini. Eh bien non. Tribun a une infinité de lois à sa disposition, et les théorèmes classiques supposent un nombre fini de choix.

[click] Où en est-on ? On compte des trajets. Le logarithme en fait un jeu où l'on gagne un peu à chaque tour. Reste à savoir si ce gain moyen existe.

> Si on demande : dans l'article, chaque flèche a un poids, et le gain devient une entropie relative, ou Kullback–Leibler (slide 26). L'idée du marcheur s'appuie sur Donsker et Varadhan et sur le contrôle sensible au risque ; l'article de 2019 l'étend à deux joueurs.
-->

---
partie: 2. Logarithme et existence
article: 2013 · La croissance existe-t-elle ?
---

# Remplacer k tours par un arrêt au hasard

<TwoHorizons />

<div v-click="2" class="cols" style="margin-top: 14px">
<div>

$$\underbrace{f^k(0)}_{k\text{ tours}} = f\big(\underbrace{f^{k-1}(0)}_{k-1\text{ tours}}\big)$$

</div>
<div>

$$\underbrace{w_\lambda}_{\text{la partie}} = f\big((1-\lambda)\,\underbrace{w_\lambda}_{\text{la même}}\big)$$

</div>
</div>

<div v-click="3" class="formal" style="margin-top: 14px">

λ est la chance d’arrêt : la partie dure $1/\lambda$ tours en moyenne, et rapporte $v_\lambda = \lambda\,w_\lambda$ **par tour**. Vers quoi va $v_\lambda$ quand λ tend vers 0 ?

</div>

<!--
[1 min]

Avec six tours pile, c'est pénible. À six tours de la fin, on ne joue pas comme au dernier tour. Chaque case est donc un autre problème.

[click] L'astuce, c'est de ne plus fixer la durée. Après chaque tour, on lance un dé, et le six arrête tout. J'ai déjà joué dix tours sans faire de six : combien en reste-t-il en moyenne ? Toujours six, parce que le dé ne se souvient de rien. On revient donc à la même case.

[click] À gauche, il faut dérouler toute la chaîne. À droite, la même inconnue est des deux côtés : une seule équation suffit.

[click] Lambda, c'est la chance d'arrêt. La partie dure un sur lambda tours en moyenne, donc le gain par tour, c'est lambda fois w. Petit lambda, longue partie. Toute la question est là : que se passe-t-il quand lambda tend vers zéro ?

> Si on demande pourquoi 1 − λ est à l'intérieur de f : le tour en cours est encaissé à coup sûr, seule la suite risque de ne pas avoir lieu.
>
> Pourquoi w existe et est unique : f n'écarte jamais deux points et 1 − λ < 1, donc x ↦ f((1 − λ)x) est une contraction.
>
> Pourquoi 1/λ tours : si M est la durée moyenne, M = 1 + (1 − λ)M.
-->

---
layout: clip
partie: 2. Logarithme et existence
article: 2013 · La croissance existe-t-elle ?
---

# Et si le gain par tour hésitait sans fin&nbsp;?

<ManimClip name="oscillation" alt="sin(6 ln λ) garde la même allure à tous les grossissements près de zéro ; une courbe sage devient plate et montre sa limite" />

<!--
[1 min]

Voici ce qu'on redoute. En abscisse, lambda : les parties très longues sont tout à gauche, vers zéro. Cette courbe oscille de plus en plus vite quand on s'en approche.

[click] On zoome vers zéro, environ cinq cents fois, puis encore cinq cents fois. On retombe exactement sur la même courbe. Elle reste bornée, et pourtant elle ne se fixe jamais : elle n'a pas de limite. Ce danger est réel : Vigeral, l'un des auteurs, a construit un jeu où cela arrive.

[click] Une courbe sage a le droit d'osciller, elle aussi, mais un nombre fini de fois.

[click] Alors, quand on zoome, les oscillations sortent du cadre. Il ne reste qu'un morceau monotone. Monotone et borné : il a donc une limite. Toute la question devient : est-ce que notre courbe est sage ?
-->

---
partie: 2. Logarithme et existence
article: 2013 · La croissance existe-t-elle ?
---

# On interdit les oscillations infinies

<p class="muted" style="margin-bottom: 8px">Pour quels λ le gain par tour dépasse-t-il un niveau donné&nbsp;?</p>

<TameSets />

<p v-click="1" style="margin: 14px 0 8px"><strong>Structure o-minimale</strong> : une famille d’ensembles assez riche pour décrire notre courbe, mais où chacun, sur la droite, n’a qu’un nombre <strong>fini</strong> de morceaux.</p>

<p v-click="2" style="margin-bottom: 0">Près de 0, la courbe reste donc du même côté de tout niveau : <strong>elle a une limite</strong>.</p>

<div v-click="3" class="formal rows" style="margin-top: 14px; row-gap: 6px">
<div><strong>1976</strong></div><div>Nombre fini de choix : des polynômes suffisent.</div>
<div><strong>2013</strong></div>
<div>

On ajoute $\exp$ et $\log$, dont notre $f$ a besoin (Wilkie, <em>admis</em>).

</div>
</div>

<!--
[1 min]

C'est l'idée de l'article de 2013. Prenez un niveau, en pointillés, et demandez : pour quels lambda la courbe passe-t-elle au-dessus ? La réponse est dessinée sur l'axe. À gauche, une infinité de morceaux, qui s'accumulent vers zéro. À droite, seulement deux.

[click] Une structure o-minimale, c'est une famille d'ensembles assez riche pour décrire notre courbe, mais qui interdit le dessin de gauche : sur la droite, toujours un nombre fini de morceaux.

[click] Du coup, assez près de zéro, la courbe ne traverse plus le niveau. C'est vrai pour tous les niveaux, donc elle se fixe.

[click] Avec un nombre fini de choix, on le savait depuis 1976, grâce aux polynômes. Nos lois sont une infinité, et elles font entrer l'exponentielle et le logarithme. L'article a le droit de les ajouter grâce à un théorème de Wilkie, que l'on admet.

> Si on demande « assez riche » : le gain par tour n'a pas de formule, on ne le connaît que par une équation. Il faut pouvoir dire « le w qui résout l'équation ».
>
> 1976 : Bewley et Kohlberg. Wilkie, 1996, pour l'exponentielle ; le logarithme suit, car c'est son inverse. Admis aussi : une fonction d'une variable y est monotone près de 0.
-->

---
partie: 2. Logarithme et existence
article: 2013 · La croissance existe-t-elle ?
---

# La croissance par tour existe

<v-clicks>

1. <strong>Elle reste bornée.</strong> Le gain par tour $v_\lambda$ ne dépasse pas $\|f(0)\|$.
2. <strong>Elle n’hésite pas.</strong> $v_\lambda$ est monotone près de 0 : elle converge, et son trajet total est fini.
3. <strong>Retour aux k tours pile.</strong> Trajet fini, et $f$ n’écarte jamais deux points : l’écart entre $\frac1k f^k(0)$ et $v_{1/k}$ tend vers 0. Même limite.

</v-clicks>

<div v-click="4" class="formal">

**Théorème** (2013). Si $f$ est non expansif et définissable dans une telle structure, $\frac1k f^k(0)$ converge.

Dans tout jeu d’entropie, $V^\infty_d = \lim_k (V^k_d)^{1/k}$ existe pour chaque départ $d$.

</div>

<Fil v-click="5" :step="3" />

<!--
[1 min]

On peut assembler la preuve, en trois étapes.

[click] Un : le gain par tour reste borné. Il ne dépasse pas ce qu'on peut gagner en un seul tour.

[click] Deux : il n'hésite pas. Près de zéro, il est monotone, donc il converge. Et le chemin qu'il parcourt est de longueur finie.

[click] Trois : on oublie le dé, et on revient aux k tours pile. L'opérateur f n'écarte jamais deux points, et le chemin est fini. Donc l'écart entre les deux gains par tour tend vers zéro : ils ont la même limite. Le calcul complet est en annexe.

[click] D'où le théorème de 2013 : dans tout jeu d'entropie, la croissance par tour existe, pour chaque départ.

[click] On compte des trajets. Le logarithme en fait un jeu où l'on gagne un peu à chaque tour. Ce gain moyen existe. Reste à le calculer : je laisse la parole à [prénom].

> Si on demande « non expansif » : f est monotone et f(x + c) = f(x) + c. Si x et y diffèrent d'au plus c, leurs images aussi.
>
> Pour l'étape 3 : d'un tour au suivant, l'écart entre les deux gains totaux ne grossit que de ce dont v a bougé. Divisé par k, il s'efface (slide 29).
-->
