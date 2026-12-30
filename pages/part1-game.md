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
[45 s]

Cette question, vous la connaissez déjà. Quand des trains s'attendent les uns les autres, on ne retient pas chaque heure de départ. On retient un seul nombre : le temps de cycle, ce qui s'ajoute à chaque tour.

[click] Pour une population, c'est pareil. Chaque année, on multiplie par la même matrice, et on retient un seul nombre : la plus grande valeur propre, le facteur par an.

[click] Nous, on va mesurer une liberté. La liberté de quelqu'un, c'est le nombre de choses qu'il pourrait faire. Et on pose la même question : à chaque étape, par combien ce nombre est-il multiplié ?
-->

---
layout: clip
partie: 1. Le jeu
---

# Une règle coupe des branches, et la croissance ralentit

<ManimClip name="mots" alt="Arbre des mots en A et B : 2, 4, 8, 16 mots sans règle ; 2, 3, 5, 8 quand deux B d'affilée sont interdits" />

<!--
[1 min 15]

Commençons par un exemple minuscule. On écrit des mots avec deux lettres, A et B. Sans aucune règle, j'ai deux choix à chaque lettre. Donc deux mots d'une lettre, quatre mots de deux lettres, puis huit, puis seize. À chaque lettre, on multiplie par deux.

[click] Maintenant, j'ajoute une seule règle : jamais deux B d'affilée. Des branches entières tombent, parce qu'après un B, je suis obligé d'écrire un A. Il reste deux mots, puis trois, puis cinq, puis huit. *(laisser deux secondes)* Vous avez reconnu Fibonacci.

[click] Regardez le facteur, en bas. Il hésite : un virgule cinq, puis un virgule soixante-sept, puis un virgule six. Si on continue, il se stabilise vers un virgule six cent dix-huit : c'est le nombre d'or, phi. Autrement dit, avec cette règle, tout se passe comme si on n'avait plus deux choix par lettre, mais un virgule six cent dix-huit. Ce n'est même pas un nombre entier, et c'est pourtant lui qui décrit la croissance.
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
[45 s]

On peut lire ce nombre comme un prix. Une barre pleine, c'est une lettre totalement libre : elle porte un bit. Avec la règle, il n'en reste que zéro virgule soixante-neuf. La règle nous a donc confisqué presque un tiers de notre liberté.

[click] Voici d'où cela vient. Après un A, soit j'écris encore un A, et il me reste k moins une lettres libres. Soit j'écris un B, le A suivant est forcé, et il en reste k moins deux. C'est bien Fibonacci. La racine k-ième ne garde que le facteur par lettre. Et son logarithme s'appelle l'entropie : c'est le nombre de bits par lettre.

> Si on demande pourquoi un logarithme : pour désigner un mot parmi W, il faut log₂(W) bits.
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
[45 s]

Jusqu'ici, la règle tombait du ciel. Et si elle était l'enjeu d'un conflit ? Voici trois personnages.

[click] Despote gouverne, et il ferme des portes. Il veut le moins de trajets possible.

[click] Tribun voit ce que Despote a choisi, puis il rouvre ce qu'il peut. Il en veut le plus possible.

[click] Et Peuple se déplace où il veut parmi ce qui reste. Attention, Peuple n'est pas un troisième joueur : il n'a pas de but. On ne cherche pas ce qu'il va faire, on compte tout ce qu'il pourrait faire.

[click] Le score, c'est donc le nombre de trajets complets, du premier au dernier tour.
-->

---
layout: clip
partie: 1. Le jeu
---

# Le jeton se dédouble dès que <span class="p">Peuple</span> a le choix

<ManimClip name="jetons" alt="Un jeton part de d2 ; après 1, 2 et 4 tours, on compte 2, 3 et 8 trajets. Depuis d1, il n'y en a toujours qu'un" />

<!--
[1 min 15]

Voici le plateau. On le lit de gauche à droite : Despote choisit une flèche, puis Tribun, puis Peuple. C'est un tour, et on recommence à gauche. Le nombre sur un jeton, c'est le nombre de trajets qui arrivent là.

[click] Je pars de d2. Despote n'a qu'une flèche. Tribun, lui, peut aller en p1 ou en p2. En p1, on finit dans d1, qui est une prison. Il prend donc p2. Là, Peuple a deux issues, et le jeton se dédouble : deux trajets.

[click] Au tour suivant, Despote peut se défendre. Depuis d3, il prend la flèche du bas, celle qui mène à t4, et Peuple n'a plus qu'une seule issue, vers d2. Total : trois trajets.

[click] On accélère. Cinq, puis huit. *(laisser deux secondes)* C'est encore Fibonacci.

[click] Et si je pars de d1 ? Despote fait tourner Peuple en rond. Un seul trajet, pour toujours. Retenez-le : la réponse dépend de l'endroit d'où l'on part.
-->

---
partie: 1. Le jeu
---

# Personne n’a imposé la règle : <span class="d">Despote</span> l’a inventée

<GameGraph />

<p style="margin-top: 20px">Avec cette flèche, d₂ se joue comme après un A (deux suites) et d₃ comme après un B (une seule).</p>

<!--
[45 s]

C'est exactement le jeu des mots : d2 se joue comme après un A, d3 comme après un B. Sauf que personne n'a écrit la règle « jamais deux B ». C'est Despote qui l'a inventée, parce que c'est son meilleur coup.

*(Cliquer sur « Retirer la flèche ».)*

La preuve : je lui retire cette flèche. Il doit maintenant passer par t3, Tribun prend p4, et le nombre de trajets double à chaque tour. À elle seule, cette flèche valait zéro virgule trente et un bit par tour.

*(Cliquer sur « Remettre la flèche » avant de passer à la suite.)*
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
[45 s]

Comment a-t-on calculé ces nombres ? En partant de la fin. Avec zéro tour, il y a un seul trajet : ne pas bouger.

[click] J'ajoute un tour devant. Depuis d2, Tribun compare un trajet par p1 et deux par p2 : il prend deux. Depuis d3, Despote prend le plus petit : un.

[click] Encore un tour. Je ne regarde que la colonne d'avant. Depuis d2 : deux plus un, trois. Depuis d3 : je recopie la case de d2, donc deux.

[click] Et ainsi de suite. C'est la programmation dynamique, celle de Bellman.

[click] La croissance vaut un depuis la prison, et phi depuis les deux autres états.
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
[1 min]

Ce qu'on vient de faire dans le tableau tient en une formule. On la construit à l'envers, du dernier coup au premier. Peuple peut tout prendre : on additionne ses issues.

[click] Avant lui, Tribun choisit : on garde le plus grand.

[click] Et avant Tribun, Despote choisit : on garde le plus petit.

[click] Mis bout à bout : un minimum, un maximum, une somme. X d prime, c'est le nombre de trajets disponibles si on arrive en d prime. Cet opérateur, on l'appelle grand F. Il fait tout simplement un tour de jeu.

[click] Pour jouer k tours, on applique F k fois, en partant de un partout. Et la croissance par tour, c'est la limite de la racine k-ième. Je dis « la limite », mais attention : pour l'instant, rien ne nous dit qu'elle existe.

> Si on demande : les articles donnent aussi un poids à chaque flèche (slide 26).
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
[1 min]

Dans notre exemple, on a reconnu Fibonacci, et la réponse est tombée toute seule. Pour un jeu quelconque, il reste trois questions, et chacune a son article. La première : est-ce un jeu nouveau ? L'article de 2019 répond en lisant le comptage en logarithme. On commence par lui, parce qu'il donne le langage des deux autres.

[click] La deuxième : la croissance existe-t-elle toujours ? C'est l'article de 2013. Son idée : interdire les oscillations sans fin.

[click] La troisième : comment la calculer ? C'est l'article de 2023. On répète un tour, mais sans aller trop loin.

[click] Si vous ne retenez qu'une chose, c'est cette phrase. *(lentement)* On compte des trajets. Le logarithme en fait un jeu où l'on gagne un peu à chaque tour. Ce gain moyen existe. Et on sait le calculer. *(pause)* Je laisse la parole à [prénom].

> Si on demande pourquoi trois articles sur ce jeu : la fable aide à retenir, mais le même opérateur sort du contrôle prudent, où l'on minimise log E[exp(coût)], et du contrôle de populations (slide 35).
-->
