# Historique

## Non publié — 22 décembre 2026

- Tests du flux asyncio réglé à 32 Mio, avec lecture réelle d’une grande ligne simulée.
- Vérification des durées absentes, `null` et égales à zéro sur des tours interrompus.
- Exclusions Git étendues aux copies Python, secrets et exports locaux.
- Priorité v0.2 donnée au dialogue bidirectionnel. Lecteur 0.1.1 inchangé.

## v0.1.1 — préparation locale de la série v0.1

Première version destinée au dépôt. Aucun tag de publication.

- Extraction du fil privé hors du code et remplacement du nom du client par `codex-bridge`.
- Conservation de la lecture sans argument via la configuration locale et de la limite de 32 Mio par ligne.
- Ajout de `--list`, `--version` et du choix du fil par argument ou environnement.
- Traitement des durées nulles, des tours vides et des réponses sans message final.
- Arrêt borné du sous-processus après demande de terminaison, erreurs RPC sans copie du message serveur.
- Ajout du simulateur, des tests hors ligne et du guide de réinstallation.

## v0.1.0 — prototype local

Le prototype lançait Codex App Server en stdio, initialisait le client et lisait le dernier tour d’un fil fixe. Il affichait l’état, la durée et les messages finaux. Une durée nulle au sens JSON provoquait une erreur de division. L’original privé reste hors de l’historique Git.
