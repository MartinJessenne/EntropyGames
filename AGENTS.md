# EntropyGames : contexte pour les agents et pour l'équipe

Le [README](README.md) dit comment lancer, éditer et publier, et fixe les couleurs et les notations. Ce fichier contient ce qui ne se voit pas dans le code : pourquoi l'exposé est construit ainsi, et ce qu'il ne faut pas casser.

## L'objectif

- 25 minutes à trois, puis 5 minutes de questions. Le public ne connaît pas le sujet, l'enseignant si.
- **Tout le monde doit repartir avec l'idée générale**, même sans avoir suivi les preuves : « On compte des trajets. Le logarithme en fait un jeu où l'on gagne un peu à chaque tour. Ce gain moyen existe. Et on sait le calculer. »
- L'apport de chaque article doit être net. L'ordre de l'exposé (2019, 2013, 2023) n'est pas celui des dates : 2019 donne le langage des deux autres.

## L'enchaînement, et pourquoi

- **La slide du dé (15) vient avant les courbes en λ (16, 17)** : c'est elle qui définit λ. Les courbes sont incompréhensibles sans elle.
- **Le dé est un détour.** La question porte sur k tours pile ; on la résout pour un arrêt au hasard, puis on revient aux k tours (étape 3 de la slide 18). Toujours dire ce retour.
- La slide 19 réutilise le dé (« même problème, donc même coup »).
- Les poids $m_{pd'}$ et l'entropie relative $S_p(q)$ restent en annexe. Dans l'exposé, toutes les flèches valent 1.

## Les figures

- **Montrer deux cas face à face**, celui qui marche et celui qui coince. Une figure qui montre un résultat sans rien à quoi le comparer n'aide pas.
- **Une idée par slide.** Une troisième idée va dans les notes ou en annexe.
- **Aucune donnée inventée.** Les nombres viennent de `lib/game.js`, avec un test. Un exemple ajouté au jeu est annoncé comme tel (slide 19).
- La figure finale doit se comprendre sans animation, car le PDF n'imprime que le dernier état.

## Les confusions à prévenir

| On croit que… | En fait |
| :--- | :--- |
| Peuple est un troisième joueur | Il n'a pas de but : on compte tout ce qu'il pourrait faire. |
| Peuple choisit la loi $q$ | C'est Tribun. Il choisit la flèche, puis la loi ; ensuite le hasard tire. |
| Le marcheur tire à pile ou face | Il donne à chaque lettre sa part des mots, pour que tous les mots aient la même chance. |
| Jeu à paiement moyen, donc théorèmes classiques | Tribun a une infinité de lois ; les théorèmes classiques en supposent un nombre fini. |
| L'encadrement prouve que la croissance existe | L'existence vient de 2013. L'encadrement sert à calculer. |
| L'oscillation de la slide 16 et celle de la slide 21 sont la même | En 16, la réponse pourrait ne pas exister. En 21, elle existe et l'algorithme tourne en rond. |
| 2023 invente l'amortissement | La méthode est connue (Krasnoselskii–Mann). L'article prouve sa vitesse. |
| La vitesse de 2023 s'applique telle quelle aux jeux d'entropie | Non : l'article amortit $F$ au lieu de $f$ et demande que tous les états communiquent. |

## Le script

- Les notes contiennent le **texte exact à dire**, au format décrit dans le README. Phrases courtes, formules écrites comme on les prononce.
- Changer une slide oblige à relire son texte : chaque `[click]` doit correspondre à un clic réel. Aucun test ne le vérifie, il faut avancer la slide en mode présentateur.
- Changer un nombre ou un exemple oblige à le chercher ailleurs : la slide 13 cite les 3/5 de la slide 12, la slide 19 cite le dé de la slide 15.
- Les renvois « slide 26 » à « slide 35 » visent les annexes. Ajouter ou retirer une slide les décale.
- Ce qui est admis se dit à l'oral : Wilkie, la monotonie près de 0, Ishikawa, l'ellipsoïde.

## Avant de publier

1. `npm test`, puis `npm run build`.
2. Regarder **chaque clic** des slides touchées : un texte qui déborde ne se voit pas dans les tests.
3. `npm run export`, puis regarder les pages touchées du PDF.
4. Un push sur `main` met le site à jour aussitôt, script compris. Prévenir les deux autres.
5. Si l'étape `deploy-pages` échoue avec « No artifacts named "github-pages" », c'est GitHub : relancer le workflow suffit.

`slidev export-notes` n'imprime que la page de titre, car les adresses du site utilisent `#`. Utiliser `npm run script`.

## Code

- Un commentaire dit ce que le code fait et garantit, jamais ce qu'il faisait avant : l'historique est dans Git.
- Supprimer ce qui ne sert plus au lieu de le garder « au cas où ».
- Aucune attribution à une IA dans les commits.

## Reste à faire

- Remplacer les `[prénom]` dans les notes des slides 1, 10 et 18.
- Répéter en entier avec un chronomètre. La slide 13 (1 min 40, preuve au tableau) est la plus serrée.
