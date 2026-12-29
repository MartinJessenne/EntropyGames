---
partie: 1. Le jeu
---

# À chaque étape, de combien cela croît-il&nbsp;?

<div class="rows three" style="margin-top: 44px; row-gap: 38px">
<div><strong>Des trains</strong> qui s’attendent</div><div class="muted">chaque départ ajoute un délai</div><div class="big">+ temps de cycle</div>
<div v-click="1"><strong>Une population</strong></div><div v-click="1" class="muted">chaque année multiplie par la même matrice</div><div v-click="1" class="big">× valeur propre</div>
<div v-click="2"><strong>Une liberté</strong></div><div v-click="2" class="muted">chaque étape multiplie les possibilités</div><div v-click="2" class="big">× ?</div>
</div>

<!--
[45 s] Partir du cours : dans une ligne de trains, on ne retient pas chaque date de départ, on retient le temps de cycle.

[clic] Même geste pour une population : on oublie le détail, on garde le facteur par an.

[clic] Notre objet : la liberté de quelqu'un. On la mesure en comptant ce qu'il pourrait faire, et on demande encore le facteur par étape.
-->

---
layout: clip
partie: 1. Le jeu
---

# Une règle coupe des branches, et la croissance ralentit

<ManimClip name="mots" alt="Arbre des mots en A et B : 2, 4, 8, 16 mots sans règle ; 2, 3, 5, 8 quand deux B d'affilée sont interdits" />

<!--
[1 min 15] On écrit des mots avec A et B. Sans règle : deux choix par lettre, donc fois 2 à chaque lettre.

[clic] Une seule règle : jamais deux B d'affilée. Des branches entières tombent. Laisser le public reconnaître 2, 3, 5, 8.

[clic] Le facteur hésite, puis se stabilise vers le nombre d'or. Dire : « avec la règle, on a 1,618 choix par lettre au lieu de 2 ».
-->

---
partie: 1. Le jeu
---

# 1,618 choix par lettre au lieu de 2 : la règle a un prix

<div class="cols" style="margin-top: 30px">
<div>

**Sans règle**, chaque lettre porte 1 bit.

<div class="bit"></div>

**Avec la règle**, il en reste 0,69.

<div class="bit" style="width: 69.4%"></div>

<p class="muted">C’est la liberté qui reste à celui qui écrit.</p>

</div>
<div v-click class="formal" style="margin-top: 0">

Après un A, $a_k$ façons d’écrire $k$ lettres :

$$a_k = a_{k-1} + a_{k-2}$$

$$\text{croissance}\quad \lim_{k\to\infty}\,(a_k)^{1/k} = \varphi$$

$$\text{entropie}\quad \log_2 \varphi \approx 0{,}69$$

</div>
</div>

<style>
.bit { height: 26px; border-radius: 4px; background: var(--ink); margin: 0 0 26px; }
</style>

<!--
[45 s] L'image d'abord : une barre pleine, c'est une lettre totalement libre. La règle en retire environ un tiers.

[clic] Ensuite seulement la formule. Après un A on écrit A, et il reste k-1 lettres libres ; ou B puis A forcé, et il en reste k-2. C'est Fibonacci.
La racine k-ième efface les constantes : elle ne garde que le facteur par lettre.
Pour désigner un mot parmi W, il faut log2(W) bits : c'est pour cela que le logarithme s'appelle une entropie.
-->

---
partie: 1. Le jeu
---

# Et si la règle était l’enjeu d’un conflit&nbsp;?

<div class="cast">
<div v-click="1"><h2 class="d">Despote</h2><p>gouverne et ferme des portes.</p><p class="muted">Il veut le <strong>moins</strong> de trajets.</p></div>
<div v-click="2"><h2 class="t">Tribun</h2><p>voit ce choix, puis rouvre ce qu’il peut.</p><p class="muted">Il veut le <strong>plus</strong> de trajets.</p></div>
<div v-click="3"><h2 class="p">Peuple</h2><p>se déplace où il veut parmi ce qui reste.</p><p class="muted">Il ne veut rien : on <strong>compte</strong> ce qu’il pourrait faire.</p></div>
</div>

<p v-click="4" class="big" style="margin-top: 36px">Score d’une partie de k tours : le nombre de trajets complets, du premier au dernier tour.</p>

<p class="muted small">Jeu inventé par Asarin et ses coauteurs, 2016</p>

<style>
.cast { display: grid; grid-template-columns: repeat(3, 1fr); gap: 40px; margin-top: 36px; }
.cast h2 { font: 700 32px/1.2 var(--display); margin: 0 0 12px; }
.cast p { margin-bottom: 10px; }
</style>

<!--
[45 s] Fable d'Asarin et ses coauteurs, 2016.

[clics] Présenter les trois personnages dans l'ordre où ils jouent. Insister sur Peuple : ce n'est PAS un troisième joueur, il n'a pas de but. On ne se demande pas ce qu'il va faire, on compte tout ce qu'il pourrait faire.

[clic] D'où le score. Le dire lentement : on compte des trajets ENTIERS de k tours, pas les choix ouverts au dernier tour. La croissance par tour est le facteur moyen d'un tour à l'autre.
-->

---
layout: clip
partie: 1. Le jeu
---

# Le jeton se dédouble dès que <span class="p">Peuple</span> a le choix

<ManimClip name="jetons" alt="Un jeton part de d2 ; après 1, 2 et 4 tours, on compte 2, 3 et 8 trajets. Depuis d1, il n'y en a toujours qu'un" />

<!--
[1 min 15] Lire le graphe de gauche à droite : un tour, trois coups, puis on recommence à gauche. Le nombre sur le jeton = trajets qui arrivent là.

[clic] Depuis d2 : Despote n'a qu'une flèche. Tribun évite p1, qui mène à la prison d1, et prend p2. Peuple a deux issues : le jeton se dédouble.

[clic] Au tour suivant, depuis d3, Despote peut fermer : par t4 tout est forcé vers d2.

[clic] On accélère : 5, puis 8. Demander : « vous reconnaissez ? »

[clic] Depuis d1, Despote fait tourner Peuple en rond : un seul trajet, pour toujours. Retenir : la réponse dépend du départ.
-->

---
partie: 1. Le jeu
---

# Personne n’a imposé la règle : <span class="d">Despote</span> l’a inventée

<GameGraph />

<p style="margin-top: 20px">Avec cette flèche, d₂ se joue comme après un A (deux suites) et d₃ comme après un B (une seule).</p>

<!--
[45 s] C'est le jeu des mots, mais la règle « jamais deux B » est devenue le meilleur coup de Despote.

DÉMO : cliquer sur « Retirer la flèche ». Despote n'a plus son meilleur coup, il doit passer par t3, et Tribun prend p4. Tout double à chaque tour.
Cette seule flèche valait 0,31 bit par tour. La remettre avant de passer à la suite.
-->

---
partie: 1. Le jeu
---

# Pour jouer k tours, on part de la fin

Je sais résoudre le jeu à $k-1$ tours. J’ajoute <strong>un seul tour devant</strong>.

<table style="margin: 26px 0">
<thead><tr><th>tours</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead>
<tbody>
<tr><td>depuis d₁</td><td>1</td><td v-click="1">1</td><td v-click="2">1</td><td v-click="3">1</td><td v-click="3">1</td><td v-click="3">1</td></tr>
<tr><td>depuis d₂</td><td>1</td><td v-click="1">2</td><td v-click="2">3</td><td v-click="3">5</td><td v-click="3">8</td><td v-click="3">13</td></tr>
<tr><td>depuis d₃</td><td>1</td><td v-click="1">1</td><td v-click="2">2</td><td v-click="3">3</td><td v-click="3">5</td><td v-click="3">8</td></tr>
</tbody>
</table>

<p v-click="4">Croissance par tour : <strong>1</strong> depuis la prison d₁, <strong>φ</strong> depuis d₂ et d₃.</p>

<!--
[45 s] C'est Bellman à horizon fini. Avec 0 tour, un seul trajet : ne pas bouger.

[clic] Un tour. Depuis d2, Tribun compare 1 (par p1) et 1+1 (par p2) : il prend 2. Depuis d3, Despote prend le plus petit, par t4 : 1.

[clic] Colonne 2 : on ne lit que la colonne 1. d2 = 2+1, d3 = la case d2 d'avant.

[clics] Les colonnes suivantes, puis la conclusion.
-->

---
partie: 1. Le jeu
---

# Un tour, trois gestes, une formule

<div class="rows" style="margin-top: 26px">
<div class="p">Peuple peut tout prendre</div><div>on <strong>additionne</strong> ses issues</div>
<div v-click="1" class="t">Tribun choisit</div><div v-click="1">on garde le <strong>plus grand</strong></div>
<div v-click="2" class="d">Despote choisit avant lui</div><div v-click="2">on garde le <strong>plus petit</strong></div>
</div>

<div v-click="3" class="formal" style="margin-top: 34px">

$$F_d(X) \;=\; \despote{\min_{t}}\ \tribun{\max_{p}}\ \peuple{\sum_{p \to d'} X_{d'}}$$

</div>

<div v-click="4" style="margin-top: 22px">

Nombre de trajets : $V^k = F(V^{k-1})$, avec $V^0 = (1,\dots,1)$.<br>Croissance par tour : $V^\infty_d = \lim_k\,(V^k_d)^{1/k}$.

</div>

<!--
[1 min] La formule se lit de droite à gauche, dans l'ordre inverse du jeu : c'est ce qu'on vient de faire dans le tableau.

[clics] Les trois gestes en mots, puis [clic] la formule. X_d' = nombre de trajets disponibles depuis d'. La somme porte sur les flèches qui sortent de p.
Si on demande : les articles donnent aussi un poids à chaque flèche (slide 26).

[clic] On itère F. Pointer le « lim » : rien ne dit encore qu'elle existe.
-->

---
partie: 1. Le jeu
---

# Trois questions, trois articles

<div class="rows questions">
<div class="muted">2019</div><div class="big">Est-ce un jeu nouveau&nbsp;?</div><div>Lire le comptage en logarithme</div>
<div v-click="1" class="muted">2013</div><div v-click="1" class="big">La croissance existe-t-elle&nbsp;?</div><div v-click="1">Interdire les oscillations sans fin</div>
<div v-click="2" class="muted">2023</div><div v-click="2" class="big">Comment la calculer&nbsp;?</div><div v-click="2">Répéter un tour, sans aller trop loin</div>
</div>

<Fil v-click="3" :step="1" />

<style>
.rows.questions { grid-template-columns: max-content max-content 1fr; margin-top: 30px; row-gap: 30px; }
</style>

<!--
[1 min] Transition vers le deuxième orateur. Pour chaque article : la question, puis son idée, en une phrase.

Pourquoi trois articles sur ce jeu ? « La fable aide à retenir, mais le même opérateur sort du contrôle prudent, où l'on minimise log E[exp(coût)], et du contrôle de populations. » (Détails slide 35.)

« Dans l'exemple on a reconnu Fibonacci. Pour un jeu quelconque, il faut répondre à trois questions. »
L'ordre de l'exposé n'est pas l'ordre des dates : la réponse de 2019 donne le langage des deux autres.

[clic] LE FIL, à dire mot pour mot. Il revient à la fin de chaque étape, avec un cran de plus :
« On compte des trajets. Le logarithme en fait un jeu où l'on gagne un peu à chaque tour. Ce gain moyen existe. Et on sait le calculer. »
Si vous ne retenez qu'une chose, c'est cette phrase.
-->
