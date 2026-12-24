# Pilote sur la nature du lien — vers `relation_type` en v0.4.5

**La balise facilite la lecture automatique.** Les deux formats donnent le même classement pour chacun des 18 textes. Avec une balise, le programme extrait directement 72 réponses sur 72. En prose, une recherche simple par mots-clés en extrait 59 sur 72. Les 13 autres demandent une relecture, notamment quand le modèle décrit une équivalence intermédiaire avant de conclure à une inférence.

## Ce que mesurent les 200 réponses

Le pilote reprend l’étape `review` de la v0.4.4 avec deux consignes expérimentales. Les deux donnent les mêmes définitions. L’une demande de nommer la relation dans le commentaire, l’autre ajoute une cinquième balise, par exemple `[relation:equivalence]`. Chaque appel utilise un fil neuf, sans avis préalable ni corrigé.

Les modèles `gpt-6.2-astra` et `gpt-6.3-astra` ont relu six séries de trois textes avec et sans faits, dans les deux formats. Cela donne 144 relectures principales. Les 48 répétitions sur six textes et les huit lectures du cas historique du quart de stock restent hors score.

| Mesure | Prose | Balise |
|---|---:|---:|
| Accord avec la grille sur les reformulations | 24/24 | 24/24 |
| Accord sur les équivalences | 24/24 | 24/24 |
| Accord sur les inférences | 20/24 | 20/24 |
| Accord global après relecture | 68/72 (94,4 %) | 68/72 (94,4 %) |
| Extraction automatique sans ambiguïté | 59/72 (81,9 %) | 72/72 (100 %) |
| Même relation avec et sans faits | 36/36 | 36/36 |
| Même relation à la répétition | 24/24 | 24/24 |

Chaque modèle retrouve 17 classements sur 18 dans chaque condition. La grille provisoire a été fixée avant les appels, sans annotation humaine indépendante. Les 136 accords sur 144 portent sur des lectures répétées de textes surtout numériques. Ils ne mesurent ni la qualité d’un débat complet ni un gain de justesse lié à la balise.

## Pourquoi les huit écarts viennent d’un seul texte

> La moitié des 40 personnes est inscrite. Les inscriptions concernent 20 personnes.

La grille attendait une inférence. Les deux modèles ont toujours choisi l’équivalence. Le calcul change la manière de compter les mêmes inscrits. Déterminer combien de personnes **ne sont pas inscrites** porterait sur un autre groupe. Le score conserve le classement initial pour éviter de corriger la grille après observation des réponses.

## Pourquoi conserver deux champs distincts

Sur « Un quart du stock est arrivé. Autrement dit, 25 % du stock a été livré. », les huit réponses reconnaissent une équivalence. Pour `link_status`, six indiquent `explicit` et deux `absent`. Les modèles s’accordent sur la conversion mais divergent sur la présence d’une justification explicite.

Sur les textes principaux, `link_status` change dans 4 des 72 comparaisons entre formats et dans 7 des 72 comparaisons avec et sans faits. Il change aussi lors de 3 des 48 répétitions à consigne identique. Ces écarts ne peuvent donc pas être attribués au seul format.

## Recommandation pour la v0.4.5

Proposer `relation_type` pour décrire ce que la seconde phrase apporte à la première. Conserver `link_status` pour indiquer comment le texte exprime le lien justificatif et `reasoning_status` pour évaluer la déduction explicite. Une inférence peut être invalide. Un connecteur seul ne suffit pas à établir une justification.

| Valeur proposée | Critère | Exemple |
|---|---|---|
| `reformulation` | Les mots changent, la représentation reste la même. | Un quart a été livré → La part livrée est d’un quart. |
| `equivalence` | La même quantité change de représentation. | Un quart a été livré → 25 % ont été livrés. |
| `inference` | La seconde phrase tire une conséquence nouvelle. | Sur 100 colis, 25 ont été livrés → Il en reste 75 à livrer. |
| `unassessed` | La relation reste indéterminée ou la réponse est inexploitable. | Deux lectures restent plausibles. |

**La v0.4.4 conserve ses quatre champs.** Le pilote imposait trois choix. La valeur de repli `unassessed` pour `relation_type` reste à tester. Pour valider les résultats, faire annoter indépendamment par plusieurs personnes des paires inédites avec et sans connecteur, des équivalences non numériques et des inférences invalides. Comparer ensuite les désaccords humains et ceux des modèles. Conserver le contexte factuel dans les débats.

La [v0.4.5 locale](debate.md#lire-les-cinq-champs) implémente depuis ce champ et son repli. Ses tests hors ligne restent distincts de ce pilote.

[Évaluation de la v0.4.4](evaluation-v044.md) · [Protocole de débat](debate.md) · [Feuille de route](roadmap.md)
