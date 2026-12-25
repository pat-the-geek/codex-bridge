# Historique

## Documentation — Codex Bridge au quotidien

- [Trois échanges réels](docs/au-quotidien.md) et quatre appels natifs réussis, dont deux dans le même fil. Illustration et exemples actualisés. Aucun changement du programme.

## Documentation — cible de la révision

- [Comparaison de revision_target](docs/revision-target.md) sur 48 réponses et relecture séparée des cibles. Version locale v0.5.0 inchangée.
- Les identifiants historiques cités dans les rapports correspondent aux révisions locales. La copie publiée emploie une identité de projet pour préserver les coordonnées personnelles.

## Documentation — seconde lecture indépendante

- [Relecture des 56 réponses et 40 nouvelles réponses](docs/relecture-v051.md). Schéma actualisé et limites sur l’autocorrection spontanée. La v0.5 reste inchangée.

## Documentation — correction et changement de règle

- [Résultats des 56 appels comparatifs](docs/deux-axes-v051.md) et schéma actualisé. Les deux variantes de la v0.5.1 restent expérimentales.

## Documentation — comparaison non numérique

- [Douze scénarios et 24 réponses réelles](docs/comparaison-v051.md). Illustration mise à jour. Serveur v0.5 inchangé.

## Documentation — pilote v0.5.1

- [Comparaison des 48 réponses](docs/pilote-v051.md) et préparation de douze cas non numériques. Aucun changement du serveur v0.5.

## Documentation — évaluation du 25 décembre 2026

- [Résultats des 20 dialogues réels](docs/evaluation-v05.md), extraits des échanges et proposition de champ `revision_type` pour la v0.5.1. Le contrat de la v0.5 reste inchangé.

## v0.5.0 — dialogue critique et reprise consentie

- Mode facultatif de `codex_dialogue` avec six champs, dont la preuve manquante et la vérification proposée. Texte brut conservé en cas de format inattendu.
- Reprise dans un fil neuf avec résumé approuvé. Aucun rejeu automatique ni stockage supplémentaire.
- [Simulateur et démonstration MCP](docs/quality.md), sept nouveaux tests et mise à jour du contrôle de découverte. Moteur direct et débat v0.4.7 conservés.

## v0.4.7 — migration MCP et CLI local

- Passage des deux serveurs, du relais et des clients de test au SDK MCP 2.4.1. Réponses textuelles et structurées conservées.
- Sélection du CLI 0.180.0 fourni par le paquet officiel dans l’environnement du projet. Aucun changement du CLI global.
- Deux nouveaux tests de migration et [procédure de retour à la v0.4.6](docs/migration-v047.md).

## v0.4.6 — relation et incertitude

- Relecture en deux étapes dans le même appel. En cas de doute, la consigne demande une observation permettant de trancher.
- Cinq champs conservés, trois scénarios simulés, trois nouveaux tests et démonstration MCP hors ligne avec `--uncertain`.

## v0.4.5 — nature de la relation

- Ajout de `relation_type` à `review` sans nouvelle entrée ni appel supplémentaire. Les valeurs sont `reformulation`, `equivalence`, `inference` et `unassessed`.
- Conservation des quatre classements v0.4.4 quand la nouvelle balise manque ou reste ambiguë.
- Six scénarios simulés, six nouveaux tests et [démonstration MCP hors ligne](docs/debate.md#essayer-la-v045-hors-ligne) avec `--relation`.

## v0.4.4 — forme du lien justificatif

- Ajout de `link_status` au résultat de `review` sans nouvelle entrée ni quatrième appel à Codex.
- Conservation des classements v0.4.3 quand la balise de lien manque. Une balise inexploitable donne `unassessed`.
- Huit nouveaux tests, une démonstration hors ligne avec `--link` et [cinq débats connectés](docs/debate.md#cinq-débats-connectés-sur-un-sondage-fictif).

## v0.4.3 — prémisse, raisonnement et conclusion

- Ajout de `reasoning_status` et `conclusion_status` à la relecture en trois appels maximum. Conservation de `premise_status` et de la réponse intégrale.
- Quatre cas simulés, sept nouveaux tests et [deux débats connectés](docs/debate.md#deux-essais-connectés-sur-le-même-transfert).

## v0.4.2 — détection des erreurs corrélées

- Relecture des hypothèses communes et rectification de la synthèse au troisième appel.
- Ajout de `premise_status` au résultat final, avec conservation du texte si le classement est absent ou ambigu.
- Quatre cas simulés, cinq nouveaux tests et [essai connecté](docs/debate.md#essai-connecté-sur-un-lot-de-photos). Commande hors ligne `.venv/bin/python examples/debate_demo.py --check`.

## v0.4.1 — contexte commun et avis indépendants

- Ajout de `prepare` dans `codex_debat`. Les faits incomplets donnent lieu à une demande de précision sans appel à Codex.
- Conservation du contexte dans `record.brief` et de la proposition de ChatGPT à part jusqu’à la critique croisée. Trois appels maximum à Codex.
- Compatibilité avec le démarrage direct de la v0.4.0. Sept nouveaux tests et [essai connecté sur une galerie mobile](docs/debate.md#essai-connecté-sur-la-galerie).

## v0.4.0 — débat contradictoire local

- Ajout de `codex_debat` dans un serveur distinct, avec avis séparés, critique croisée et droit de rectification.
- Simulation sur 20 questions en deux conditions et essai connecté sur un cas d’architecture.
- Dossier éphémère, arrêt explicite et plafond de trois appels par débat. [Guide](docs/debate.md).
- Conservation des exécutables et tests v0.3.

## Documentation du 22 décembre 2026

- [Évaluation comparative de la v0.4](docs/evaluation-v04.md) sur 40 débats connectés et proposition de contexte factuel commun pour la v0.4.1. Aucun changement du moteur.
- Intégration des [trois échanges et de la feuille de route validée](docs/roadmap.md). Le débat contradictoire devient la priorité de la v0.4. Aucun changement du code de la v0.3.0.

## v0.3.0 — liaison MCP locale

- Transcription du [dialogue réel en deux tours](docs/mcp.md#dialogue-réel-en-deux-tours) et validation du rappel mot pour mot dans une même conversation temporaire.
- Outil `codex_dialogue`, jetons temporaires et limite de huit conversations.
- Configuration du projet par `configure_mcp.py` et procédure de déclaration globale dans `~/.codex/config.toml`.
- Validation native dans un nouveau fil ChatGPT pour Mac le 22 décembre 2026. Un appel à `codex_dialogue` a renvoyé `BRIDGE_OK` sans relais.
- Relais ponctuel et contrôle connecté à deux tours conservés.
- Huit tests supplémentaires avec le SDK MCP. Lecteur et moteur v0.2 conservés.
- Aucune exposition HTTP ni publication.

## v0.2.0 — locale, sans publication

- Dialogue JSON sur stdio, serveur simulé et client à deux tours.
- Fils éphémères, annulation bornée et filtrage des réponses par fil et tour.
- Choix du modèle par défaut du serveur pour le dialogue uniquement.
- Validation avec Codex CLI 0.179.0 sur deux tours synthétiques. Lecteur v0.1.1 inchangé.

## Préparation locale — 22 décembre 2026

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
