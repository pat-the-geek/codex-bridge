# Codex Bridge

![ChatGPT consulte Codex via Codex Bridge v0.5.0. Trois échanges réels sur un train, une invitation et une salle, dont deux tours dans le même fil. Quatre appels réussis. La v0.5.1 reste expérimentale. Les autres MCP sont accessibles séparément.](docs/codex-bridge.svg)

**Dialogue critique MCP v0.5.0 · débat v0.4.7 · dialogue v0.2.0 · lecteur v0.1.1**

## Découvrir Codex Bridge en trois échanges réels

[Lire les questions et les réponses, puis essayer à votre tour](docs/au-quotidien.md).

| Votre question | Ce que le second avis apporte |
|---|---|
| Ai-je le temps de prendre mon train ? | Penser au billet et au trajet jusqu’au quai. |
| Mon invitation est-elle claire ? | Repérer ce qui manque à une personne qui vient pour la première fois. |
| Trois invités s’ajoutent. La salle convient-elle encore ? | Refaire le calcul sans répéter le nombre de places. |

## Comment le projet a commencé

Tout a commencé avec **Dot**. D’après le témoignage du créateur du projet, dans sa configuration initiale, Dot devait passer par Codex pour consulter md Viewer. Ce premier parcours **Dot → Codex → md Viewer** a inspiré Codex Bridge et l’idée de faire dialoguer ChatGPT et Codex sans transmettre manuellement chaque message.

[Essai réel avec Dot](docs/mcp.md#dot-et-md-viewer). L’outil md Viewer était absent du catalogue de Dot. En déléguant à Codex local, Dot a obtenu les métadonnées du coffre sans utiliser Bridge.

**Sur Mac, vous pouvez demander à ChatGPT de consulter Codex, de le questionner sur un point faible de sa réponse, puis de vous proposer une recommandation.** Vous suivez l’échange dans une seule conversation.

**Sur Mac, ChatGPT peut consulter vos sources locales et demander à Codex un second avis dans le même fil.** Quand les deux outils sont disponibles, vous choisissez ce qui passe de l’un à l’autre. Par exemple, ChatGPT peut lire une décision dans md Viewer et soumettre à Codex une question anonymisée, sans lui donner accès au coffre.

[Qui accède aux MCP locaux ?](docs/mcp.md#qui-accède-à-quoi) Le dialogue passe par Bridge. ChatGPT consulte les autres outils séparément, selon les autorisations du fil.

**Et si les deux assistants se trompaient pour la même raison ?** [Lire l’échange réel et les contrôles d’accès au coffre](docs/mcp.md#second-avis-sur-les-erreurs-corrélées). À partir d’une question anonymisée, Codex a montré comment une hypothèse commune peut fausser deux avis indépendants.

[Comparer ChatGPT Web, ChatGPT sur Mac et Codex CLI](docs/chatgpt-codex.md). Python pilote les tours de Codex et contrôle le moment où chaque avis est révélé. Au troisième tour, Codex recherche une hypothèse qui pourrait fausser les deux avis.

## Tester le dialogue critique v0.5

**Quelle observation ferait changer Codex d’avis ?** Avec `quality=true`, demandez une objection, la preuve qui manque et une vérification précise. Une nouvelle mesure peut faire évoluer la réponse. Après une coupure, reprenez dans un fil neuf à partir d’un résumé approuvé.

Lancer `.venv/bin/python examples/quality_demo.py` pour simuler quatre tours avec redémarrage du serveur, sans compte ni réseau. [Lire le protocole, les limites et la procédure de reprise](docs/quality.md).

[Évaluation réelle de la v0.5 et extraits des échanges](docs/evaluation-v05.md). Sur 20 dialogues et 60 réponses, Codex a proposé 19 vérifications exploitables au dernier tour. Aucun des sept indices faibles n’a été jugé suffisant. Le champ proposé `revision_type` distinguerait un changement motivé par des faits nouveaux de la correction d’une erreur antérieure.

[Pilote numérique](docs/pilote-v051.md) et [12 scénarios non numériques](docs/comparaison-v051.md). Le champ expérimental retrouve 9 catégories sur 10 cas simples. Deux cas mixtes montrent pourquoi conserver le texte de la révision.

[Comparaison des deux champs sur 56 réponses réelles](docs/deux-axes-v051.md). Sur deux scénarios mixtes répétés, le prototype expérimental restitue à la fois l’erreur initiale et la décision justifiée par la nouvelle règle dans les huit essais.

[Seconde lecture et douze cas inédits](docs/relecture-v051.md). Le second lecteur retrouve 51 des 56 classements d’évolution attendus. Les cinq écarts concernent le droit de commenter. Le prototype à deux champs retrouve les deux cibles sur les douze nouvelles situations.

[Essai de `revision_target`](docs/revision-target.md). Sur 20 questions explicites, les deux classements concordent avec la grille corrigée dans 19 cas avec la cible et 14 sans elle. Le champ reste expérimental.

## Tester le débat contradictoire v0.4.7

[Lire les échanges réels et les résultats des dix appels](docs/validation-v047.md). Codex a retrouvé les deux repères au second tour. Lors du débat sur la latence, il a contesté le consensus annoncé par ChatGPT tout en validant le raisonnement sur les mesures. La v0.4.7 sert de référence locale pour la comparaison avec le SDK Python officiel.

Les deux serveurs utilisent MCP 2.4.1 et leur propre Codex CLI 0.180.0. [Installer les versions épinglées et vérifier la migration](docs/migration-v047.md).

Lancer `.venv/bin/python examples/debate_demo.py --uncertain` pour observer une inférence implicite dont la conclusion reste incertaine. [Comparer trois lectures du triangle](docs/debate.md#trois-lectures-du-triangle).

Lancer `.venv/bin/python examples/debate_demo.py --relation` pour voir pourquoi « un quart » et « 25 % » donnent `relation_type = equivalence`. [Lire les cinq champs de review](docs/debate.md#lire-les-cinq-champs).

Lancer `.venv/bin/python examples/debate_demo.py --link` pour reproduire une généralisation implicite. [Lire les quatre champs](docs/debate.md#lire-les-quatre-champs) et comparer deux raisonnements explicites, l’un valide et l’autre invalide.

Lancer `.venv/bin/python examples/debate_demo.py --dimensions` pour voir comment Codex distingue une prémisse étayée, un calcul invalide et une conclusion réfutée. [Interpréter les trois champs](docs/debate.md#interpréter-les-trois-champs-de-review).

Pour reproduire une [erreur commune](docs/debate.md#détection-des-erreurs-corrélées), lancer `.venv/bin/python examples/debate_demo.py --check`. Les deux assistants simulés sous-estiment le volume de 200 photos. La relecture corrige le calcul sans quatrième appel.

[Installer le serveur de débat](docs/debate.md) puis ouvrir un nouveau fil dans ce projet. Deux avis séparés, une critique croisée et une rectification précèdent la recommandation de ChatGPT. La décision vous revient.

> Utilise codex_debat avec prepare. Nous sommes deux à maintenir une application de notes. Comment faciliter les déploiements avec un seul serveur ? Montre les objections et les désaccords restants.

Pour la démonstration hors ligne, lancer `.venv/bin/python examples/debate_demo.py`. Le [compte rendu du test connecté](docs/debate.md#essai-connecté-du-22-décembre-2026) montre comment Codex a corrigé une affirmation trop catégorique.

### Peut-on reconnaître une inférence sans accepter sa conclusion ?

Lors de [360 relectures sur 60 scénarios](docs/evaluation-v045.md), les modèles ont identifié une inférence dans 77 lectures ambiguës où la grille attendait `unassessed`. Dans les 77 cas, ils ont aussi qualifié la conclusion d’incertaine. La v0.4.6 conserve les cinq champs et demande de préciser quelle preuve permettrait de trancher.

### Le contexte change-t-il la lecture du lien ?

Sur 30 textes relus par deux modèles avec et sans faits, `link_status` concorde avec la grille dans 117 relectures sur 120. Les trois écarts concernent la conversion d’un quart en 25 %. [Lire les résultats, les 24 répétitions et la proposition pour la v0.4.5](docs/evaluation-v044.md).

Le [pilote sur la nature du lien](docs/experimentation-relations.md) a motivé l’ajout de `relation_type` pour la v0.4.5. Sur 200 réponses, les 144 lectures principales donnent le même accord avec la grille dans les deux formats (94,4 %). La balise facilite l’extraction automatique (72/72 contre 59/72 en prose). La v0.4.4 conserve ses quatre champs.

### Résultats des 60 débats en v0.4.3

Codex a proposé les 60 amorces via `codex_dialogue`. Les classements correspondent au corrigé pour 60 conclusions et 56 raisonnements. Les quatre écarts concernent un lien laissé implicite entre deux phrases. [Lire les résultats des 60 scénarios](docs/evaluation-v043.md).

Sur les [12 variantes testées](docs/experimentation-implicite.md), la consigne expérimentale a produit un classement du raisonnement stable pour 12 textes sur 12, contre 9 sur 12 en v0.4.3. La v0.4.4 distingue la forme du lien (`link_status`) de la validité du raisonnement.

### Une prémisse vraie peut mener à une conclusion fausse

Les deux versions ont corrigé les 10 erreurs introduites sans fausse alerte sur les 10 témoins. La v0.4.2 a aussi montré pourquoi une prémisse étayée ne suffit pas à valider un calcul. [Lire la comparaison et la recommandation pour la v0.4.3](docs/evaluation-v042.md).

### Évaluation initiale de la v0.4.0 sur 20 scénarios

« Comment charger une galerie ? » a fait penser Codex à une galerie de toit. La proposition « Tout précharger » lui a permis de comprendre qu’il s’agissait de photos. En v0.4.1, [prepare](docs/debate.md#contexte-commun-et-avis-indépendants) partage la question, le domaine, l’objectif et les contraintes. Codex découvre la proposition de ChatGPT au deuxième tour. Le premier essai connecté a bien porté sur les photos. [Lire les résultats des 40 débats et leurs limites](docs/evaluation-v04.md).

## Faire dialoguer ChatGPT et Codex

Après la [configuration du serveur](docs/mcp.md#configuration-globale-du-mac), ouvrez **un nouveau fil dans ChatGPT pour Mac**. Essayez cette consigne.

> Via Codex Bridge, demande à Codex de proposer deux façons de retrouver une note quand on a oublié son titre. Lis sa réponse, choisis la solution qui te paraît la plus simple et demande à Codex, dans le même échange, dans quel cas elle échouerait. Donne-moi ensuite ton avis en distinguant la proposition de Codex, son objection et ta recommandation. Utilise uniquement l’outil natif codex_dialogue et ne transmets aucune note personnelle.

**[Lire l’échange réel en deux tours](docs/mcp.md#dialogue-réel-en-deux-tours)**

Codex a proposé « Le fil rouge » et « La constellation ». ChatGPT lui a ensuite demandé de rappeler « la première méthode » et d’en expliquer les limites. Sans que ChatGPT répète le nom ni l’exemple, Codex les a restitués mot pour mot. Les deux appels natifs ont abouti dans la même conversation temporaire, sans relais Python.

## Quand ChatGPT et Codex discutent de leur propre évolution

ChatGPT proposait de soumettre sa solution à la critique de Codex. Codex a relevé un risque. Si la première proposition porte sur des microservices, les deux assistants pourraient débattre de leur complexité sans jamais envisager une architecture plus simple. Pour la **v0.4**, ils ont donc retenu deux avis initiaux séparés, une critique croisée et un droit de rectification avant la synthèse finale.

[Lire les trois échanges et la feuille de route validée](docs/roadmap.md). Le dialogue libre conserve les paramètres de la v0.3.0.

## Autres usages

| Votre besoin | Ce que permet la passerelle |
|---|---|
| Interroger Codex depuis une application | Appeler l’outil MCP `codex_dialogue` et afficher la réponse dans l’interface déjà utilisée. |
| Automatiser une suite de questions | Envoyer des messages JSON depuis un programme et associer chaque réponse à sa demande. |
| Retrouver le résultat d’un travail passé | Relire la réponse finale du dernier tour d’un fil enregistré, avec son état et sa durée, sans relancer la tâche. |
| Développer et tester hors ligne | Simuler les échanges et les interruptions sans utiliser de compte Codex ni transmettre de données réelles. |

**Vous choisissez le contenu envoyé.** La passerelle communique par les flux locaux des processus, sans ouvrir de port réseau. En mode connecté, le CLI transmet les demandes au service Codex. Le dialogue utilise un fil temporaire distinct des conversations enregistrées que consulte le lecteur.

## Vérifier la liaison native

Pour vérifier la liaison après installation, utilisez cette demande courte dans le nouveau fil.

> Utilise directement l’outil MCP codex_dialogue pour demander à Codex de répondre uniquement BRIDGE_OK. N’utilise ni relais Python ni terminal.

Le 22 décembre 2026, un seul appel natif à `mcp__codex_bridge__codex_dialogue` a renvoyé `BRIDGE_OK` avec le statut `completed`. Voir la [procédure de vérification](docs/mcp.md#vérification-native-dans-chatgpt-pour-mac). Cette validation concerne l’application locale. La connexion à ChatGPT Web reste hors périmètre.

### Tests hors ligne et démonstration du relais

```sh
.venv/bin/python -m unittest discover -s tests -v
printf '%s\n' 'Bonjour' | .venv/bin/python relay.py --demo
```

## Dialogue bidirectionnel

Exécuter `python3 examples/client.py` pour deux échanges simulés. Ajouter `--live` pour envoyer les deux consignes à Codex sur un fil éphémère. Pour brancher son propre client, lancer `python3 dialogue.py --demo` ou `python3 dialogue.py --live`. Consulter le [protocole et ses limites](docs/dialogue.md).

## Lecteur historique v0.1.1

Retrouver la réponse finale du dernier tour d’un fil Codex depuis un terminal. Le lecteur lance son propre processus Codex sur entrée et sortie standard. Il ne démarre aucun tour, n’expose aucun port et ne pilote ni ChatGPT ni les outils MCP.

## Démarrage du lecteur sur macOS

Utiliser Python 3.11 ou supérieur et un CLI Codex connecté disponible dans le PATH. La bibliothèque standard suffit. Voir le [guide d’installation](docs/installation.md) pour un nouveau poste.

```sh
python3 codex_bridge.py --version
python3 codex_bridge.py --list
printf 'ID du fil > '
read -r FIL
python3 codex_bridge.py "$FIL"
unset FIL
```

La liste affiche au plus dix identifiants et leurs dates de modification au format du serveur. Garder ces données privées. Pour définir un fil par défaut, copier `config.example.toml` vers `config.local.toml` sans écraser un fichier existant, puis renseigner `thread_id` localement. Priorité décroissante — argument, variable `CODEX_BRIDGE_THREAD_ID`, fichier local. Avec un fil par défaut, lancer simplement `python3 codex_bridge.py`.

## Exemple hors ligne

Depuis la racine, utiliser le [simulateur](examples/demo.py) sans compte, connexion réseau ou CLI Codex.

```sh
python3 - <<'PY'
import asyncio, sys
from codex_bridge import main
asyncio.run(main("demo", (sys.executable, "examples/demo.py")))
PY
```

```text
État : completed
Durée : 1.250 s
BRIDGE_OK
```

Remplacer `demo` par `interrupted` pour simuler une durée indéterminée. Un dernier tour sans réponse finale ne provoque aucune recherche dans les tours précédents.

## Vérifications

```sh
python3 -m unittest discover -s tests -v
```

Le simulateur envoie notamment une ligne JSON de plus de 128 Kio. Le test vérifie aussi que Python reçoit une limite de **32 Mio par ligne**. Pour un tour interrompu, une durée absente ou `null` donne `indéterminée`, tandis que zéro donne `0.000 s`.


Les tests utilisent uniquement des fils fictifs. Ne jamais joindre de réponse réelle, d’identifiant ou de configuration Codex à un rapport de bug.

[Protocole et sécurité](docs/architecture.md) · [Historique](CHANGELOG.md) · [Feuille de route](docs/roadmap.md) · [Licence MIT](LICENSE)
