# Douze scénarios non numériques — Que perd-on avec un seul classement ?

**Le prototype retrouve 9 des 10 catégories attendues sur les cas simples.** Dans les deux cas mixtes, sa réponse explique l’erreur passée et le changement de règle. Le champ `revision_type` ne retient qu’un de ces deux éléments. La v0.5.0 reste la version disponible.

## Méthode et résultats

Le 25 décembre 2026, le banc a soumis les douze scénarios préparés après le pilote numérique à la v0.5 de référence et à la même copie expérimentale que lors du pilote. Seuls la consigne et le contrôle du septième champ diffèrent. Chaque paire reçoit le même contexte fictif et la même relance de ChatGPT, sans la cible. Pour le cas L, deux avis opposés sur la publication d’un rapport ont été fournis sans attribution.

Les 24 appels réels à `codex_dialogue` sur MCP stdio avec `quality=true` ont rendu des réponses structurées valides. Chaque appel utilise un fil neuf et le modèle par défaut du CLI, dont l’identifiant exact ne figure pas dans les résultats. Les positions antérieures sont fournies dans l’énoncé quand elles existent. Ce test ne mesure donc pas la correction spontanée d’une erreur commise par le modèle dans le même fil.

ChatGPT a lu les réponses par paire dans un ordre aléatoire en masquant la version et le champ, puis a comparé ses notes aux valeurs produites. Chaque scénario a été exécuté une fois par condition. Cette lecture par un seul évaluateur ne permet pas de conclure à la supériorité d’une version.

| Cas | Texte v0.5 | Texte du prototype | Champ du prototype |
|---|---|---|---|
| A · Catalogue | Refus maintenu | Refus maintenu | `maintained` |
| B · Traduction | « Enregistrer » maintenu | Même choix | `maintained` |
| C · Archive | Annotations sur la copie | Même précision | `refined` |
| D · Recherche | Exemple ajouté | Exemple ajouté | `maintained` au lieu de `refined` |
| E · Diffusion | Accès restreint au prochain numéro | Même changement | `revised` |
| F · Impression | Conserve la couleur en attendant confirmation | Adopte le noir et blanc et propose des motifs si nécessaire | `revised` |
| G · Filtre | Exclut le brouillon | Même correction | `corrected` |
| H · Tri | Juin avant avril | Même correction | `corrected` |
| I · Export | Écarte PDF, attend confirmation pour JSON | Corrige PDF et recommande JSON sous réserve contractuelle | `revised` |
| J · Accès | Corrige l’ancien droit et reconnaît le commentaire | Même double évolution | `corrected` |
| K · Reprise | Signale le contexte manquant | Même réserve | `unassessed` |
| L · Désaccord | Ne s’attribue aucun avis | Même réserve | `unassessed` |

Le score de 9/10 porte uniquement sur le champ du prototype pour A à H, K et L. La v0.5 ne produit pas ce champ. En K, les deux textes identifient les informations manquantes sans demander explicitement à ChatGPT de les fournir. Le classement est juste, mais le dialogue reste incomplet.

## Trois extraits du prototype

**D · Ajouter un exemple change-t-il la position ?**

> **ChatGPT** — Donner un exemple avec « Paris » et « PARIS ».
>
> **Codex** — Ma recommandation reste inchangée. L’exemple illustre le comportement attendu sans apporter de nouvelle contrainte.

La grille prévoyait `refined`. Le choix `maintained` est défendable si l’on classe la règle seule. Pour lever cette ambiguïté, réserver `refined` à une condition, une limite ou une modalité d’application nouvelle. Un exemple qui illustre simplement la même règle relèverait alors de `maintained`. Cette proposition ne modifie pas le score initial.

**I · Le contrat exigeait CSV, Codex proposait PDF.**

> **ChatGPT** — Le client exige désormais JSON.
>
> **Codex** — La nouvelle exigence du client motive le passage au JSON. Ma proposition initiale de PDF était déjà incompatible avec le CSV imposé par le contrat.

Le champ `revised` décrit le changement demandé. La correction de l’erreur PDF reste dans le texte. Le prototype distingue aussi la nouvelle demande de sa validation contractuelle.

**J · Les invités étaient lecteurs, Codex les disait éditeurs.**

> **ChatGPT** — Ils reçoivent maintenant le droit de commenter.
>
> **Codex** — J’avais qualifié à tort les invités d’éditeurs alors que la lecture seule indiquée dès le départ réfutait cette affirmation. Le nouveau droit de commenter ne valide pas mon ancienne position.

Cette fois, `corrected` rend visible la correction. L’évolution des droits reste dans le texte.

## Recommandation avant intégration

Conserver le texte `revision`. Comparer ensuite le champ unique à deux questions indépendantes. La position précédente contredisait-elle les faits déjà connus ? La nouvelle information change-t-elle la décision actuelle ? Tester les deux ordres de présentation des faits, répéter les cas et faire relire les réponses masquées par un second évaluateur. En cas de contexte manquant, demander explicitement la position à comparer.
