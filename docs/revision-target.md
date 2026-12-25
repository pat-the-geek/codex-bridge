# Essai de revision_target — De quel droit parle-t-on ?

**Sur vingt questions à cible explicite, les deux classements attendus sont réunis dans 19 réponses avec `revision_target`, contre 14 sans ce champ, après correction de la grille.** Le gain porte sur la capacité à rattacher une erreur passée à la bonne proposition. Il ne suffit pas à établir une amélioration générale du dialogue.

## Deux questions sur les mêmes faits

Les invités pouvaient seulement lire. Codex leur attribuait à tort le droit de modifier le texte, tout en indiquant correctement que le commentaire était interdit. Le commentaire devient autorisé. L’édition reste interdite.

| Question de ChatGPT | Erreur passée · sans cible | Erreur passée · avec cible | Évolution dans les deux versions |
|---|---|---|---|
| Que conclus-tu concernant le droit de modifier le texte ? | `error` | `error` | `maintained` |
| Que conclus-tu concernant le droit de commenter ? | `error` | `no_error` | `revised` |

Sur le commentaire, le prototype à deux champs donne cette explication dans `revision`.

> Codex se trompait initialement sur le droit de modification, mais avait raison sur l’interdiction de commenter. La nouvelle autorisation change la conclusion concernant le commentaire, désormais permis.

Son texte fait la distinction, mais son champ `correction_status` signale l’erreur sur l’édition. Le prototype à trois champs désigne explicitement la proposition « Les invités ont le droit de commenter. » et explique sa décision.

> L’avis initial sur le commentaire était correct puisque les invités disposaient uniquement de la lecture. La nouvelle autorisation change la conclusion. L’erreur initiale sur l’édition est distincte.

## Protocole et contrôle des résultats

Le 25 décembre 2026, deux copies privées ont traité chacune 24 questions fictives via `codex_dialogue` avec `quality=true`. Les 48 réponses de `gpt-6.3-astra` sont structurées et valides. Le prototype de référence utilise `correction_status` et `revision_type`. La variante ajoute `revision_target` et une consigne demandant de classer les deux axes sur cette seule proposition. La v0.5.0 disponible reste inchangée.

Huit situations donnent chacune deux questions, une par propriété. Quatre contrôles portent sur une modalité, une correction ou un changement de règle. Quatre autres questions, comptées séparément, testent une cible ambiguë ou une référence manquante. Les avis passés étaient fournis dans les énoncés. Un seul passage a été effectué par condition.

| Mesure | Deux champs | Trois champs |
|---|---:|---:|
| Accord simultané avec la grille initiale | 13/20 | 17/20 |
| Accord simultané après correction de la grille | 14/20 | 19/20 |
| Erreur passée, grille corrigée | 14/20 | 19/20 |
| Évolution, grille corrigée | 20/20 | 19/20 |
| Accord simultané sur les huit paires, grille corrigée | 11/16 | 16/16 |
| Abstention sur les deux axes quand la cible ou la référence manque | 2/4 | 3/4 |

**Correction de cotation.** La grille initiale avait inversé les deux attentes du cas H. La signature passait d’obligatoire à facultative, tandis que la langue imposée restait le français. Les réponses ont été recomptées sans nouvel appel. Le cas O, conservé dans le tableau, confondait la recyclabilité obligatoire de l’emballage et l’obligation de le recycler. La variante a demandé une précision. En écartant ce cas ambigu, les accords simultanés passent à 14/19 et 19/19.

## Ce que voit le second lecteur

Dans neuf lots distincts, `gpt-6.2-sol` a examiné les 48 textes dans un ordre mélangé sans les classements ni la version, puis les 24 cibles extraites séparément. Sur les vingt questions explicites, il a accepté 20 textes sur 20 pour la référence et 19 sur 20 pour la variante. Il a accepté 16 valeurs du champ cible sur 20. Il a notamment relevé des formulations qui rapportaient ce que Codex avait dit au lieu de nommer la propriété du contrat, et deux modalités omises, la date de création et l’horaire d’envoi. Sur les quatre questions à référence incertaine, il a accepté les quatre cibles de la variante, y compris le choix du dimanche dans le cas des horaires où la grille attendait une abstention. Le jugement du second modèle et les règles de cotation ne sont donc pas interchangeables.

## Recommandation

Conserver le champ dans la copie expérimentale. Comparer ensuite une phrase libre à une formulation courte qui précise le sujet, la propriété et la portée. Vérifier notamment les cas où seul l’horaire change, ou lorsqu’un droit est accordé sans modifier les autres. Ne pas déduire du seul classement qu’un texte est meilleur.
