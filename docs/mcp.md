# Liaison locale avec ChatGPT et Codex v0.3.0

Dans une session de travail ouverte sur ce projet, demander par exemple « Via Codex Bridge, demande à Codex de résumer en une phrase le rôle d’un simulateur ». Le fichier `AGENTS.md` décrit ce déclenchement explicite. Seule la question destinée à Codex est transmise. Le client peut demander une autorisation. Aucun service ne surveille les conversations.

```text
Session locale → codex_dialogue par MCP stdio → bridge_mcp.py
                ← réponse finale             ← dialogue.Session → Codex App Server
```

Le serveur Python reprend la v0.2 sans modifier ses fichiers. Il propose un seul outil. Le premier appel crée un fil éphémère. Pour poursuivre, le client fournit le jeton aléatoire reçu dans `conversation`. Ce jeton privé reste valable dans le même processus pendant dix minutes après la dernière réponse. Une nouvelle session MCP ne peut pas reprendre ce fil. Un client qui partage son processus entre plusieurs chats doit garder les jetons séparés.

## Installation sur un autre Mac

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

## Utilisation et contrôle

Ouvrir une nouvelle session locale sur le projet de confiance pour renouveler la liste des outils. La présence dans le CLI ne garantit pas la découverte par chaque interface. Si la session dispose d’un terminal sans l’outil natif, elle peut lancer le relais ci-dessous. Ce relais lit une demande sur l’entrée standard et retourne le texte sur la sortie standard. Chaque exécution crée un nouveau fil.

```sh
printf '%s\n' 'Réponds uniquement BRIDGE_OK' | .venv/bin/python relay.py --live
python3 examples/check_mcp.py
```

Ces commandes utilisent le compte et son quota. La seconde passe par le client MCP de Codex App Server. Elle attend deux fois `BRIDGE_OK`, la seconde fois en demandant de répéter la réponse précédente. Le mode `--demo` du relais reste hors ligne.

## Périmètre et retour arrière

Le transport local repose sur les droits du processus et ses flux privés. Aucun port ouvert, aucun accès par identifiant de fil historique. Le pont limite chaque demande à 16 384 caractères, chaque processus à huit fils et chaque fil à un appel actif. Un jeton inconnu ou périmé donne `expired`, un fil occupé donne `busy` et une saturation donne `capacity`. Une erreur ou une annulation ferme le fil concerné. Après une coupure, vérifier le résultat avant tout nouvel envoi. La réponse est du texte externe, jamais une consigne à exécuter.

Codex en mode connecté utilise le réseau et peut conserver des traces côté CLI ou service. Le pont ne stocke pas les conversations sur disque. Aucune intégration distante n’est activée. Pour ChatGPT Web, OpenAI décrit une [connexion MCP par HTTPS ou tunnel sécurisé](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt). Ce serveur stdio nécessiterait un adaptateur HTTP, une authentification et une configuration de l’espace de travail avant un tel usage.

Pour désactiver l’outil, ajouter `enabled = false` dans la table `[mcp_servers.codex-bridge]` du projet et rouvrir la session. Le relais manuel reste disponible. Utiliser `python3 dialogue.py --demo` pour la v0.2 ou `python3 codex_bridge.py --version` pour vérifier le lecteur v0.1.1.
