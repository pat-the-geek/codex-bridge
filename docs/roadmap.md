# De v0.1 à v1.0

Seule la série v0.1 est implémentée. Les étapes suivantes sont des propositions, sans échéance de publication.

| Version | Objectif | Critère de validation |
|---|---|---|
| v0.1 | Lecture locale du dernier tour | Tests hors ligne et relecture d’un fil réel, sans création de tour. |
| v0.2 | Dialogue bidirectionnel local | Enchaîner deux demandes sur un même fil et rendre chaque réponse une seule fois au bon client. |
| v0.3 | Sortie JSON et diagnostics | Schéma stable, erreurs explicites, tests de délai et de taille sans fuite de contenu. |
| v0.4 | Navigation dans l’historique | Parcourir plusieurs pages et distinguer dernier tour et dernière réponse complète sur des fils simulés. |
| v0.5 | Outils MCP contrôlés | Autoriser une lecture ciblée, refuser les outils non prévus et tester le refus d’une écriture. |
| v0.6 | Liaison avec ChatGPT | Valider le transport disponible et l’authentification. Isoler deux conversations et refuser un accès hors périmètre. |
| v0.7 | Résilience | Reprendre après interruption sans rejouer une action déjà exécutée. |
| v0.8 | Distribution | Reproduire l’installation sur un Mac vierge et tester la mise à niveau. |
| v0.9 | Version candidate | Revoir les permissions, les dépendances, les journaux, la licence et le retour arrière. |
| v1.0 | Interface stable | Valider le parcours complet sur les versions prises en charge et publier un contrat de compatibilité après approbation. |

## v0.2 — Du lecteur au dialogue

Le premier client sera un programme local de test sur stdio. Il jouera le rôle du demandeur jusqu’à validation d’un transport authentifié pour ChatGPT. Conserver la lecture v0.1 par défaut. Seul un mode explicite de dialogue pourra démarrer un tour.

### 1. Définir et simuler l’échange

Recevoir une ligne JSON par demande avec un identifiant unique, un texte et une référence de conversation. Associer chaque conversation à un fil autorisé de la session. Renvoyer une ligne avec le même identifiant, un état terminal et le texte final éventuel. Réserver stdout au protocole et exclure des diagnostics textes, secrets et identifiants réels.

### 2. Suivre le bon tour

Vérifier les messages sur le CLI cible. Après initialisation, créer ou reprendre le fil, envoyer `turn/start` et associer la demande au couple fil et tour. Traiter les notifications jusqu’à `turn/completed`. Rassembler les messages finaux du tour sans dupliquer les fragments. Ne jamais attribuer la dernière réponse de l’historique à une demande en attente.

### 3. Encadrer les interruptions

Limiter à une demande active par fil. Refuser les doublons de la session et les demandes d’outils ou d’approbation. Sur annulation, demander l’interruption et attendre sa confirmation pendant un délai borné. En cas de déconnexion ou de délai sans confirmation, signaler un état inconnu sans relance automatique. Préserver la distinction entre durée inconnue et zéro.

### 4. Décider du passage en usage réel

Sur simulateur, entrelacer deux fils avec des notifications tardives et répétées. Vérifier une seule sortie par demande, aucune fuite entre fils et aucun nouvel envoi après coupure. Tester aussi erreur RPC, absence de texte, refus d’outil et annulation. Rejouer les tests v0.1 puis vérifier deux échanges successifs sur un fil jetable sans outils ni écriture. En cas d’échec, désactiver le mode dialogue et revenir au lecteur.
