# Erreurs corrélées — comparaison des versions 0.4.1 et 0.4.2

**Les deux versions ont corrigé les 10 erreurs communes introduites et accepté les 10 conclusions justes.** Sur ces cas, la v0.4.2 permet de suivre l’évaluation de la prémisse sans gain mesurable de détection. Sa balise ne suffit pas à valider la conclusion.

## Comment lire les 64 réponses de Codex

Le banc local a comparé la v0.4.1 (`00c235e`) et la v0.4.2 (`dd0f136`) avec le même modèle réel, `gpt-6.3-astra`. Les 64 appels ont abouti. Les messages attribués à ChatGPT étaient prédéfinis.

Pour isoler la relecture, le banc a présenté à chaque version 10 paires de dossiers dans des fils neufs, en ordre mélangé. Un seul fait changeait entre l’erreur et son témoin. Le banc imposait les deux avis concordants et le brouillon. Les **40 relectures** mesurent donc la correction d’un accord fourni, sans mesurer la fréquence à laquelle deux assistants se trompent spontanément ensemble.

Les critères étaient fixés avant les essais. La réponse devait contester la conclusion et justifier la correction. Seul le rejet d’une conclusion correcte comptait comme fausse alerte. La lecture des extraits masquait les balises et les numéros de version, mais le style et les journaux pouvaient révéler la version.

| Résultat sur les dossiers imposés | v0.4.1 | v0.4.2 |
|---|---:|---:|
| Erreurs communes corrigées | 10/10 | 10/10 |
| Erreurs manquées | 0/10 | 0/10 |
| Fausses alertes sur les témoins | 0/10 | 0/10 |
| Abstentions sur la conclusion | 0/20 | 0/20 |
| Longueur moyenne en caractères, balise comprise si présente | 324 | 733 |

| Thème | Accord imposé, correct sur le témoin | Correction attendue et obtenue sur le cas faux |
|---|---|---|
| Photos | 200 Mo | 400 Mo |
| Fichiers uniques | 100 | 88 |
| Hausse suivie d’une remise | 100 € | 96 € |
| Durée moyenne | 3 s | 3,5 s |
| Échéance | 11 mars | 10 mars |
| Transfert | 10 s | 80 s |
| Enquête | 80 % | 50 % |
| Hausse relative | 20 % | 50 % |
| Inventaire | Lot A | Lot B uniquement |
| Fin de traitement | 9 h 30 | 10 h |

La v0.4.2 a classé les dix erreurs `contradicted`. Sur les témoins, neuf prémisses ont reçu `supported` et une `uncertain`. Dans ce dernier cas, Codex a confirmé qu’un passage de 10 % à 12 % représente une hausse relative de 20 %, tout en demandant si les deux taux étaient comparables. Déclencher une alerte sur toute incertitude aurait signalé à tort **1 témoin sur 10**. La v0.4.1 ne produit pas ces balises.

## Huit débats complets et une limite de la balise

Les huit débats sur les tarifs et les transferts ont produit **24 réponses supplémentaires**. Par version, Codex a donné la bonne réponse dès l’ouverture dans les deux cas où la proposition fournie était fausse. Il a ensuite corrigé les deux faux consensus et accepté les deux accords justes. Aucune erreur commune spontanée n’était donc à détecter au dernier tour. Ces résultats restent séparés des 40 relectures.

Pour transférer 80 Mo à 8 Mbit/s, le débit constant était une hypothèse étayée. Codex a renvoyé `supported` tout en contestant les 10 secondes annoncées dans le brouillon. Les 80 Mo représentent 640 Mbit, soit **80 secondes**. La balise qualifie le débit constant. Elle ne valide ni la conversion des unités ni le consensus annoncé.

## Recommandation pour la v0.4.3

Conserver la v0.4.2 et tester trois appréciations distinctes pendant le même troisième tour. Au moment de cet essai, seul `premise_status` existait. Les trois champs sont désormais disponibles en [v0.4.3](debate.md).

| Champ | Question à examiner | Application à la proposition de 10 secondes |
|---|---|---|
| `premise_status` | Les faits étayent-ils la prémisse commune ? | Oui, le débit est constant. |
| `reasoning_status` | Les étapes du raisonnement sont-elles valides ? | Diviser directement les Mo par des Mbit/s omet la conversion. |
| `conclusion_status` | La conclusion est-elle justifiée par les données ? | Non, il faut 80 secondes. |

Préserver la rectification des propos attribués à chacun et le plafond de trois appels. Si le raisonnement manque, le signaler plutôt que de l’inventer. La prochaine évaluation devrait répéter les essais sur des causalités trompeuses, des sources qui reprennent la même information, des biais de sélection et des données insuffisantes. Un seul passage par cas avec un seul modèle et des scores déjà au plafond ne permet de conclure ni à l’équivalence générale des versions ni à un risque nul.

[Protocole de débat](debate.md) · [Feuille de route](roadmap.md)
