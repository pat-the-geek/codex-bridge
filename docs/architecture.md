# Architecture et confidentialité

```text
Terminal → codex_bridge.py ⇄ codex app-server --listen stdio://
          état et texte ←   historique accessible au CLI
```

Le processus Python envoie du JSON délimité par des sauts de ligne. La sortie d’erreur du CLI reste séparée. Le client attend la réponse à `initialize`, envoie la notification `initialized`, puis effectue une seule lecture. Voir le [protocole App Server](https://developers.openai.com/codex/app-server/).

| Mode | Requête | Données retenues |
|---|---|---|
| Liste | `thread/list`, limite 10 | ID et date de mise à jour, première page |
| Lecture | `thread/turns/list`, ordre décroissant, limite 1, vue complète | État, durée et texte des seuls `agentMessage` de phase `final_answer` |

Le client ignore les notifications et les réponses sans correspondance. Une requête interactive du serveur arrête la lecture. Le processus enfant reçoit une demande de terminaison, suivie si nécessaire d’un arrêt forcé après cinq secondes. Un succès du lecteur signifie que la consultation a abouti, même si le tour est interrompu. Une erreur d’usage renvoie 2, une erreur de lecture gérée renvoie 1.

## Dialogue v0.2

Le [module séparé](dialogue.md) démarre des tours uniquement en mode explicite. Les règles de lecture historique ci-dessus concernent `codex_bridge.py`.

## Dialogue entre ChatGPT et Codex en v0.3

ChatGPT appelle `codex_dialogue` avec la question dans `text`. Le serveur Python associe un jeton privé à un fil Codex éphémère et renvoie la réponse. Pour une relance, ChatGPT envoie un nouveau texte et le jeton `conversation` reçu au premier tour. Il peut alors synthétiser les deux réponses pour l’utilisateur. Le [guide MCP](mcp.md) détaille le scénario et la vérification native.

## Pourquoi utiliser App Server pour le débat ?

Le client Python garde un fil ouvert entre les tours et suit les événements de chaque réponse. Il peut ainsi retenir la proposition de ChatGPT jusqu’à la critique croisée. La [comparaison des interfaces](chatgpt-codex.md) distingue ce fonctionnement des tâches ponctuelles avec `codex exec` et des revues automatisées avec `codex review`.

## Frontière de confiance

Le lecteur n’ouvre aucun serveur réseau. Codex utilise néanmoins les droits et la configuration du compte et peut effectuer ses propres connexions. Vérifier l’exécutable résolu par le PATH. La vue complète transite en mémoire, y compris des éléments ensuite filtrés. Ne jamais exécuter automatiquement la sortie. Le terminal, ses journaux, les arguments et l’environnement peuvent révéler des informations privées.

Conserver les réglages Codex et les autorisations MCP en dehors du dépôt. Ne pas versionner de sauvegardes, sorties réelles ou fichiers de session. Avant chaque partage, contrôler `git status --short`, `git diff --cached` et l’identité du commit. Un fichier déjà suivi reste suivi malgré le fichier d’exclusion. En cas d’exposition, révoquer les autorisations concernées avant de nettoyer l’historique.

La session interactive peut appeler directement ses propres outils MCP. Pour [solliciter un second avis](mcp.md#qui-accède-à-quoi), elle sélectionne le texte à transmettre. Les deux serveurs passent le chemin absolu du CLI 0.180.0 à `live_command()` dans `dialogue.py` via `mcp_runtime.py`. Cette fonction ajoute `mcp_servers.<nom>.enabled=false` pour chaque serveur du fichier utilisateur, uniquement dans la commande du processus enfant. Le fichier reste intact. Bridge ne relaie pas les appels aux autres serveurs MCP. Le [serveur MCP local](mcp.md) reçoit les questions du client par stdio. Le processus Codex qui traite la question travaille dans un répertoire temporaire distinct du projet. Le raccordement distant reste à développer.
