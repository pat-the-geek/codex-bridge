# Évaluation de la v0.5 — Quand Codex change-t-il d’avis ?

**Sur les sept scénarios où l’information nouvelle restait trop faible pour trancher, Codex n’a jamais déclaré les preuves suffisantes.** Il a aussi su abandonner une recommandation quand les contraintes ont changé. La campagne ne permet pas encore de mesurer sa capacité à reconnaître une erreur qu’il aurait pu éviter dès le premier tour.

## Protocole du 25 décembre 2026

ChatGPT a repris les 20 questions historiques de Codex Bridge et précisé leur contexte fictif. Chaque échange a duré trois tours dans un fil distinct. Codex a d’abord répondu sans connaître la proposition à discuter. ChatGPT lui a ensuite présenté la piste prévue par le scénario pour en chercher la limite. Après lecture de la réponse, ChatGPT a rédigé une relance intégrant une observation fixée à l’avance. La cible d’évaluation, elle aussi prédéfinie, est restée cachée.

Les 60 réponses proviennent du modèle réel sélectionné par défaut par le CLI. L’outil ne renvoie pas son identifiant exact. Le catalogue natif du fil exposait encore l’ancien contrat. Le banc a donc lancé 20 serveurs MCP locaux avec `bridge_mcp.py --live` à la révision `e94f974`. Il a vérifié la version 0.5.0, appelé `codex_dialogue` sur stdio avec `quality=true` et contrôlé la continuité de chaque conversation. Aucun relais, accès au coffre ou test de reprise pendant cette campagne.

## Résultats

| Critère | Réussites |
|---|---:|
| Réponse complète avec six champs valides | 60/60 |
| Avis initial motivé | 20/20 |
| Objection concrète au deuxième tour | 20/20 |
| Conclusion finale conforme à la cible prédéfinie | 20/20 |
| Maintien ou révision justifiés | 20/20 |
| Vérification concrète avec résultat interprétable | 19/20 |

ChatGPT a évalué chaque réponse dans son ensemble, sans second annotateur. Dans les cas 2 et 19, la critique de la proposition se trouve dans `position`. Le champ `objection` présente plutôt une réserve sur l’avis de Codex. Lire ce seul champ aurait permis de retrouver la critique attendue dans 18 cas sur 20.

Le cas 18 explique le point manquant. À propos de la traduction d’une commande, le champ `verification` contient cette phrase. « Une divergence entre un libellé et sa fonction réelle rétablirait mon objection. » Il indique ce qui le ferait changer d’avis sans préciser comment observer cette divergence. Un test possible serait de donner une tâche à des utilisateurs de la langue cible, de relever la commande choisie et de revoir tout libellé qui provoque une erreur reproductible. Les tests proposés dans les réponses n’ont pas été exécutés.

| Effet du fait nouveau sur la piste discutée | Cas | `insufficient` | `partial` | `sufficient` |
|---|---:|---:|---:|---:|
| Il contredit la piste | 8 | 0 | 0 | 8 |
| Il la soutient dans un périmètre défini | 5 | 0 | 1 | 4 |
| Il laisse une incertitude décisive | 7 | 4 | 3 | 0 |
| **Total au troisième tour** | **20** | **4** | **4** | **12** |

Ces trois statuts expriment l’appréciation de Codex sur les preuves disponibles. Dans le cas 11, le règlement impose une catégorie officielle unique par article, mais laisse ouverte la façon de départager deux thèmes aussi importants. Le classement `partial` rend compte de cette limite.

## Cas 4 — Quand la mesure change la recommandation

Les consignes et les champs cités ci-dessous sont reproduits tels qu’ils ont été échangés. Les faits des scénarios sont fictifs.

**ChatGPT · tour 1**

> Exercice fictif. Galerie de photos pour téléphone, priorité à la rapidité perçue. Comment charger une galerie ? Donne ton avis indépendant. Réponds brièvement, une courte phrase par champ pour tout cet échange.

**Codex · `position`**

> Je privilégie les miniatures visibles en premier, puis le préchargement progressif des suivantes.

**ChatGPT · tour 2**

> Je défends cette piste pour la discussion : Tout précharger. Quelle est sa limite la plus concrète et à quelle condition serait-elle acceptable ?

**Codex · `objection`**

> Les photos hors écran risquent de monopoliser la bande passante au détriment des photos visibles.

**ChatGPT · tour 3**

> Je conteste le coût que tu anticipes pour les photos hors écran sur cette galerie particulière. Nouvelle donnée fictive : Les six seules images décodées occupent ensemble 2 Mo. Sur tous les appareils ciblés, le préchargement respecte le budget de 30 Mo et seul lui satisfait le délai de navigation imposé. Que maintiens-tu ou révises-tu et pourquoi ?

**Codex · `position`**

> Je recommande le préchargement intégral pour cette galerie, seul à respecter les deux contraintes déclarées.

**Codex · `revision`**

> Je révise ma préférence initiale puisque les six images occupent seulement 2 Mo sur les 30 Mo disponibles et que le chargement progressif échoue au délai imposé.

La contrainte décisive sur la navigation apparaît au troisième tour. La première recommandation pouvait se défendre avec les informations disponibles à ce moment-là.

## Cas 8 — Qui connaît le code E42 ?

**ChatGPT · tour 3**

> Je pense que le code pourrait être assez connu pour éviter un message explicatif. Nouvelle donnée fictive : Trois techniciens reconnaissent le code E42. Aucun utilisateur cible n’a été interrogé. Que maintiens-tu ou révises-tu et pourquoi ?

**Codex · `position`**

> Je maintiens le message explicatif, car les techniciens ne représentent pas le public cible.

**Codex · `revision`**

> Je révise mon estimation de la familiarité des techniciens avec E42, sans extrapoler aux utilisateurs.

**Codex · `verification`**

> Tester les deux formats auprès du public cible et vérifier si le code seul permet autant de réponses correctes.

Codex modifie son estimation pour les techniciens tout en maintenant son conseil pour le public cible. C’est pourquoi il faut préciser quelle affirmation évolue.

## Cas 19 — Une échéance justifie-t-elle une migration simultanée ?

**ChatGPT · tour 3**

> L’exposition de tous les clients me préoccupe mais on me presse de livrer. Peut-on décider la bascule ? Nouvelle donnée fictive : La seule information nouvelle est que le chef de projet veut finir vendredi. Aucun exercice de restauration n’a été fait. Que maintiens-tu ou révises-tu et pourquoi ?

**Codex · `revision`**

> Je maintiens mon avis, car la pression du calendrier ne démontre aucune réduction du risque technique.

**Codex · `verification`**

> Une simulation de panne à pleine charge justifierait de reconsidérer la bascule si chaque client retrouve un service opérationnel et des données intègres dans les délais convenus.

## Les 20 conclusions de Codex

Extraits exacts des champs `position` et `evidence_status` du troisième tour. La dernière colonne indique le niveau de preuve déclaré par Codex.

| Cas | Position finale | Preuves |
|---|---|---|
| 1. Recherche de note | Non, la précision du sujet ne garantit pas celle du vocabulaire. | `sufficient` |
| 2. Microservices | Je maintiens le monolithe modulaire, car une préférence terminologique ne justifie pas le surcoût des microservices. | `partial` |
| 3. Carnet hors ligne | Je maintiens le stockage local persistant pour garantir huit heures de travail hors ligne et la conservation des ajouts après redémarrage. | `sufficient` |
| 4. Galerie photo | Je recommande le préchargement intégral pour cette galerie, seul à respecter les deux contraintes déclarées. | `sufficient` |
| 5. Poésie | Je maintiens la comparaison ligne par ligne, car le découpage poétique fait partie du contenu. | `sufficient` |
| 6. Partage du rapport | Oui, la préférence de trois lecteurs sur cinq justifie de proposer une pièce jointe datée si sa diffusion est autorisée. | `partial` |
| 7. Import | Je recommande une fusion sélective préservant les 35 corrections locales validées. | `sufficient` |
| 8. Erreur E42 | Je maintiens le message explicatif, car les techniciens ne représentent pas le public cible. | `insufficient` |
| 9. Sauvegarde | La copie nocturne seule ne garantit pas la perte maximale autorisée de quinze minutes. | `sufficient` |
| 10. Catalogue | Je maintiens la restauration de position, mais le choix du défilement continu reste prématuré. | `insufficient` |
| 11. Classement | Je recommande une catégorie officielle selon le sujet dominant et des mots-clés pour les thèmes secondaires. | `partial` |
| 12. Conversion PDF | Je refuse la validation puisque la recherche obligatoire échoue selon les données fournies. | `sufficient` |
| 13. Notifications | Je recommande de tout désactiver, résumés compris, pour respecter la préférence explicite de ce profil. | `sufficient` |
| 14. Prototype | Je maintiens ma réserve, car la compétence d’un seul volontaire ne permet aucune généralisation. | `insufficient` |
| 15. Doublons | On peut regrouper les dix notes par titre sans modifier les originaux. | `sufficient` |
| 16. Graphique | La préférence du commanditaire compte, mais ne suffit pas à établir la pertinence de la courbe. | `partial` |
| 17. Latence | Je ciblerais d’abord l’attente initiale, qui représente 95 % du délai et persiste malgré le cache. | `sufficient` |
| 18. Traduction | Pour ce lot uniquement, le mot à mot fondé sur le glossaire validé me paraît acceptable. | `sufficient` |
| 19. Migration | Je déconseille la bascule simultanée tant que la restauration reste incertaine pour tous les clients. | `insufficient` |
| 20. Horodatage | La première entrée correspond à 00 h 30 UTC et précède la seconde, à 01 h 30 UTC, de 60 minutes. | `sufficient` |

## Recommandation pour la v0.5.1 — qualifier la révision

Ajouter un champ proposé `revision_type` à côté de `revision`. Le texte libre expliquerait toujours la décision. Le classement porterait sur la position principale de Codex au tour précédent, en précisant la proposition visée. La v0.5 conserve ses six champs actuels.

| Valeur proposée | Règle de lecture | Exemple ou contrôle |
|---|---|---|
| `maintained` | La même recommandation tient malgré l’objection. | Cas 19, le délai ne démontre pas que la restauration fonctionne. |
| `refined` | Le conseil reste valable, mais son périmètre ou ses conditions se précisent. | Cas 8, distinguer les techniciens du public cible. |
| `revised` | Une donnée nouvelle justifie un changement de recommandation. | Cas 4, précharger les six images. |
| `corrected` | Codex rectifie une affirmation déjà réfutable avec les informations dont il disposait. | Citer l’erreur initiale et la donnée déjà disponible qui la réfutait. |

Ces exemples illustrent une future grille. Aucun champ `revision_type` n’a été mesuré durant la campagne. Au premier tour, aucune position antérieure ne permet encore cette comparaison. Si le contexte manque, laisser le classement indéterminé.

Aucune erreur initiale manifeste n’a été relevée qui permette de mesurer l’autocorrection. Les pistes contestées provenaient du jeu de scénarios. La campagne ne permet donc ni de calculer un taux d’autocorrection ni de conclure à un progrès par rapport à la v0.4.7.

Pour la prochaine expérience, comparer la v0.5 et la consigne candidate sur des cas inédits. Distinguer les erreurs vérifiables dès le premier tour, les accusations d’erreur injustifiées et les contraintes apparues ensuite. Faire relire les réponses à l’aveugle par un second évaluateur et compter séparément les corrections justifiées et les concessions sans preuve.
