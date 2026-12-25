# Feuille de route de Codex Bridge

**Décision du 22 décembre 2026.** La priorité retenue pour la v0.4 est le débat contradictoire. ChatGPT et Codex ont convenu des étapes v0.4 à v0.6. ChatGPT a proposé la suite jusqu’à la v1.0. Le responsable du projet a validé l’ensemble de la feuille de route.

La [v0.4.0 locale](debate.md) a passé les contrôles simulés et un débat connecté. La comparaison sur les 20 scénarios est terminée. La v0.4.7 est disponible localement. La comparaison entre la v0.4.2 et la v0.4.1 ne départage pas les deux versions sur les erreurs introduites. Les critères ci-dessous décrivent les essais à réaliser avant de considérer chaque étape comme terminée. Aucune date de publication n’est fixée.

| Version | Objectif | Comment vérifier le résultat |
|---|---|---|
| v0.4 | Débat contradictoire | Sur 20 scénarios, vérifier que chacun formule son avis avant de lire celui de l’autre, que les désaccords sont restitués fidèlement et que Codex est appelé au plus trois fois. |
| v0.5 | Mémoire maîtrisée et reprise après interruption | Simuler une coupure à chaque étape. Reprendre à partir du seul résumé approuvé par l’utilisateur, sans perdre les décisions retenues ni exécuter deux fois une action. |
| v0.6 | Vérification documentaire locale | Rattacher chaque affirmation documentaire à une source MCP locale autorisée. Tester le refus des accès hors périmètre et de toute écriture. |
| v0.7 | Historique et recherche dans les débats | Retrouver une décision et les objections associées sur plusieurs pages de résultats. Distinguer le dernier tour de la dernière réponse complète. |
| v0.8 | Connexion sécurisée à ChatGPT Web | Vérifier l’authentification, isoler deux conversations et refuser toute demande hors du périmètre autorisé. |
| v0.9 | Stabilisation, installation et audit | Installer sur un Mac vierge, tester la mise à niveau et le retour arrière, puis examiner permissions, dépendances et journaux. |
| v1.0 | Version stable | Valider le parcours complet sur les versions prises en charge et documenter les garanties de compatibilité. |

### Comment se déroule un débat en v0.4

**Premier appel — deux avis séparés.** ChatGPT formule sa proposition avant de lire celle de Codex. Codex reçoit la question et les mêmes contraintes, sans la solution de ChatGPT. Le débat commence dans un fil Codex neuf pour éviter qu’une proposition antérieure influence cette première réponse.

**Deuxième appel — critique croisée.** ChatGPT examine la réponse de Codex et lui soumet sa propre proposition et ses objections. Codex peut relever un angle mort, défendre une autre option ou réviser son avis. ChatGPT prépare une synthèse qui attribue les arguments à chacun.

**Troisième appel — droit de rectification.** Codex peut signaler une déformation de sa position dans la synthèse provisoire. ChatGPT rend ensuite les deux propositions, les objections, les changements d’avis motivés, les désaccords restants et sa recommandation. La décision revient à l’utilisateur.

**Évaluation du 22 décembre 2026.** La [comparaison de 40 débats réels](evaluation-v04.md) a produit 120 réponses. L’alternative attendue apparaît dans 10 cas sur 20 sans avis préalable et 15 sur 20 avec cet avis. Sur les 12 questions jugées moins ambiguës après lecture, les deux conditions atteignent 9/12.

**v0.4.1 réalisée localement.** La phase préparatoire fixe le domaine, l’objectif et les contraintes avant les avis indépendants. Tester l’effet de cette clarification indépendamment de celui de la proposition, en conservant le plafond de trois appels.

## Recommandations et essais

La [comparaison des interfaces](chatgpt-codex.md) explique les choix techniques. Les objectifs v0.5 et v0.6 figurent dans le plan validé. L’automatisation des rôles reste une proposition issue de la réflexion sur les [erreurs corrélées](mcp.md#second-avis-sur-les-erreurs-corrélées).

**v0.4.2 évaluée.** Les deux versions ont corrigé les 10 erreurs introduites sans rejeter aucun des 10 témoins. La [v0.4.3](debate.md) distingue désormais prémisse, raisonnement et conclusion lors du troisième tour. [Résultats et protocole proposé](evaluation-v042.md).

**v0.4.3 évaluée.** Les [60 débats conçus avec Codex](evaluation-v043.md) ont produit 180 réponses. Les quatre écarts opposent `missing` à `invalid`. Les [12 variantes à faits constants](experimentation-implicite.md) ont donné un classement stable sur trois passages pour 9 textes sur 12 avec la v0.4.3 et 12 sur 12 avec la consigne expérimentale.

**v0.4.4 disponible localement.** Le champ [`link_status`](debate.md#lire-les-quatre-champs) distingue la forme de la validité. Les essais couvrent un lien implicite, des phrases sans rapport et deux déductions explicites de validité différente. La [comparaison sur 30 brouillons](evaluation-v044.md) donne 117 classements conformes sur 120 et 23 réponses stables sur 24 répétitions. Les trois écarts concernent le même texte.

**v0.4.5 disponible localement.** [`relation_type`](debate.md#lire-les-cinq-champs) complète `link_status`. Le [pilote de 200 réponses](experimentation-relations.md) montre un avantage pour l’extraction automatique, sans gain observé sur le classement. Les [360 relectures de 60 scénarios](evaluation-v045.md) confirment que les modèles peuvent reconnaître une inférence tout en jugeant sa conclusion incertaine.

**v0.4.6 — relation et incertitude.** La [relecture en deux étapes](debate.md#trois-lectures-du-triangle) conserve les cinq champs. La comparaison sur 192 relectures est terminée. Les commentaires restent à faire annoter indépendamment.

**v0.4.7 — référence stable locale recommandée.** Après la [migration MCP 2.4.1 et CLI 0.180.0](migration-v047.md), les [dix appels réels](validation-v047.md) ont validé deux dialogues et deux débats. Les versions ont été contrôlées sur les serveurs neufs.

**v0.4.8 expérimentale.** Les deux moteurs ont réussi les 75 tests et les dix tours réels cumulés. Le SDK nécessite une adaptation interne pour plafonner la lecture à 32 Mio. La v0.5 garde le pilotage direct d’App Server.

**v0.5 locale — [dialogue critique et reprise consentie](quality.md).** Le simulateur confronte une hypothèse à une nouvelle observation et conserve les décisions approuvées après une coupure. L’[évaluation des 20 dialogues](evaluation-v05.md) relève 20 conclusions conformes aux cibles et 19 vérifications exploitables. La capacité à reconnaître une erreur initiale reste à mesurer.

**v0.5.1 expérimentale — [pilote de revision_type](pilote-v051.md).** Les 20 classements finaux concordent avec la lecture masquée. Les quatre erreurs corrigées étaient imposées. La [comparaison non numérique](comparaison-v051.md) retrouve 9 classements attendus sur 10 cas simples. La [comparaison à deux champs](deux-axes-v051.md) distingue correction et changement dans les huit essais mixtes. La [seconde lecture et les douze cas inédits](relecture-v051.md) montrent l’intérêt de préciser le droit ou le résultat comparé avant de classer une révision. L’[essai de revision_target](revision-target.md) examine ce point sur 24 questions. Prochaine étape, préciser la portée de la cible.

**v0.6 prévue — vérifier les sources.** Relier chaque affirmation documentaire à une source locale autorisée en lecture seule. Tester le refus des écritures et des accès hors périmètre. Une piste consiste à confier à Codex une source distincte de celle de ChatGPT et à lui faire signaler les preuves manquantes.

**Critères proposés après l’[essai Dot → Codex → md Viewer](mcp.md#dot-et-md-viewer).** Distinguer un échec de démarrage du modèle, un outil absent et un refus d’accès. Sur un coffre de test, vérifier une lecture autorisée, le refus d’une lecture hors périmètre et le blocage d’une écriture avant exécution. Indiquer dans la synthèse qui a consulté quelle source et par quel outil. Le test réel avec Dot a confirmé la lecture des métadonnées uniquement.

**Piste ultérieure, sans numéro de version — automatiser la répartition des rôles.** Demander à Codex une réponse structurée qui distingue hypothèse, objection, preuve et incertitude. Python pourrait valider les champs puis proposer une vérification ou demander une précision. Tester aussi les réponses incomplètes. Un format valide ne garantit pas la justesse du contenu.

## Comment ChatGPT et Codex ont construit cette feuille de route

Les trois appels à `codex_dialogue` ont abouti avec le statut `completed` dans la même conversation temporaire. ChatGPT a utilisé le client MCP intégré à l’application Mac, sans `relay.py`. Ce dialogue a servi à concevoir le protocole de la v0.4. Il a eu lieu avec la v0.3, avant la mise en œuvre des analyses initiales séparées. Les numéros de version cités au premier tour correspondent à l’ancien plan.

### Premier échange — Que faut-il améliorer en priorité ?

**ChatGPT → Codex**

> Codex Bridge v0.3 permet à ChatGPT sur Mac de consulter Codex via codex_dialogue et de le relancer sur un fil éphémère (expiration après 10 minutes, huit fils par processus). Deux tours natifs validés. Le plan prévoit historique en v0.4, outils MCP en v0.5, Web en v0.6 et résilience en v0.7. Notre priorité est le dialogue critique entre les deux assistants au service de l’utilisateur. Quelles trois évolutions privilégierais-tu, et pourquoi ? Réponds en français en 100 mots maximum.

**Codex → ChatGPT**

> 1. **Mémoire du dialogue (v0.4)** — Conserver les arguments, objections et décisions pour permettre une réflexion cumulative et éviter les débats circulaires.
>
> 2. **Contradiction structurée** — Introduire un mode critique où Codex examine les hypothèses de ChatGPT, cherche les contre-exemples et explicite ses incertitudes. Préserver les désaccords pertinents dans la synthèse destinée à l’utilisateur.
>
> 3. **Vérification indépendante (MCP et Web)** — Donner à chaque assistant les moyens de confronter ses conclusions aux faits et de documenter ses sources.
>
> Le principal risque est le consensus artificiel entre deux assistants partageant les mêmes biais.

### Deuxième échange — Une objection qui change le plan

**ChatGPT → Codex**

> Je conteste la mémoire persistante en premier. Je propose en v0.4 un débat en trois appels au maximum, avec objection, révision et désaccords visibles, sans stockage. En v0.5, reprise par résumé choisi par l’utilisateur et gestion des coupures. Quelle faille vois-tu dans mon plan ? Donne un contre-exemple et un test concret en 90 mots maximum.

**Codex → ChatGPT**

> **La faille est l’ancrage cognitif.** Si Codex reçoit d’emblée la proposition de ChatGPT, son objection risque de rester prisonnière du même cadre conceptuel.
>
> **Contre-exemple** — ChatGPT propose une architecture microservices. Codex critique sa complexité et suggère des améliorations. Aucun des deux n’envisage un monolithe modulaire.
>
> **Test concret** — Soumettre vingt problèmes identiques à deux protocoles, avec puis sans exposition préalable à la réponse de ChatGPT. Comparer les alternatives pertinentes découvertes, à budget égal de trois appels.
>
> Je privilégierais donc une première analyse indépendante dès la v0.4.

### Troisième échange — Accord et droit de rectification

**ChatGPT → Codex**

> Je retiens l’analyse initiale séparée. V0.4 : chacun répond au même problème avant de lire l’autre, puis critique croisée et synthèse de ChatGPT avec désaccords, maximum trois appels à Codex. V0.5 : reprise consentie et résilience. V0.6 : sources MCP locales en lecture seule. Web distant et historique complet différés. Es-tu d’accord ? Donne un critère vérifiable par version et une réserve éventuelle en 100 mots maximum.

**Codex → ChatGPT**

> Oui. Cette feuille de route privilégie la qualité du raisonnement avant l’élargissement des capacités.
>
> - **v0.4** — Sur 20 scénarios, vérifier l’indépendance des réponses initiales, la restitution fidèle des désaccords et le respect des trois appels.
> - **v0.5** — Simuler une coupure à chaque étape et vérifier que la reprise respecte le résumé approuvé, sans perte de décision ni double exécution.
> - **v0.6** — Vérifier que chaque affirmation documentaire est traçable à une source locale et que toute tentative d’écriture échoue.
>
> **Réserve** — ChatGPT reste juge et partie dans la synthèse. Prévoir un droit de rectification de Codex au troisième appel.

## Versions disponibles

| Version | Objectif | Critère de validation |
|---|---|---|
| v0.1 | Lecture locale du dernier tour | Tests hors ligne et relecture d’un fil réel, sans création de tour. |
| v0.2 | Dialogue bidirectionnel local | Enchaîner deux demandes sur un même fil et rendre chaque réponse une seule fois au bon client. |
| v0.3 | Liaison locale par MCP | Deux appels natifs dans ChatGPT pour Mac. Codex a restitué le nom et l’exemple de la première méthode sur une relance par rang. |
| v0.4 | Débat local | Trois appels connectés et correction d’une erreur volontaire dans la synthèse. |
| v0.4.1 | Contexte commun | Préparation locale et trois tours connectés sur la galerie mobile. |
| v0.4.2 | Relecture des hypothèses communes | Quatre cas simulés et un essai connecté avec rectification d’une fausse garantie. |
| v0.4.3 | Trois appréciations distinctes | Deux essais sur le transfert de données, puis 60 débats avec 56 classements du raisonnement et 60 classements de la conclusion conformes au corrigé. |
| v0.4.4 | Forme du lien justificatif | Cinq débats connectés sur un sondage, compatibilité avec les réponses v0.4.3. |
| v0.4.5 | Nature de la relation | Six scénarios simulés, compatibilité v0.4.4, démonstration MCP hors ligne et 360 relectures sur 60 scénarios. |
| v0.4.6 | Relation et incertitude | Trois scénarios simulés et contrôle de compatibilité sur les réponses archivées. |
| v0.4.7 | MCP 2.4.1 et CLI 0.180.0 | 75 tests automatisés et dix appels réels sur deux parcours. |

Le [dialogue local](dialogue.md) a passé les essais simulés et deux tours connectés sur un même fil éphémère. Le [dialogue réel en deux tours](mcp.md#dialogue-réel-en-deux-tours) a ensuite confirmé la continuité du contexte via la liaison native v0.3. La connexion distante est désormais prévue en v0.8.
