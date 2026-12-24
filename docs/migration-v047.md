# v0.4.7 — MCP 2.4.1 et Codex CLI 0.180.0

Les serveurs `codex_dialogue` et `codex_debat` chargent le SDK Python MCP 2.4.1. Pour chaque dialogue connecté, ils lancent le binaire officiel de `openai-codex-cli-bin==0.180.0` par son chemin absolu. La version de `codex` dans le terminal peut donc différer. Le CLI autonome du Mac reste à la version 0.179.0. Le lecteur historique et le dialogue autonome continuent de suivre le PATH.

Le module `mcp_runtime.py` regroupe la découverte des outils, la conversion des résultats et la fermeture des sessions. Le protocole de débat garde ses cinq champs et ses trois appels maximum. La liaison `codex_dialogue` conserve son numéro de contrat 0.3.0. Le moteur Python pilote toujours App Server directement.

### Réinstallation et contrôle

Sur un nouveau Mac, depuis une copie complète du projet avec Python 3.11 ou supérieur et un environnement neuf, exécuter les commandes suivantes. Sur ce Mac déjà configuré, commencer au contrôle `pip check`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-mcp.txt
.venv/bin/python -m pip check
.venv/bin/python -c 'from importlib.metadata import version; print(version("mcp"))'
CLI=$(.venv/bin/python -c 'from codex_cli_bin import bundled_codex_path; print(bundled_codex_path())')
"$CLI" --version
"$CLI" login status
.venv/bin/python debate_mcp.py --version
.venv/bin/python -W error -m unittest discover -s tests
.venv/bin/python examples/debate_demo.py --uncertain
```

Les versions attendues sont 2.4.1, 0.180.0 et 0.4.7. Si le compte est déconnecté, utiliser `"$CLI" login` avant les essais connectés. Les tests hors ligne restent utilisables sans compte. Les déclarations MCP existantes qui visent `.venv/bin/python` restent valables. Après avoir terminé les échanges en cours, relancer les serveurs et ouvrir un nouveau fil du projet pour charger la nouvelle version.

### Vérifications sur ce Mac

| Contrôle | Résultat |
|---|---|
| Copie de la v0.4.6 et MCP 1.30.0 | 73 tests réussis sur 73 |
| v0.4.7 et MCP 2.4.1 | 75 tests réussis sur 75 |
| Client MCP 1.30.0 vers les deux serveurs 2.4.1 | Découverte, appel simple et rejet des entrées invalides vérifiés |
| CLI 0.180.0 avec réponses simulées localement | Deux tours de dialogue et trois tours de débat, contexte conservé |

Ces contrôles de migration utilisaient un service de réponses local. La [validation réelle](validation-v047.md) a ensuite confirmé les deux outils dans le fil natif existant et les versions techniques sur des serveurs neufs lancés séparément.

### Revenir à la v0.4.6

Le commit `f9478d0` conserve les sources de référence. Sur ce Mac, la copie privée `private/v046` contient ces sources et l’ancien environnement. Depuis la racine, lancer `(cd private/v046 && .venv/bin/python -m unittest discover -s tests)` pour le vérifier sans changer la version active. Utiliser directement le Python de la copie, car les scripts d’activation de l’ancien environnement conservent leur chemin d’origine.

Pour réactiver cette version, faire pointer ensemble la commande Python et les scripts des déclarations MCP concernées vers la copie v0.4.6, puis relancer les serveurs. Pour revenir à la v0.4.7, rétablir les chemins du projet principal. Sur cette installation, `.venv` pointe vers `private/v047/env`. Ce dossier est nécessaire au fonctionnement des serveurs. Sur une autre machine, recréer chaque environnement à partir du fichier de dépendances de sa version.

[Installation](installation.md) · [Configuration MCP](mcp.md) · [Débat](debate.md)
