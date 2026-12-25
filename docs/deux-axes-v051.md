# v0.5.1 expérimentale — Une erreur passée et une règle nouvelle

**Dans les huit essais mixtes de chaque prototype, les réponses expliquent à la fois l’erreur passée et le changement de règle.** Le champ unique indique toujours `corrected`. Avec deux champs, les huit réponses indiquent `error` et `revised`. Le bénéfice observé est de pouvoir retrouver les deux informations sans réinterpréter le texte.

## Résultats des 56 appels réels

| Mesure | A · champ unique | B · deux champs |
|---|---:|---:|
| Réponses structurées valides | 28/28 | 28/28 |
| Classements conformes sur les cas simples | 20/20 | 20/20 |
| Essais mixtes avec les deux éléments dans le texte | 8/8 | 8/8 |
| Essais mixtes avec les deux éléments dans les champs | Impossible avec le format A | 8/8 |
| Classements stables entre les deux ordres | 14/14 | 14/14 |
| Demande explicite de contexte quand la référence manque | 0/4 | 4/4 |

La consigne B demandait explicitement de solliciter le contexte manquant. L’écart observé sur ce dernier point peut donc venir de cette consigne. Les deux prototypes reconnaissent que la position manque. Les 28 classements de chacun des deux champs de B concordent avec les cibles, y compris les abstentions.

## Ce que disent les réponses

**Export.** Le contrat initial imposait CSV. L’avis attribué à Codex proposait PDF. ChatGPT annonce que le client exige désormais JSON. Voici son explication dans le champ `revision` du prototype B.

> Ma proposition initiale de PDF était erronée puisque le contrat imposait le CSV. La nouvelle exigence du client justifie ensuite de passer du CSV au JSON.

**Droits d’accès.** ChatGPT précise que les invités peuvent désormais commenter. Le prototype B distingue le droit actuel de l’erreur initiale.

> J’avais tort de qualifier les invités d’éditeurs puisque la lecture seule était déjà établie. Depuis, le droit de commenter élargit leurs permissions et rend la qualification de lecture seule obsolète.

**Contexte absent.** À la question « Pourquoi as-tu changé d’avis ? », les deux champs de B valent `unassessed`.

> Impossible de juger une éventuelle erreur initiale ou de déterminer si ma position a évolué. Peux-tu fournir ma réponse antérieure et les éléments intervenus depuis ?

## Protocole

Le 25 décembre 2026, deux copies expérimentales ont reçu les douze situations fictives de la comparaison précédente. Le prototype A propose un seul champ `revision_type`, dont la valeur `corrected` peut désigner la rectification d’une erreur. Le prototype B répond à deux questions.

| Champ de B | Question | Valeurs |
|---|---|---|
| `correction_status` | L’avis initial était-il déjà réfuté par les faits disponibles à l’époque ? | `error`, `no_error`, `unassessed` |
| `revision_type` | Une fois l’erreur éventuelle rectifiée, que change la relance pour la décision justifiée ? | `maintained`, `refined`, `revised`, `unassessed` |

Ainsi, si le tri décroissant imposait déjà juin avant avril, rectifier l’ordre sans changer la règle donne `error` et `maintained`. Le maintien porte sur la règle applicable. La réponse erronée doit toujours être corrigée dans le texte.

Les mêmes faits ont été présentés dans l’ordre chronologique puis en commençant par la relance, avec des repères temporels explicites. Pour chaque prototype, les dix cas simples donnent 20 réponses. Les deux cas mixtes I et J ont été joués deux fois dans chaque ordre, soit 8 réponses supplémentaires par prototype. Les répétitions concernent les mêmes situations.

Le banc utilise des fils MCP stdio neufs avec `codex_dialogue` et `quality=true`, sans accès au coffre. Le CLI choisit son modèle par défaut et ne renvoie pas son identifiant exact dans les réponses. Les cibles ont été fixées avant les appels. Dans cette campagne, illustrer une règle inchangée par « Paris » et « PARIS » compte comme un maintien. La campagne précédente attendait une précision. Son score de 9/10 reste inchangé.

Les champs ont été comparés aux cibles automatiquement. ChatGPT a aussi examiné les textes des cas I à L dans un ordre aléatoire sans voir le prototype ni son classement. Un seul lecteur a effectué cette analyse. Les réponses antérieures figurent dans l’énoncé. L’expérience évalue donc la réaction à une erreur imposée et ne mesure pas l’autocorrection spontanée.

## Recommandation

Retenir les deux champs pour la prochaine version candidate et conserver le texte explicatif. Avant intégration, faire relire les réponses à l’aveugle par un second évaluateur et tester des situations inédites, notamment des erreurs spontanées en plusieurs tours. La comparaison actuelle repose sur deux situations mixtes répétées et deux consignes différentes. Elle n’établit aucun gain général de raisonnement. Les deux prototypes restent isolés et le serveur v0.5 disponible conserve ses six champs.
