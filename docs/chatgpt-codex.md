# ChatGPT et Codex — qui fait quoi dans Bridge ?

**Ce qui rend Codex utile à Bridge, c’est que Python peut piloter un échange de bout en bout.** ChatGPT dialogue avec l’utilisateur et choisit les éléments à soumettre. Python décide quand transmettre chaque message. Codex peut ainsi formuler un premier avis sans avoir reçu la proposition de ChatGPT.

## Comparaison des interfaces

Le tableau décrit les fonctions intégrées à chaque interface. Les droits du compte, les outils activés et l’environnement de travail déterminent les accès réels. L’API OpenAI et les intégrations ajoutées par un développeur sont hors comparaison.

| Usage | ChatGPT Web | ChatGPT sur Mac en session locale | Codex CLI |
|---|---|---|---|
| Dialoguer, analyser et produire du code | Oui | Oui | Oui |
| Rechercher sur le Web | Selon les outils activés | Selon les outils activés | Selon la configuration |
| Lire des fichiers, exécuter des commandes et modifier un dépôt Git sur le Mac | Fichiers fournis ou services connectés, sans terminal local intégré | Possible dans un projet local autorisé | Possible dans le répertoire de travail autorisé |
| Consulter des serveurs MCP | Serveurs distants via des plugins | Serveurs locaux ou distants configurés | Serveurs locaux ou distants configurés |
| Lancer une tâche depuis Python sans interface graphique | Aucun exécutable fourni par le chat | Peut utiliser un terminal autorisé pour lancer la CLI | `codex exec` |
| Observer les événements et contrôler un tour par programme | Aucun App Server fourni par le chat | Un programme local peut utiliser Codex App Server | `codex app-server` et protocole JSON-RPC |
| Automatiser une revue de code | Analyse à la demande | Revue du projet avec les outils disponibles | `codex review` ou tâche automatisée en intégration continue |

La [documentation de l’application](https://learn.chatgpt.com/docs/app) et le [guide MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) précisent les accès locaux. ChatGPT sur Mac et Codex CLI peuvent partager la configuration du même hôte. ChatGPT Web ne lit pas le fichier de configuration du Mac.

## Le cas de Dot

Lors de l’[essai avec md Viewer](mcp.md#dot-et-md-viewer), Dot a délégué la consultation à Codex local sans passer par Bridge. Un outil disponible pour la tâche déléguée peut être absent du catalogue de l’assistant qui la demande. Il faut donc vérifier les droits du processus qui effectue réellement la lecture.

## Ce que la v0.4.7 utilise réellement

Pour une tâche ponctuelle, le [mode non interactif](https://learn.chatgpt.com/docs/non-interactive-mode) permet de suivre les événements avec `codex exec --json` et de demander une réponse conforme à un schéma avec `--output-schema`. La [CLI](https://learn.chatgpt.com/docs/codex/cli) propose aussi la revue de code. Une [intégration continue](https://learn.chatgpt.com/docs/github-action) peut déclencher ce travail automatiquement.

Pour un dialogue, Bridge utilise [Codex App Server](https://learn.chatgpt.com/docs/app-server). Dans `dialogue.py`, Python lance un processus local, ouvre un fil éphémère avec `thread/start`, soumet les messages avec `turn/start` et suit les événements jusqu’à la fin du tour. Il peut demander une interruption avec `turn/interrupt`. Cette séparation permet de contrôler quel texte parvient à Codex et à quel moment.

Dans la v0.4.7, le processus enfant reçoit une consigne de réponse textuelle. Bridge désactive les serveurs MCP déclarés dans la configuration utilisateur pour ce processus, ainsi que la recherche Web et le shell. La session ChatGPT peut consulter md Viewer séparément et transmettre une reformulation choisie. Le contrôle effectué lors du second avis n’a révélé aucun accès direct au coffre pendant ce tour.

## Prochaines évolutions recommandées

**v0.4.2 évaluée.** Les deux versions ont corrigé les 10 erreurs introduites sans rejeter aucun des 10 témoins. La [v0.4.3](debate.md) distingue désormais prémisse, raisonnement et conclusion lors du troisième tour. [Résultats et protocole proposé](evaluation-v042.md).

**v0.5 locale — [dialogue critique et reprise consentie](quality.md).** Le simulateur confronte une hypothèse à une nouvelle observation et conserve les décisions approuvées après une coupure. L’[évaluation des 20 dialogues](evaluation-v05.md) relève 20 conclusions conformes aux cibles et 19 vérifications exploitables. La capacité à reconnaître une erreur initiale reste à mesurer.

**v0.5.1 expérimentale — [pilote de revision_type](pilote-v051.md).** Les 20 classements finaux concordent avec la lecture masquée. Les quatre erreurs corrigées étaient imposées. La [comparaison non numérique](comparaison-v051.md) retrouve 9 classements attendus sur 10 cas simples. La [comparaison à deux champs](deux-axes-v051.md) distingue correction et changement dans les huit essais mixtes. La [seconde lecture et les douze cas inédits](relecture-v051.md) montrent l’intérêt de préciser le droit ou le résultat comparé avant de classer une révision. L’[essai de revision_target](revision-target.md) examine ce point sur 24 questions. Prochaine étape, préciser la portée de la cible.

**v0.6 prévue — vérifier les sources.** Relier chaque affirmation documentaire à une source locale autorisée en lecture seule. Tester le refus des écritures et des accès hors périmètre. Une piste consiste à confier à Codex une source distincte de celle de ChatGPT et à lui faire signaler les preuves manquantes.

**Piste ultérieure, sans numéro de version — automatiser la répartition des rôles.** Demander à Codex une réponse structurée qui distingue hypothèse, objection, preuve et incertitude. Python pourrait valider les champs puis proposer une vérification ou demander une précision. Tester aussi les réponses incomplètes. Un format valide ne garantit pas la justesse du contenu.

## Exemple envisagé pour la vérification documentaire

ChatGPT relève dans une note md Viewer une explication de la hausse des ventes. Avec les autorisations nécessaires, Codex pourrait examiner les archives de fornews.ai pour chercher une explication concurrente, par exemple un effet saisonnier. Si les archives ne contiennent aucune série comparable, la synthèse le signale et laisse la cause ouverte. L’utilisateur peut alors décider quelle donnée obtenir avant de conclure.

Cet exemple reste prospectif. Deux sources peuvent reprendre la même information initiale. Il faudra vérifier leur provenance avant de compter leur accord comme une confirmation indépendante.
