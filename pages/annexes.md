---
partie: Annexe
---

# Annexe : plusieurs flèches vers le même état

Avec $m_{pd'}$ flèches de $p$ vers $d'$, l’opérateur devient $F_d(X) = \min_t \max_p \sum_{d'} m_{pd'}\,X_{d'}$. Le marcheur tire alors <strong>une flèche</strong>, en deux temps :

<div class="rows" style="margin-top: 8px">
<div>

**L’état $d'$**, avec probabilité $q_{d'}$

</div>
<div>

surprise moyenne $\;-\sum_{d'} q_{d'}\log q_{d'}$

</div>
<div>

**Une des $m_{pd'}$ flèches**, à chances égales

</div>
<div>

surprise $\log m_{pd'}$ une fois $d'$ connu, donc $\;\sum_{d'} q_{d'}\log m_{pd'}\;$ en moyenne

</div>
</div>

<div class="formal">

$$\text{gain du tour} \;=\; -\sum_{d'} q_{d'}\log\frac{q_{d'}}{m_{pd'}} \;=\; -S_p(q)$$

Chaque flèche est tirée avec probabilité $q_{d'}/m_{pd'}$. $S_p(q)$ est l’<strong>entropie relative</strong>, ou Kullback–Leibler. S’il n’y a qu’une flèche, on retrouve $H(q)$.

</div>

<!--
Image : on tire une ville, puis une des routes qui y mènent. La surprise log m est attachée à la VILLE, donc on la pondère par la probabilité de la ville, q. La probabilité 1/m d'une route a déjà servi, à l'intérieur du log m.

Pour des poids qui ne sont pas entiers, l'image des flèches ne tient plus, mais la formule reste vraie : la preuve (slide suivante) n'utilise que m > 0. Le contrôle prudent (slide 35) en a besoin.
-->

---
partie: Annexe
---

# Annexe : preuve de la formule de Gibbs

Avec des poids $m_{pd'} > 0$ (tous égaux à 1 dans l’exposé). Pour toute loi $q$ sur les issues de $p$, on regroupe les deux termes, puis on applique Jensen au logarithme, qui est concave :

$$\sum_{d'} q_{d'}\,x_{d'} - S_p(q) \;=\; \sum_{d'} q_{d'}\log\frac{m_{pd'}\,e^{x_{d'}}}{q_{d'}} \;\le\; \log\sum_{d'} m_{pd'}\,e^{x_{d'}}$$

Il y a égalité quand le rapport $m_{pd'}\,e^{x_{d'}}/q_{d'}$ ne dépend pas de $d'$, donc pour

$$q_{d'} = \frac{m_{pd'}\,e^{x_{d'}}}{\sum_{c} m_{pc}\,e^{x_{c}}}$$

<!--
Si une issue a q = 0, son terme vaut 0 par convention et l'inégalité reste vraie.
-->

---
partie: Annexe
---

# Annexe : le nombre d’or, payé en entropie

<div class="cols" style="margin-top: 10px">
<div>

**Le gain en d₂.** Aller en d₂ avec probabilité $\frac1\varphi$, en d₃ avec probabilité $\frac1{\varphi^2}$ rapporte

$$\frac1\varphi\log\varphi + \frac2{\varphi^2}\log\varphi = \Big(1+\frac1{\varphi^2}\Big)\log\varphi$$

En d₃, la suite est certaine : gain nul.

</div>
<div>

**Le temps passé en d₂.** On n’entre en d₃ que depuis d₂ :

$$\pi_3 = \frac{\pi_2}{\varphi^2}, \qquad \pi_2 = \Big(1+\frac1{\varphi^2}\Big)^{-1}$$

</div>
</div>

<div class="formal">

$$\text{gain moyen} \;=\; \pi_2\Big(1+\frac1{\varphi^2}\Big)\log\varphi \;=\; \log\varphi$$

Payer l’imprévisibilité redonne exactement ce qu’on avait trouvé en comptant.

</div>

---
partie: Annexe
---

# Annexe : preuve de l’existence

<div class="proof">

**Borne.** $\|w_\lambda\| \le (1-\lambda)\|w_\lambda\| + \|f(0)\|$, donc $\|v_\lambda\| \le \|f(0)\|$.

**Pas d’oscillation.** $\lambda \mapsto v_\lambda$ est définissable, donc monotone près de 0, coordonnée par coordonnée. Elle converge vers un $v$, et les écarts $r_i = \|v_{1/i} - v_{1/(i+1)}\|$ se télescopent : $\sum_i r_i < \infty$.

**Comparaison.** Pour $\lambda = 1/k$, l’équation s’écrit $k\,v_{1/k} = f\big((k-1)\,v_{1/k}\big)$. Avec $\delta_k = \|k\,v_{1/k} - f^k(0)\|$,

$$\delta_k \le \|(k-1)\,v_{1/k} - f^{k-1}(0)\| \le \delta_{k-1} + (k-1)\,r_{k-1}, \qquad \delta_1 = 0$$

**Conclusion.** $\frac{\delta_k}{k} \le \frac1k\sum_{i<k} i\,r_i \to 0$ : on coupe la somme à un rang fixé, les premiers termes sont écrasés par $\frac1k$, les autres sont petits car $\sum r_i$ converge. Donc $\frac1k f^k(0) \to v$.

</div>

<style>
.proof { font-size: 20px; }
.proof p { margin-bottom: 15px; }
</style>

---
partie: Annexe
---

# Annexe : régler l’amortissement

<DampingLab />

<p style="margin-top: 18px">Trop peu, on saute par-dessus. Trop, on n’avance plus. <span class="muted">Ici, l’opérateur échange les deux coordonnées ; θ = 0,5 tombe pile sur la solution.</span></p>

<!--
Question probable : « l'amortissement accélère-t-il ? » Pas forcément. Il garantit la convergence en cassant les cycles, mais ralentit un opérateur qui convergeait déjà.
-->

---
layout: clip
partie: Annexe
---

# Annexe : amortir, c’est attendre un peu

<ManimClip name="promeneurs" alt="Deux promeneurs échangent leurs places sans fin ; dès que chacun peut attendre avec probabilité θ, ils finissent au même endroit" />

<!--
Pourquoi l'amortissement marche-t-il en général, et à quelle vitesse ? Une fois les choix fixés, un jeton se promène au hasard d'état en état. Deux départs différents = deux promeneurs.

[clic 0] Ils se croisent sans fin, comme le point qui saute par-dessus la diagonale.

[clic] Amortir = rester sur place avec probabilité θ. L'un attend, l'autre arrive : même place, donc même avenir. Le départ est oublié, donc l'écart entre les deux états s'éteint.
-->

---
partie: Annexe
---

# Annexe : d’où vient le facteur 1 − θ<sup>ℓ</sup>

- Chaque promeneur attend avec probabilité au moins θ, et suit chaque flèche possible avec probabilité au moins $(1-\theta)\,p_{\min}$. Ces deux nombres sont égaux si $\theta = \frac{p_{\min}}{1+p_{\min}}$.
- Comme il peut attendre, ses états possibles ne diminuent jamais. Tant que les deux ensembles sont disjoints, l’un grandit : sinon il y aurait deux classes finales.
- Ils se rencontrent donc en $\ell \le N$ tours. En un état commun, chacun se trouve avec probabilité au moins $\theta^\ell$.

<div class="formal">

Cette part commune s’annule dans l’écart $\operatorname{sp}(x) = \max_i x_i - \min_i x_i$ :

$$\operatorname{sp}\big(f_\theta^\ell(x) - f_\theta^\ell(y)\big)\ \le\ (1-\theta^\ell)\,\operatorname{sp}(x-y)$$

</div>

<!--
Admis : pour chaque départ, f_θ^ℓ(x) - f_θ^ℓ(y) est bien une moyenne de x - y sur les arrivées d'un tel promeneur, alors que f_θ n'est pas linéaire. L'article le prouve par analyse variationnelle.
-->

---
partie: Annexe
---

# Annexe : amortir un jeu d’entropie

Après le logarithme, Tribun peut rendre une transition <strong>aussi improbable qu’il veut</strong> : il n’y a plus de $p_{\min} > 0$, et le théorème précédent ne s’applique pas tel quel.

L’article de 2023 revient donc aux nombres de trajets et amortit sur eux, avec $c > 0$ :

$$F_d(X) \;\longrightarrow\; c\,X_d + F_d(X)$$

Même vecteur propre, et la croissance $\rho$ devient $\rho + c$ : on retranche $c$ à la fin.

<div class="formal">

Convergence géométrique si, quels que soient les choix fixes, tous les états communiquent. Le facteur dépend du nombre de trajets entre deux états, l’<strong>ambiguïté</strong> du jeu.

</div>

---
partie: Annexe
---

# Annexe : les mots des articles

<table class="lexique">
<thead><tr><th>Ici</th><th>Dans les articles</th></tr></thead>
<tbody>
<tr><td>opérateur monotone, qui commute avec les constantes</td><td><em>Shapley operator</em></td></tr>
<tr><td>chacun voit le coup précédent ; choix simultanés</td><td><em>turn-based, perfect information</em> ; <em>concurrent</em></td></tr>
<tr><td>croissance par tour, en logarithme</td><td><em>mean payoff, escape rate</em></td></tr>
<tr><td>gain du tour, avec des poids : entropie relative</td><td><em>Kullback–Leibler payments</em></td></tr>
<tr><td>f(u) = μ + u</td><td><em>ergodic equation</em></td></tr>
<tr><td>encadrement par les rapports</td><td><em>Collatz–Wielandt certificates</em></td></tr>
<tr><td>une seule classe finale ; tous les états communiquent</td><td><em>unichain</em> ; <em>irreducible</em></td></tr>
<tr><td>un choix fixe par état</td><td><em>policy, stationary positional strategy</em></td></tr>
</tbody>
</table>

<style>
.slidev-layout .lexique { font-size: 18px; }
.slidev-layout .lexique td { padding: 7px 14px 7px 0; }
</style>

---
partie: Annexe
---

# Annexe : à quoi cela sert, et sources

<div class="cols">
<div>

**Contrôle prudent.** Minimiser $\log \mathbb{E}\big[e^{\text{coût total}}\big]$ pénalise fort les gros coûts. Étape par étape, on retrouve $F$.

**Populations.** Freiner la croissance quand on contrôle les taux de reproduction.

**Codage.** Les mots sous contraintes, notre premier exemple.

</div>
<div class="small">

Bolte, Gaubert, Vigeral, *Definable zero-sum stochastic games*, arXiv 1301.1967

Akian, Gaubert, Grand-Clément, Guillaud, *The operator approach to entropy games*, arXiv 1904.05151

Akian, Gaubert, Naepels, Terver, *Solving irreducible stochastic mean-payoff games and entropy games by relative Krasnoselskii–Mann iteration*, arXiv 2305.02458

Asarin et al., *Entropy games and matrix multiplication games*, STACS 2016

</div>
</div>
