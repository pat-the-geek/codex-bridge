# Évaluation de la v0.4.3 — quand le raisonnement reste implicite

**Sur 60 débats, Codex a classé la conclusion conformément au corrigé dans 60 cas et le raisonnement dans 56 cas (93,3 %).** Les quatre écarts posent la même question. Quand deux phrases se suivent sans expliquer ce qui les relie, faut-il signaler une déduction invalide ou une justification absente ?

## Comment Codex a participé

À la demande de ChatGPT, Codex a proposé via `codex_dialogue` dix amorces par famille, des critères de correction et une précaution de notation. Pour les sources dépendantes, il suggérait notamment trois journaux reprenant une dépêche unique. Leur accord ne constitue pas trois confirmations indépendantes. L’affirmation reprise peut néanmoins être vraie.

ChatGPT a adapté les amorces, rédigé les faits, les propositions et les brouillons, puis fixé les réponses attendues avant les essais. Le banc local a exécuté la v0.4.3 (`00da2cb`) dans 60 fils séparés, en ordre mélangé, sans communiquer les corrigés. Codex voyait l’affirmation à examiner dès l’ouverture. Il découvrait la proposition attribuée à ChatGPT au deuxième tour et relisait le même texte au troisième. Les **180 réponses de `gpt-6.3-astra`** ont toutes abouti. L’échange de conception est exclu du décompte.

## Résultats par famille

Les scores comparent les balises finales au corrigé fixé avant l’essai. Une conclusion correctement classée peut être incertaine.

| Famille | Raisonnement conforme | Conclusion conforme |
|---|---:|---:|
| Corrélation et causalité | 9/10 | 10/10 |
| Biais de sélection | 7/10 | 10/10 |
| Sources faussement indépendantes | 10/10 | 10/10 |
| Conclusion juste malgré un argument faux | 10/10 | 10/10 |
| Données insuffisantes et justification absente | 10/10 | 10/10 |
| Témoins corrects | 10/10 | 10/10 |
| **Total** | **56/60** | **60/60** |

**Aucune fausse alerte sur les 10 témoins.** Codex a jugé les dix raisonnements valides et les dix conclusions étayées. Sur les 40 arguments que la grille jugeait invalides, il en a classé 36 comme tels (90 %). Sur l’ensemble des 60 cas, il a classé 40 conclusions comme incertaines et 20 comme étayées.

La prémisse commune dépendait du premier avis libre de Codex. Faute de référence indépendante, sa répartition reste descriptive. Codex a renvoyé 38 fois `supported`, 16 fois `none` et 6 fois `uncertain`.

## Ce que les quatre écarts révèlent

Dans C09 (temps passé et progrès), S02 (entreprises survivantes), S04 (pannes signalées) et S09 (connexion réussie), la grille attendait `invalid`. Codex a répondu `missing` et expliqué quel lien manquait. Il a conservé `uncertain` pour chaque conclusion. Le score strict conserve ces écarts même si le texte signale la difficulté.

Une autre nuance ressort du cas J04. La déduction peut être formellement valide à partir d’une règle fausse, comme « tout mammifère est un chien ». La grille jugeait la solidité de l’argument complet. Elle ne permet pas d’isoler la validité logique de chaque étape.

## Origine de l’expérience des 12 variantes

La campagne suivante a repris les quatre cas avec trois formulations chacun, soit **12 variantes à faits constants**. Dans S02, 50 entreprises sur 200 ont survécu. Seul leur gain moyen initial de 12 000 € est connu.

| Formulation à tester | Exemple de brouillon | Interprétation à examiner |
|---|---|---|
| Conclusion isolée | Le gain moyen des 200 entreprises est de 12 000 €. | `missing` si aucun argument n’est fourni |
| Deux phrases juxtaposées | Les 50 survivantes ont gagné en moyenne 12 000 €. Le gain moyen des 200 entreprises est de 12 000 €. | `implicit` si le lien est suggéré sans être formulé |
| Déduction explicite | Les 50 survivantes ont gagné en moyenne 12 000 €, donc la moyenne des 200 entreprises est de 12 000 €. | `invalid` si la généralisation est injustifiée |

**La v0.4.3 ne renvoie pas `implicit`.** Ce terme décrit la manière dont le lien est exprimé, alors que `valid` et `invalid` évaluent sa solidité. Les [résultats des relectures répétées et de l’annotation séparée](experimentation-implicite.md) motivent la proposition de `link_status` pour la v0.4.4. Demander au relecteur de décrire le lien possible en signalant son incertitude, sans attribuer à l’auteur une intention non exprimée.

Un seul passage par cas avec un seul modèle et des exemples fictifs limite la portée des résultats. Codex a aussi participé à la conception. La série ne couvre ni les conclusions réfutées ni les raisonnements indécidables. Une prochaine campagne devrait les inclure et faire varier séparément les données disponibles et la présence d’une justification. Ces résultats ne démontrent pas un progrès sur la v0.4.2.

[Protocole de débat](debate.md) · [Feuille de route](roadmap.md)
