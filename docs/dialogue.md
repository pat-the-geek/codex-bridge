# Dialogue local v0.2.0

Depuis la racine du projet, avec Python 3.11 ou plus récent, lancer le client de démonstration. Il attend chaque réponse avant d’envoyer la demande suivante.

```sh
python3 examples/client.py
```

Pour un essai connecté, vérifier le compte avec `codex login status`. La commande suivante envoie deux consignes synthétiques au service et consomme le quota du compte. Les deux tours doivent rendre `BRIDGE_OK`. Le second demande de répéter la réponse précédente.

```sh
python3 examples/client.py --live
```

## Relier un programme local

Lancer `python3 dialogue.py --demo` pour simuler le serveur ou `python3 dialogue.py --live` pour contacter Codex. Garder le processus ouvert. Écrire un objet JSON UTF-8 par ligne sur son entrée et vider le tampon après chaque ligne. Lire une ligne de sortie par demande. Exemple simulé avec la demande puis sa réponse.

```json
{"id":"q1","conversation":"a","text":"Bonjour"}
{"id":"q1","status":"completed","durationMs":0,"text":"1 — Bonjour"}
```

Les trois champs d’entrée sont des chaînes non vides. Choisir un identifiant inédit pour chaque demande, même après un refus. Réutiliser la même conversation pour garder le contexte. Les réponses de conversations distinctes peuvent arriver dans le désordre. Un nom de conversation désigne un nouveau fil éphémère dans ce processus. Il ne donne aucun accès à un fil enregistré. La fin de l’entrée attend les tours actifs puis ferme les serveurs.

Pour annuler une demande active, écrire `{"cancel":"q1"}` sur une autre ligne. La réponse terminale porte l’identifiant initial. En simulation, le texte `/wait` permet cet essai. Un tour terminé avant l’annulation peut encore réussir.

| État | Interprétation |
|---|---|
| `completed` | Texte final éventuellement vide. Les fragments et commentaires sont ignorés. |
| `interrupted`, `failed` | Fin confirmée sans restitution de texte partiel. Une durée inconnue vaut `null`, zéro reste zéro. |
| `cancelled` | Annulation reçue avant le début du traitement. |
| `invalid`, `duplicate`, `busy`, `capacity` | Entrée invalide, identifiant déjà reçu, fil occupé ou limite de huit conversations atteinte. Aucun tour supplémentaire. |
| `refused`, `error`, `unknown` | Requête serveur refusée, erreur RPC ou résultat incertain. La conversation est fermée. |
| `closed` | Conversation déjà fermée. Vérifier ce qui a abouti avant toute nouvelle demande. |

## Fonctionnement et limites

Chaque conversation a son propre processus App Server et son dossier temporaire. Après initialisation, le pont lit `model/list` et sélectionne le modèle marqué `isDefault` pour `thread/start`. Le modèle configuré sur le Mac de test était incompatible avec le compte. Les préférences globales restent intactes.

Le pont appelle `turn/start`, filtre `item/completed` et `turn/completed` par fil et tour et dédoublonne les messages finaux par identifiant. La limite asyncio est de 32 Mio par ligne serveur. Après 90 secondes, il demande `turn/interrupt` si le tour est identifié et attend au plus cinq secondes de confirmation. Une coupure sans confirmation laisse le résultat inconnu. Aucun renvoi automatique.

Réserver le mode connecté à des entrées de confiance. Le pont demande un environnement en lecture seule, désactive les approbations, la recherche web, les applications, les plugins, les hooks, le shell et les serveurs MCP déclarés dans le fichier utilisateur. Il refuse les requêtes interactives du serveur. Ces réglages ne garantissent pas l’absence de tout outil interne ou de traces du CLI. Codex conserve son accès au compte et au réseau. Aucun service entrant ni raccordement automatique à ChatGPT.

Pour revenir au lecteur, fermer l’entrée et lancer `python3 codex_bridge.py` avec le fil configuré. Les fils éphémères ne sont pas repris après fermeture. Redémarrer le processus pour libérer les huit emplacements et oublier les identifiants réservés.
