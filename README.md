# Codex Bridge

![La session locale ChatGPT dialogue avec Codex via Codex Bridge et appelle séparément les autres serveurs MCP locaux.](docs/codex-bridge.svg)

**Liaison MCP v0.3.0 · dialogue v0.2.0 · lecteur v0.1.1**

Codex Bridge permet à un script Python ou à une application compatible MCP de poser une question à Codex, de récupérer sa réponse et de poursuivre la discussion sans copier-coller les échanges entre deux fenêtres.

## À quoi sert Codex Bridge ?

Imaginons que vous développiez une application de prise de notes. Vous pouvez envoyer à Codex un court extrait choisi par l’utilisateur, lui demander d’en dégager les décisions, puis demander « Lesquelles ont encore besoin d’une date ? ». En réutilisant la même conversation, votre application obtient une réponse qui tient compte du premier échange. Elle peut ensuite présenter le résultat à l’utilisateur avant tout enregistrement.

| Votre besoin | Ce que permet la passerelle |
|---|---|
| Interroger Codex depuis une application | Appeler l’outil MCP `codex_dialogue` et afficher la réponse dans l’interface déjà utilisée. |
| Automatiser une suite de questions | Envoyer des messages JSON depuis un programme et associer chaque réponse à sa demande. |
| Retrouver le résultat d’un travail passé | Relire la réponse finale du dernier tour d’un fil enregistré, avec son état et sa durée, sans relancer la tâche. |
| Développer et tester hors ligne | Simuler les échanges et les interruptions sans utiliser de compte Codex ni transmettre de données réelles. |

**Vous choisissez le contenu envoyé.** La passerelle communique par les flux locaux des processus, sans ouvrir de port réseau. En mode connecté, le CLI transmet les demandes au service Codex. Le dialogue utilise un fil temporaire distinct des conversations enregistrées que consulte le lecteur.

## Demander une réponse à Codex depuis la session locale

Après [installation du serveur MCP](docs/mcp.md), demander « Via Codex Bridge, demande à Codex de répondre BRIDGE_OK ». Le client peut appeler `codex_dialogue` et poursuivre sur le même fil. Le relais ponctuel fonctionne aussi depuis une session avec terminal. Aucune connexion à ChatGPT Web n’est activée.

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
