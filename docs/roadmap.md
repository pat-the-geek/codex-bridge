# De v0.1 à v1.0

Seule la série v0.1 est implémentée. Les étapes suivantes sont des propositions, sans échéance de publication.

| Version | Objectif | Critère de validation |
|---|---|---|
| v0.1 | Lecture locale du dernier tour | Tests hors ligne et relecture d’un fil réel, sans création de tour. |
| v0.2 | Navigation dans l’historique | Parcourir plusieurs pages et distinguer dernier tour et dernière réponse complète sur des fils simulés. |
| v0.3 | Sortie JSON et diagnostics | Schéma stable, erreurs explicites, tests de délai et de taille sans fuite de contenu. |
| v0.4 | Exécution locale sur demande | Créer ou reprendre un fil de test, suivre un tour et confirmer son annulation. |
| v0.5 | Outils MCP contrôlés | Autoriser une lecture ciblée, refuser les outils non prévus et tester le refus d’une écriture. |
| v0.6 | Liaison avec ChatGPT | Valider le transport disponible et l’authentification. Isoler deux conversations et refuser un accès hors périmètre. |
| v0.7 | Résilience | Reprendre après interruption sans rejouer une action déjà exécutée. |
| v0.8 | Distribution | Reproduire l’installation sur un Mac vierge et tester la mise à niveau. |
| v0.9 | Version candidate | Revoir les permissions, les dépendances, les journaux, la licence et le retour arrière. |
| v1.0 | Interface stable | Valider le parcours complet sur les versions prises en charge et publier un contrat de compatibilité après approbation. |
