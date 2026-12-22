# De v0.1 à v1.0

Le lecteur v0.1.1, le dialogue local v0.2.0 et le serveur MCP v0.3.0 sont disponibles. Les étapes suivantes sont des propositions, sans échéance de publication.

| Version | Objectif | Critère de validation |
|---|---|---|
| v0.1 | Lecture locale du dernier tour | Tests hors ligne et relecture d’un fil réel, sans création de tour. |
| v0.2 | Dialogue bidirectionnel local | Enchaîner deux demandes sur un même fil et rendre chaque réponse une seule fois au bon client. |
| v0.3 | Liaison locale par MCP | Appel natif validé dans un nouveau fil ChatGPT pour Mac. Deux tours vérifiés séparément avec le client MCP. |
| v0.4 | Navigation dans l’historique | Parcourir plusieurs pages et distinguer dernier tour et dernière réponse complète sur des fils simulés. |
| v0.5 | Outils MCP contrôlés | Autoriser une lecture ciblée, refuser les outils non prévus et tester le refus d’une écriture. |
| v0.6 | Liaison distante avec ChatGPT Web | Valider le transport disponible et l’authentification. Isoler deux conversations et refuser un accès hors périmètre. |
| v0.7 | Résilience | Reprendre après interruption sans rejouer une action déjà exécutée. |
| v0.8 | Distribution | Reproduire l’installation sur un Mac vierge et tester la mise à niveau. |
| v0.9 | Version candidate | Revoir les permissions, les dépendances, les journaux, la licence et le retour arrière. |
| v1.0 | Interface stable | Valider le parcours complet sur les versions prises en charge et publier un contrat de compatibilité après approbation. |

## Validation v0.2

Le [dialogue local](dialogue.md) a passé les essais simulés et deux tours connectés sur un même fil éphémère. La [liaison native v0.3](mcp.md) a ensuite été validée dans ChatGPT pour Mac avec la configuration globale. La connexion distante reste prévue en v0.6.
