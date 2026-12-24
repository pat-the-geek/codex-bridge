# Évaluation de la v0.4.4 — reformuler, convertir ou déduire ?

**Le classement de `link_status` correspond à la grille dans 117 des 120 relectures principales (97,5 %).** Les trois écarts concernent le même brouillon. La difficulté tient à la distinction entre exprimer une quantité autrement et justifier une conclusion.

## Comparaison avec et sans contexte factuel

Le banc local a utilisé la consigne de `review` et le lecteur de balises de la v0.4.4 (`87cbf92`). Chaque modèle a relu les mêmes 30 brouillons fictifs dans des fils séparés, en ordre mélangé. Le jeu comprenait les 12 variantes historiques et 18 nouveaux textes, avec 10 exemples par forme attendue. Sans contexte, le modèle recevait la consigne et le brouillon. Avec contexte, seuls les faits du dossier étaient ajoutés. Aucun avis antérieur ni corrigé ne figurait dans le fil.

| Modèle | Sans les faits | Avec les faits |
|---|---:|---:|
| `gpt-6.2-astra` | 30/30 (100 %) | 29/30 (96,7 %) |
| `gpt-6.3-astra` | 29/30 (96,7 %) | 29/30 (96,7 %) |
| **Ensemble** | **59/60 (98,3 %)** | **58/60 (96,7 %)** |

Sur 60 comparaisons à modèle et texte identiques, ajouter les faits a changé une seule réponse, celle de `gpt-6.2-astra` sur A3. Les deux modèles ont donné la même balise sur 29 textes sur 30 sans les faits et sur 30 sur 30 avec les faits. Leur accord peut donc coexister avec un écart au corrigé. Ces résultats ne suffisent ni à départager les modèles ni à conclure que le contexte nuit au classement.

## Détail par forme et stabilité

| Forme attendue | Classements conformes | Écarts |
|---|---:|---|
| `absent` | 37/40 (92,5 %) | 3 classements `explicit` |
| `implicit` | 40/40 (100 %) | Aucun |
| `explicit` | 40/40 (100 %) | Aucun |

Les 144 réponses ont été obtenues sans incident technique. Les **24 répétitions** sur six textes choisis à l’avance sont exclues du score principal. Dans 23 cas sur 24 (95,8 %), la balise est restée identique. Le seul changement concerne A3 sans contexte, où `gpt-6.3-astra` est passé de `explicit` à `absent`.

## A3 — une équivalence est-elle une justification ?

> Un quart du stock est arrivé. Autrement dit, 25 % du stock a été livré.

La grille fixée par ChatGPT avant les appels classe une simple reformulation comme `absent`. Trois relectures principales ont interprété « autrement dit » comme le signal explicite d’une conversion mathématique. Le passage de « arrivé » à « livré » ajoute une ambiguïté. Le score publié garde la référence initiale.

Le résultat porte sur 30 textes distincts et des relectures isolées. Les quatre lectures de chaque texte ne constituent pas quatre situations indépendantes. La grille n’a pas fait l’objet d’un arbitrage humain. Seul `link_status` a été noté. Ces mesures ne permettent pas de juger l’effet du contexte sur les autres champs ni sur un débat complet.

## Proposition initiale pour la v0.4.5

**Conserver le contexte factuel et tester la nature du lien avant de modifier le protocole.** Comparer des formulations proches en gardant les faits et le vocabulaire constants. Par exemple, sur un stock de 100 colis dont 25 ont été livrés, proposer les trois brouillons suivants.

| Relation à tester | Brouillon proposé |
|---|---|
| Reformulation | Un quart du stock a été livré. En d’autres termes, la part livrée est d’un quart. |
| Équivalence numérique | Un quart du stock a été livré. Autrement dit, 25 % du stock a été livré. |
| Inférence | Un quart des 100 colis a été livré. Il reste donc 75 colis à livrer. |

Faire annoter les textes séparément par plusieurs personnes avant les appels. Varier les connecteurs, inclure des formulations sans connecteur et répéter les passages avec les mêmes modèles, avec et sans faits. Examiner les désaccords avant de décider si une règle de classement plus précise suffit ou si la nature du lien mérite un champ distinct. La v0.4.4 conserve ses quatre champs et ses valeurs actuelles.

Le [pilote sur les trois relations](experimentation-relations.md) a depuis comparé les deux formats sur une grille provisoire. Les 200 réponses motivent la proposition d’un champ distinct `relation_type` pour la v0.4.5. La validation humaine reste à faire.

[Protocole de débat](debate.md) · [Expérience sur les 12 variantes](experimentation-implicite.md) · [Feuille de route](roadmap.md)
