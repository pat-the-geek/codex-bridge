# Installation sur un autre Mac

Pour le débat v0.4, suivre le [guide du serveur de débat](debate.md). Il peut fonctionner sans activation du serveur v0.3.

Pour la v0.3, suivre ensuite le [guide MCP](mcp.md). Le configurateur écrit dans le projet. Pour retrouver la configuration globale du Mac, ajouter les tables du serveur dans `~/.codex/config.toml`, vérifier sa détection hors du projet puis ouvrir un nouveau fil ChatGPT pour le test natif.

1. Installer [Python pour macOS](https://www.python.org/downloads/macos/) et le [CLI Codex](https://developers.openai.com/codex/cli/). Vérifier que le terminal sélectionne le bon exécutable, notamment si plusieurs versions coexistent.
2. Transférer uniquement les fichiers suivis du projet. Depuis le dépôt source, `git archive --format=zip -o ../codex-bridge.zip HEAD` produit une archive sans configuration locale. La décompresser dans un dossier neuf. Une fois un dépôt distant validé et disponible, un clone pourra remplacer cette étape.
3. Dans le dossier extrait, exécuter les contrôles suivants.

```sh
which -a python3 codex
python3 -V
codex --version
codex app-server --help
python3 -m unittest discover -s tests -v
codex login
codex login status
```

Le lecteur autonome a été testé avec Python 3.14.1 et Codex CLI 0.179.0. Les [serveurs MCP de la v0.4.7](migration-v047.md) utilisent leur propre CLI 0.180.0. Pour actualiser le CLI autonome compatible, terminer les travaux en cours puis lancer `codex update`. Refaire les tests après chaque mise à jour. Aucun serveur MCP supplémentaire n’est requis.

## Essai réel

Dans `codex`, demander une réponse limitée au mot `BRIDGE_OK`. Une fois le tour terminé, quitter le CLI. Exécuter `python3 codex_bridge.py --list`, puis lire le fil récent selon le [README](../README.md). Vérifier l’état et le mot attendu. Les fils d’un autre poste ne sont pas transférés par Git.

## Fil par défaut facultatif

```sh
umask 077
cp -n config.example.toml config.local.toml
chmod 600 config.local.toml
nano config.local.toml
python3 codex_bridge.py
```

Saisir le fil dans la chaîne vide. Pour changer temporairement de fil, passer un argument. Pour revenir au choix explicite, vider la chaîne et exécuter `unset CODEX_BRIDGE_THREAD_ID`.

## Diagnostic

| Symptôme | Contrôle |
|---|---|
| Fil absent ou TOML invalide | Vérifier les guillemets de `thread_id` ou passer un argument. |
| Connexion interrompue | Contrôler le PATH, les droits du compte et la connexion du CLI dans ce terminal. |
| Erreur RPC | Vérifier la disponibilité du fil sur ce poste et la compatibilité du protocole. |
| Délai dépassé | Tester le CLI séparément. Chaque requête dispose de 30 secondes. |
| Durée indéterminée | Un tour interrompu peut ne fournir aucune durée. |
| Échec de lecture | Vérifier le format JSON et la limite de 32 Mio par ligne. |

## Vérifier le dialogue v0.2

Depuis l’archive complète, lancer `python3 examples/client.py` puis suivre le [guide du dialogue](dialogue.md) pour le test connecté facultatif.
