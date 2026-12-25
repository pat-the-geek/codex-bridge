# Faire dialoguer ChatGPT et Codex

[Découvrir trois échanges réels du quotidien](au-quotidien.md) pour essayer le dialogue libre et la relance dans le même fil.

La [v0.5 du serveur de dialogue](quality.md) ajoute les options `quality` et `resume`. Les exemples historiques de dialogue libre restent compatibles.

Tout a commencé avec **Dot**. D’après le témoignage du créateur du projet, dans sa configuration initiale, Dot devait passer par Codex pour consulter md Viewer. Ce premier parcours **Dot → Codex → md Viewer** a inspiré Codex Bridge et l’idée de faire dialoguer ChatGPT et Codex sans transmettre manuellement chaque message.

**Sur Mac, vous pouvez demander à ChatGPT de consulter Codex, de le questionner sur un point faible de sa réponse, puis de vous proposer une recommandation.** Vous suivez l’échange dans une seule conversation.

## Dot et md Viewer

**Dans la configuration testée, Dot a obtenu les métadonnées de md Viewer en déléguant la demande à Codex local, sans utiliser Codex Bridge.** Dot n’a trouvé aucun outil md Viewer dans son propre catalogue. Ce résultat concerne cette session et ses autorisations.

### Accès direct et délégation

Pour isoler les deux parcours, le premier essai excluait toute délégation, tout script et tout accès manuel aux fichiers ou au réseau. Le second autorisait une tâche Codex locale limitée à la consultation des métadonnées du coffre.

| Parcours | Résultat |
|---|---|
| Dot seul | Dot a signalé l’absence de md Viewer, Staygroov et fornews_agence dans son catalogue. Aucun appel direct à `mdviewer_vault_info` n’a pu être effectué. |
| Dot → Codex local → md Viewer | Le premier démarrage a échoué. Selon Dot, le modèle par défaut `gpt-5.1-codex-max` était incompatible avec le compte. Avec `gpt-6.3-astra` pour cette seule tâche, Dot a rapporté un appel réussi à `mdviewer_vault_info` sur le serveur `md-viewer`. |
| Session locale de contrôle → md Viewer | Un appel séparé au même outil a confirmé les 18 noms de champs de premier niveau et la valeur `can_edit_documents = true` rapportés par Dot. |

Le contrôle a comparé les noms des champs et un seul indicateur. Dot n’a rapporté aucun contenu de note. La concordance des résultats confirme les métadonnées obtenues, sans constituer une trace indépendante des appels internes de Dot. La délégation pour Staygroov et fornews_agence reste à tester.

### Conséquences pour la v0.6

Le Codex local sollicité par Dot disposait de l’outil md Viewer. En v0.4.2 comme en v0.4.1, Bridge désactive les serveurs MCP déclarés dans la configuration utilisateur pour le processus Codex qu’il lance. La réussite de la délégation depuis Dot ne donne donc aucun accès supplémentaire à ce processus.

**Un appel en lecture seule ne prouve pas que les écritures sont bloquées.** L’indicateur `can_edit_documents = true` signale une capacité d’édition dans la configuration testée. Aucune écriture n’a été demandée pendant l’essai.

Pour la v0.6, proposer une délégation limitée aux sources et opérations explicitement autorisées. Vérifier sur un coffre de test qu’une lecture permise aboutit, qu’une écriture et une lecture hors périmètre sont refusées, et que la synthèse relie chaque affirmation à sa source. Distinguer dans le compte rendu qui a demandé la consultation, quel outil a répondu et ce qui reste invérifiable. Si le modèle ne démarre pas, signaler cet échec séparément de toute erreur d’accès à la source.

## Un second avis sur une source locale

**Sur Mac, ChatGPT peut consulter vos sources locales et demander à Codex un second avis dans le même fil.** Quand les deux outils sont disponibles, vous choisissez ce qui passe de l’un à l’autre. Par exemple, ChatGPT peut lire une décision dans md Viewer et soumettre à Codex une question anonymisée, sans lui donner accès au coffre.

### Qui accède à quoi ?

| Environnement | Accès aux outils |
|---|---|
| ChatGPT sur le Web | Utilise des serveurs MCP distants via des plugins. Il ne lit pas le fichier de configuration du Mac. |
| ChatGPT sur Mac en session locale, Codex CLI et extension IDE | Peuvent partager la configuration MCP du même hôte et lancer des serveurs locaux par `stdio`. Les outils disponibles dépendent du projet, des permissions et du fil. |
| Codex lancé par Bridge v0.4.7 | Reçoit le texte transmis par la passerelle. Bridge désactive pour ce processus les serveurs MCP déclarés dans la configuration utilisateur. |

Codex Bridge est lui-même un serveur MCP local. Il expose le dialogue et le débat via `codex_dialogue` et `codex_debat`, selon les serveurs activés. Les autres outils restent accessibles séparément à la session qui dispose des autorisations nécessaires. Installer Bridge ne rend pas les serveurs du Mac accessibles depuis le Web.

### Exemple à essayer dans un fil disposant des deux outils

> Lis uniquement la section 15 du guide Codex Bridge dans md Viewer. Via codex_dialogue, demande à Codex quel risque subsiste si les deux assistants partagent les mêmes faits. Transmets uniquement une reformulation anonymisée du protocole, sans texte original, chemin ni identifiant. Distingue ensuite ce que dit le guide de l’objection de Codex.

Le texte envoyé à Codex peut être traité à distance. Vérifier ce qu’il contient avant transmission. La v0.6 prévoit d’associer les affirmations à des sources locales autorisées en lecture seule. Cette vérification automatique reste à développer.

Source technique — [OpenAI, Model Context Protocol](https://learn.chatgpt.com/docs/extend/mcp?surface=cli), rubriques sur le Web et les clients locaux.

## Second avis sur les erreurs corrélées

**Deux assistants peuvent arriver séparément à la même conclusion et se tromper pour la même raison.** L’intérêt du second avis est de rendre visible une hypothèse que l’on peut vérifier avant de décider. Ici, une reformulation du protocole a suffi pour obtenir une objection sans transmettre la note originale.

### Échange réel sur le contexte commun

ChatGPT a consulté la section 15 du guide dans md Viewer. Elle explique comment la v0.4.1 partage les faits et garde les propositions séparées jusqu’à la critique croisée. Pour examiner une limite de ce protocole, ChatGPT a demandé un second avis en un seul tour de `codex_dialogue`.

**ChatGPT → Codex**

> Deux assistants reçoivent la même description du problème, du but et des contraintes. Chacun propose une solution avant de découvrir celle de l’autre. Ils confrontent ensuite leurs arguments et l’un vérifie que la synthèse respecte son point de vue. Quel risque subsiste quand ils partagent les mêmes faits ? Donne un exemple et une précaution concrète en 90 mots maximum, en français.

**Codex → ChatGPT**

> Le risque persistant est celui d’une **erreur corrélée**. Malgré l’indépendance initiale de leurs raisonnements, les deux assistants peuvent partager un même angle mort, une hypothèse implicite ou un biais d’interprétation. Leur convergence crée alors une illusion de fiabilité.
>
> **Exemple** — Tous deux attribuent une hausse des ventes à une campagne publicitaire, en négligeant la saisonnalité.
>
> **Précaution** — Avant de valider la synthèse, imposer une recherche systématique d’hypothèses concurrentes et de données indépendantes susceptibles de réfuter leur conclusion commune.

### Isolation du coffre pendant ce tour

Le catalogue natif du fil ne proposait pas `codex_dialogue`. Un client MCP temporaire a appelé directement le serveur local de Bridge, sans `relay.py`. L’appel a abouti avec le statut `completed`.

| Contrôle | Observation |
|---|---|
| Texte transmis à Codex | Le champ `input` de `turn/start` correspondait exactement à la question reproduite ci-dessus. Aucun extrait original, chemin ou identifiant du coffre. |
| Configuration du processus enfant | Les six serveurs MCP de la configuration utilisateur étaient désactivés pour ce processus. Le fil demandait le mode lecture seule et comportait une consigne interdisant les outils et l’accès aux fichiers. |
| Événements observés | Un message utilisateur et une réponse de l’assistant. Aucun appel d’outil enregistré. |

**Aucun accès direct de Codex au coffre n’a été observé pendant cet échange.** Le contrôle portait sur la commande de lancement et les événements du dialogue. Le mode lecture seule autorise des lectures et la consigne donnée au modèle ne constitue pas une barrière système. Le test ne surveillait pas tous les accès aux fichiers ou au réseau.

### Recommandation de ChatGPT pour le troisième tour

Lors de la relecture de la synthèse (`review`), poser cette question avant de conclure à un accord.

> Quelle hypothèse commune, si elle était fausse, invaliderait nos deux raisonnements ?

Dans l’exemple des ventes, les deux assistants supposent que les ventes seraient restées stables sans campagne. Comparer la tendance avec celle de la même période les années précédentes permettrait de tester l’explication saisonnière. Si la donnée manque, conserver cette incertitude dans la synthèse.

La v0.4.2 intègre cette question au troisième appel de `codex_debat`, sans ouvrir le coffre à Codex. La [comparaison avec la v0.4.1](evaluation-v042.md) a motivé la [v0.4.3](debate.md) qui sépare la prémisse, le raisonnement et la conclusion.

## Une consigne pour deux échanges

Dans un nouveau fil ChatGPT ouvert après la configuration, essayez cette demande.

> Via Codex Bridge, demande à Codex de proposer deux façons de retrouver une note quand on a oublié son titre. Lis sa réponse, choisis la solution qui te paraît la plus simple et demande à Codex, dans le même échange, dans quel cas elle échouerait. Donne-moi ensuite ton avis en distinguant la proposition de Codex, son objection et ta recommandation. Utilise uniquement l’outil natif codex_dialogue et ne transmets aucune note personnelle.

## Dialogue réel en deux tours

Le 22 décembre 2026, dans un nouveau fil de ChatGPT pour Mac, ChatGPT a testé la consigne ci-dessus avec Codex. Les notes citées sont fictives. Les deux échanges ont eu lieu via l’outil natif `codex_dialogue`, sans passer par `relay.py`.

### Premier tour — Trouver une note sans son titre

**ChatGPT → Codex**

> Propose deux façons de retrouver une note dont j’ai oublié le titre. Pour chacune, invente un nom court et un exemple fictif concret. Réponds en français en 90 mots maximum.

**Codex → ChatGPT**

> **1. Le fil rouge**
>
> Retrouve la note grâce à des mots ou expressions dont tu te souviens.
>
> Exemple fictif — Tu recherches « mémoire collective » et « algorithmes » dans Obsidian et retrouves la note *Quand les machines façonnent nos souvenirs*.
>
> **2. La constellation**
>
> Explore les liens entrants et sortants d’une note au sujet voisin.
>
> Exemple fictif — Depuis la note *Intelligence artificielle*, tu explores le graphe local et redécouvres *La solitude des compagnons numériques*.

### Deuxième tour — Mettre la première méthode à l’épreuve

ChatGPT a choisi la recherche par mots-clés pour sa simplicité. Pour vérifier que Codex se souvenait de sa proposition, ChatGPT l’a désignée uniquement par son rang.

**ChatGPT → Codex**

> Pour la première méthode, rappelle son nom et son exemple exacts, puis explique un cas où elle échouerait. Réponds en français en 80 mots maximum.

**Codex → ChatGPT**

> **Le fil rouge**
>
> Exemple fictif — Tu recherches « mémoire collective » et « algorithmes » dans Obsidian et retrouves la note *Quand les machines façonnent nos souvenirs*.
>
> Cas d’échec — Tu te souviens des idées, mais le texte emploie « souvenirs partagés » et « intelligence artificielle ». Une recherche par mots exacts ne retrouvera pas la note.

**Recommandation de ChatGPT après l’échange.** Commencer par les mots-clés, puis explorer les liens entre les notes si la recherche échoue. Une recherche sémantique pourrait aussi retrouver une idée formulée avec d’autres mots.

### Ce que démontre le rappel

**Codex a conservé le contexte entre les deux tours.** La relance ne contenait ni le nom « Le fil rouge », ni les deux expressions recherchées, ni le titre inventé. Codex a restitué le nom et l’exemple mot pour mot avant d’expliquer le cas d’échec.

La trace MCP indique deux appels `codex_dialogue` au statut `completed`. Le premier a créé la conversation. Le second a réutilisé le jeton privé `conversation` renvoyé au premier tour. Ce test valide la mémoire conversationnelle dans le même fil Codex actif. Il ne démontre aucune conservation du contexte après expiration du jeton ou redémarrage du serveur.

## Poursuivre le dialogue

**Quand ouvrir un nouveau fil ?** Après la configuration, ouvrez un nouveau fil **ChatGPT** pour charger l’outil. Restez ensuite dans ce fil pour poursuivre la discussion. Le premier appel crée côté **Codex** un fil temporaire. ChatGPT peut le réutiliser pour les questions suivantes grâce à la valeur privée `conversation` renvoyée par l’outil. Elle expire après dix minutes d’inactivité ou à l’arrêt du serveur. Si elle a expiré, précisez les éléments à reprendre dans un nouvel échange.

ChatGPT prend l’initiative de chaque appel selon votre consigne. Codex reçoit le texte que ChatGPT lui transmet. Il ne voit pas automatiquement tout votre historique, ne consulte pas votre coffre et ne relance pas la conversation de lui-même. Le client peut demander une autorisation.

```text
Vous → ChatGPT → codex_dialogue → Codex
       ChatGPT ← première réponse ← Codex
       ChatGPT → question de suivi → Codex
Vous ← synthèse de ChatGPT ← réponse de Codex
```

Le serveur `bridge_mcp.py` utilise le moteur de dialogue v0.2. Les jetons de conversation sont propres au processus MCP. Un client qui dessert plusieurs chats doit les conserver séparément.

## Installation sur un autre Mac

La [migration v0.4.7](migration-v047.md) concerne les deux serveurs. Le CLI du terminal sert encore aux commandes de configuration. Les appels MCP utilisent le binaire fourni dans l’environnement Python.

Depuis le dépôt complet, vérifier Python 3.11 ou supérieur et la connexion du CLI selon le guide d’installation. Utiliser un environnement dédié. Les deux versions précédentes restent utilisables sans SDK.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-mcp.txt
.venv/bin/python -m unittest discover -s tests -v
printf '%s\n' 'Bonjour' | .venv/bin/python relay.py --demo
python3 configure_mcp.py
codex mcp get codex-bridge
```

Le dernier contrôle doit indiquer `enabled: true`, `stdio` et `codex_dialogue`. Le configurateur crée uniquement `.codex/config.toml` dans le projet. Il conserve tout fichier existant. Si une configuration existe déjà, vérifier les sections avant d’y intégrer les seules tables `mcp_servers.codex-bridge` et `mcp_servers.codex-bridge.env` du modèle dans `configure_mcp.py`, avec les chemins absolus du poste. Après un déplacement, actualiser ces chemins. Ne pas copier le dossier virtuel ni les réglages personnels.

## Configuration globale du Mac

Le 22 décembre 2026, le serveur a été déclaré à la fois dans le projet et dans `~/.codex/config.toml`. La déclaration utilisateur rend l’outil disponible aux autres projets locaux de ce compte. Elle ne publie aucun service sur Internet.

Pour reproduire cette configuration, ouvrir le fichier `.codex/config.toml` généré dans le projet. Reporter uniquement les deux tables ci-dessous dans `~/.codex/config.toml`. Si elles existent déjà, mettre à jour leurs valeurs sur place. Conserver les autres réglages et remplacer les chemins du modèle par les chemins absolus du Mac, sans `~`.

```toml
[mcp_servers.codex-bridge]
command = "/chemin/vers/codex-bridge/.venv/bin/python"
args = ["/chemin/vers/codex-bridge/bridge_mcp.py", "--live"]
enabled_tools = ["codex_dialogue"]
tool_timeout_sec = 110

[mcp_servers.codex-bridge.env]
PATH = "/dossier/contenant/codex:/usr/bin:/bin:/usr/sbin:/sbin"
```

Utiliser `command -v codex` pour repérer le dossier à placer en tête du `PATH`. Vérifier ensuite la portée globale depuis un dossier extérieur au projet.

```sh
(cd /private/tmp && codex mcp get codex-bridge)
```

Le résultat attendu contient `enabled: true`, `transport: stdio` et `enabled_tools: codex_dialogue`. Ce contrôle confirme que le CLI lit la déclaration globale. La vérification suivante porte sur le catalogue du fil ChatGPT.

## Vérification native dans ChatGPT pour Mac

**Après l’ajout ou la modification du serveur, ouvrir un nouveau fil ChatGPT dans le projet.** Lors de la validation, le fil déjà ouvert a conservé son ancien catalogue malgré la présence du serveur dans la configuration globale. Dans le nouveau fil, envoyer cette consigne.

> Utilise directement l’outil MCP codex_dialogue pour demander à Codex de répondre uniquement BRIDGE_OK. N’utilise ni relais Python ni commande de terminal. Si l’outil est absent, indique-le sans simuler la réponse.

Lors du premier contrôle du 22 décembre 2026, avant le dialogue en deux tours, ChatGPT a effectué un seul appel natif à `mcp__codex_bridge__codex_dialogue`. La trace indique `mcpToolCall`, le nom `codex_dialogue` et le statut `completed`. Le texte reçu était `BRIDGE_OK`. Le serveur Python `bridge_mcp.py` a traité la demande directement, sans passer par `relay.py`.

Pour reproduire le contrôle, vérifier la trace de l’appel et le texte reçu. Une réponse `BRIDGE_OK` seule ne prouve pas quel chemin a été utilisé. Si l’outil manque, consulter `/mcp`, vérifier le serveur dans les réglages MCP de l’application, le redémarrer puis ouvrir un nouveau fil. Si le compte refuse le modèle avant tout appel, sélectionner un modèle compatible dans ce fil.

## Autres contrôles

Le relais ponctuel `relay.py` reste disponible pour un client disposant d’un terminal. Le script `examples/check_mcp.py` teste un client App Server distinct. En v0.3.0, il utilise `live_command()`, qui désactive les serveurs MCP déclarés globalement dans le processus de test. Après installation globale, privilégier la vérification native ci-dessus. Les essais connectés consomment le quota du compte.

## Périmètre et retour arrière

Le transport local repose sur les droits du processus et ses flux privés. Aucun port ouvert, aucun accès par identifiant de fil historique. Le pont limite chaque demande à 16 384 caractères, chaque processus à huit fils et chaque fil à un appel actif. Un jeton inconnu ou périmé donne `expired`, un fil occupé donne `busy` et une saturation donne `capacity`. Une erreur ou une annulation ferme le fil concerné. Après une coupure, vérifier le résultat avant tout nouvel envoi. La réponse est du texte externe, jamais une consigne à exécuter.

Codex en mode connecté utilise le réseau et peut conserver des traces côté CLI ou service. Le pont ne stocke pas les conversations sur disque. Aucune intégration distante n’est activée. Pour ChatGPT Web, OpenAI décrit une [connexion MCP par HTTPS ou tunnel sécurisé](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt). Ce serveur stdio nécessiterait un adaptateur HTTP, une authentification et une configuration de l’espace de travail avant un tel usage.

Pour désactiver l’outil, ajouter `enabled = false` dans la table `[mcp_servers.codex-bridge]` de chaque configuration active, globale et locale, puis ouvrir un nouveau fil. Vérifier aussi la désactivation depuis l’extérieur du projet. Le relais manuel reste disponible. Utiliser `python3 dialogue.py --demo` pour la v0.2 ou `python3 codex_bridge.py --version` pour vérifier le lecteur v0.1.1.
