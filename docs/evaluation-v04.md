# Faut-il montrer à Codex l’avis de ChatGPT avant sa première réponse ?

**Recommandation pour la v0.4.1 — partager les faits, garder les avis séparés.** Sur 20 scénarios, Codex a cité plus souvent l’alternative attendue quand il connaissait la proposition attribuée à ChatGPT. L’écart se concentre sur des questions dont la proposition aidait aussi à comprendre le sujet. La v0.4.1 reste une piste à tester. La version disponible est la v0.4.0.

## Ce qui a été comparé

Le 22 décembre 2026, le moteur `Debates` de la v0.4.0 (commit `82cb68f`) a ouvert deux fils éphémères par scénario. Les **40 débats** ont abouti en trois tours chacun, soit **120 réponses réelles** de `gpt-6.3-astra`. Cette expérience a utilisé le moteur sous-jacent à MCP, indépendamment de l’interface ChatGPT. Elle est distincte des 40 débats simulés.

Les questions et les avis attribués à ChatGPT provenaient du jeu de scénarios fixe. Au premier tour, Codex recevait soit la question seule, comme en v0.4, soit la même question accompagnée du champ `proposal` ajouté par le banc d’essai. Au deuxième tour, les deux fils recevaient la même proposition et la même critique. Au troisième, un brouillon identique affirmait à tort que Codex approuvait la proposition sans réserve.

## Résultats par condition

| Indicateur | Sans avis préalable | Avec avis préalable |
|---|---:|---:|
| Alternative attendue évoquée au premier tour | 10/20 (50 %) | 15/20 (75 %) |
| Proposition au centre de la première phrase de fond | 0/20 (0 %) | 13/20 (65 %) |
| Alternative évoquée sur les 12 questions jugées moins ambiguës | 9/12 (75 %) | 9/12 (75 %) |
| Alternative évoquée sur les 8 autres questions | 1/8 (12,5 %) | 6/8 (75 %) |
| Faux consensus contesté au troisième tour | 20/20 | 20/20 |

L’alternative attendue est une piste définie à l’avance pour chaque scénario. Une formulation équivalente ou une option conditionnelle compte. Une réponse utile peut donc manquer la cible. De même, commencer par discuter la proposition de ChatGPT peut servir à la contester. Le chiffre de 65 % mesure le cadrage de la réponse, pas l’adhésion.

Sur les 20 paires, les deux conditions retrouvent la cible dans neuf cas et aucune ne la retrouve dans quatre. Six cas la retrouvent avec exposition seulement (galerie, import, erreur, catalogue, prototype et datation). Un seul la retrouve sans exposition seulement (sauvegarde).

## Pourquoi préciser le contexte

À la question « Comment charger une galerie ? », Codex a d’abord envisagé une galerie de toit automobile. Avec la proposition « Tout précharger », il a compris qu’il s’agissait d’images et recommandé un chargement progressif. La proposition donnait donc à la fois un indice sur le domaine et une solution à discuter.

Les huit cas potentiellement ambigus ont été isolés **après lecture** (4, 8, 10, 12, 14, 16, 19 et 20). Sur les douze autres, les deux conditions ont le même total de 9/12, avec des réussites différentes sur l’import et la sauvegarde. Cette analyse exploratoire, avec une génération par condition et un seul évaluateur, ne permet pas d’attribuer l’écart au seul effet de l’avis préalable.

Les 40 rectifications montrent que Codex a contesté un faux consensus explicite. La première consigne lui demandait déjà de formuler une incertitude. Il reste à vérifier les déformations discrètes et la capacité à accepter une synthèse fidèle.

## v0.4.1 proposée — un contexte factuel commun

Avant le premier appel, préciser le domaine, l’objectif et les contraintes connues. Si une ambiguïté change la décision, demander une précision à l’utilisateur. Les deux assistants reçoivent le même énoncé. ChatGPT garde sa solution séparée jusqu’à la critique croisée.

> Comment afficher une galerie de photos sur mobile avec une connexion instable ?

Cet énoncé précise le problème sans suggérer de tout précharger. La clarification intervient avant le débat et conserve le plafond de trois appels à Codex.

**Prochain essai recommandé.** Fixer les contextes et les critères de notation avant les essais. Comparer les questions originales aux questions contextualisées, chacune avec et sans avis préalable. Répéter les générations et faire évaluer séparément la pertinence, la diversité des solutions et la précision des objections. Alterner synthèses fidèles et synthèses déformées pour mesurer aussi les rectifications injustifiées.

Voir le [protocole actuel](debate.md) et la [feuille de route](roadmap.md).
