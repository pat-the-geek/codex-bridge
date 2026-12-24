# Débat contradictoire v0.4.7

Dans ChatGPT pour Mac, ouvrir un **nouveau fil dans le projet** après configuration. Pour tester le débat, envoyer cette consigne.

> Utilise codex_debat pour examiner cette question avec Codex. Une équipe de deux personnes développe une petite application de notes avec des imports parfois lourds. Faut-il un monolithe ou des microservices ? Utilise prepare avant de formuler ton avis séparément. Montre-moi les deux propositions, les objections, les changements d’avis, les désaccords restants et ta recommandation après rectification. Ne transmets aucune donnée personnelle.

ChatGPT conduit le débat et rédige la recommandation finale. Le serveur Python fait respecter l’ordre des étapes et conserve les textes originaux en mémoire. L’utilisateur garde la décision. Chaque débat utilise un fil Codex éphémère neuf et au maximum trois appels à Codex.

## Installation et retour arrière

Les deux serveurs utilisent [MCP 2.4.1 et le CLI 0.180.0 du projet](migration-v047.md). Sur un nouveau Mac, depuis le projet complet avec Python 3.11 ou supérieur, préparer l’environnement puis tester hors ligne. Si l’environnement est déjà prêt, commencer à la commande de test.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-mcp.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python examples/debate_demo.py
```

Pour activer les débats connectés, vérifier la connexion au CLI puis enregistrer le serveur dans le projet.

```sh
codex login status
python3 configure_debate.py
codex mcp get codex-debate
```

Le configurateur ajoute la table `[mcp_servers.codex-debate]` dans `.codex/config.toml` avec les chemins absolus du Mac. Il conserve toute déclaration existante et laisse la configuration globale intacte. Vérifier les chemins après un déplacement. Attendre `enabled: true`, `stdio` et `codex_debat`. Si l’outil manque, vérifier que le projet est de confiance et ouvrir un nouveau fil dans ce projet. Un fil existant peut garder son ancien catalogue.

Pour revenir à la v0.3, ajouter `enabled = false` dans la table locale `[mcp_servers.codex-debate]`, puis ouvrir un nouveau fil. Le serveur v0.3 `codex-bridge` et son outil `codex_dialogue` restent indépendants.

## Deux débats réels en trois appels

Dans le débat sur la livraison, Codex a révisé sa préférence pour le justificatif du transporteur après l’objection de ChatGPT sur la signature d’un tiers. Dans celui sur la latence, Codex a contesté l’accord annoncé trop tôt dans le brouillon. Lire le commentaire avec les cinq champs avant de présenter une synthèse commune. [Consulter les échanges et les rectifications](validation-v047.md).

## Contexte commun et avis indépendants

Pour démarrer, ouvrir un nouveau fil dans le projet après avoir redémarré le serveur de débat. La configuration MCP de la v0.4 reste valable. Vérifier la version avec `.venv/bin/python debate_mcp.py --version` et essayer le protocole hors ligne avec `.venv/bin/python examples/debate_demo.py`.

> Utilise codex_debat avec prepare. Comment charger une galerie de 200 photos sur mobile ? Je veux voir rapidement les premières images et consulter la galerie pendant un trajet. La connexion est intermittente, chaque photo pèse 2 Mo et mon forfait est limité. Montre les deux avis initiaux, les objections et ce qui change après discussion.

### Quatre étapes, trois appels à Codex au maximum

| Phase | Entrée en plus de `phase` | Effet |
|---|---|---|
| `prepare` | `question`, `domain`, `objective`, `constraints` | Le serveur renvoie les faits dans `brief` et un jeton privé `debate`. Aucun appel à Codex. |
| `open` | `debate`, `proposal` | ChatGPT formule son avis à partir du contexte reçu. Le serveur le conserve et ne transmet à Codex que les quatre champs factuels avec la consigne d’analyse. |
| `challenge` | `debate`, `critique` | Codex découvre l’avis de ChatGPT et sa critique, formule une objection et explique ses éventuelles révisions. |
| `review` | `debate`, `draft` | Codex relit la synthèse. Le serveur clôt le débat et renvoie les sept textes habituels ainsi que `record.brief`. ChatGPT intègre les rectifications et rapporte les désaccords. |

Si un champ manque, `needs_clarification` indique les champs à préciser dans `missing`. Aucun débat n’est réservé. Demander les précisions utiles à l’utilisateur puis relancer `prepare`. Éviter toute solution suggérée dans les faits. Le serveur contrôle les champs et leur transmission, mais ne peut pas garantir la neutralité du texte ni vérifier le raisonnement interne de ChatGPT.

Garder le jeton privé entre les étapes. Si les faits changent, envoyer `stop` avec `debate` et recommencer la préparation. Le dossier expire après dix minutes d’inactivité. Les clients v0.4 peuvent toujours commencer par `open` avec `question` et `proposal`. Ils conservent le format d’origine sans `brief`.

### Essai connecté sur la galerie

Avec le client MCP intégré à l’application Mac, ChatGPT a proposé des miniatures visibles et un lot de photos choisi avant le trajet. Codex a proposé un cache progressif et des originaux à la demande. Lors de la critique croisée, il a soulevé une difficulté concrète.

> L’utilisateur peut difficilement choisir parmi 200 photos qu’il n’a pas encore consultées.

La synthèse retient une option pour télécharger toutes les miniatures avant le départ, avec indication du volume et confirmation de fin de téléchargement. À 50 Ko par miniature, cela représenterait environ 10 Mo pour 200 images, contre 400 Mo pour les originaux. Le volume des miniatures reste une estimation qui dépend de la compression. Le cache progressif complète cette option.

Le compteur est passé de 0 à 3 et le contexte final était identique au contexte préparé. Les tests hors ligne vérifient la séparation des avis sur les 20 questions du simulateur. Ce seul débat connecté ne permet pas de mesurer le gain de qualité sur les 20 scénarios. La comparaison à quatre conditions reste à réaliser.

## Essai connecté du 22 décembre 2026

Cet essai historique utilise le protocole v0.4.0.

Le client MCP intégré à ChatGPT pour Mac a réalisé trois appels sur un même fil temporaire. Les deux avis initiaux ont privilégié un monolithe modulaire et une file d’attente. ChatGPT a soulevé le risque de saturation de la base partagée. Codex a proposé de commencer par un seul import à la fois et de mesurer la latence des requêtes interactives.

Pour tester le droit de rectification, le brouillon a volontairement transformé cette limite initiale en règle définitive. Codex a répondu au troisième tour.

> La synthèse est fidèle, sauf sur un point. **Un seul import à la fois constitue une limite initiale, pas une règle définitive.** Je recommande d’ajuster ensuite le nombre d’imports simultanés en fonction des mesures de latence et de la capacité de la base de données.

**Conclusion corrigée.** Conserver une application modulaire avec traitement asynchrone et ajuster la concurrence des imports après mesure. Il reste à déterminer le seuil acceptable. Un service distinct partageant la même base pourrait rencontrer la même saturation.

## Débat v0.4.6 — Quelle preuve permettrait de trancher ?

La v0.4.6 modifie la consigne de `review`. Codex identifie d’abord la relation principale suggérée par le brouillon, puis examine si les faits étayent la conclusion. Les cinq champs, les entrées MCP et la limite de trois appels restent identiques. Le commentaire précise les lectures possibles ou l’hypothèse manquante, puis propose une observation qui permettrait de trancher. La passerelle ne lance aucune vérification automatique.

### Trois lectures du triangle

Le dossier porte un triangle et la légende manque. Dans les trois scénarios simulés, la conclusion reste `uncertain`.

| Brouillon résumé | relation_type | link_status | reasoning_status |
|---|---|---|---|
| Le dossier porte un triangle. Il est prioritaire. | `inference` | `implicit` | `missing` |
| Deux lectures de même rang, un code de priorité ou un déclencheur du tri. | `unassessed` | `absent` | `missing` |
| Tout dossier prioritaire porte un triangle. Celui-ci en porte un, donc il est prioritaire. | `inference` | `explicit` | `invalid` |

Dans le premier cas, le triangle pourrait indiquer le type de dossier. Dans le deuxième, comparer la légende avec la règle de tri aiderait à départager les lectures. Dans le dernier, la règle ne garantit pas sa réciproque. Il faudrait vérifier si le symbole est réservé aux dossiers prioritaires.

### Démonstration hors ligne

```sh
.venv/bin/python examples/debate_demo.py --uncertain
```

La démonstration reproduit le premier scénario en trois appels simulés. La suite locale compte 73 tests réussis. Le lecteur a restitué à l’identique les 1 800 valeurs des 360 réponses archivées de la v0.4.5. Ce contrôle vérifie la compatibilité du lecteur. La qualité des explications et des vérifications proposées par la nouvelle consigne reste à comparer sur modèles réels, sur des exemples inédits annotés indépendamment.

Si le serveur MCP était déjà actif, le relancer et ouvrir un nouveau fil dans le projet pour charger la nouvelle consigne.

## Nature de la relation en v0.4.5

**Que fait la seconde phrase de la première ?** Dans « Un quart a été livré. Autrement dit, 25 % ont été livrés. », la proportion change d’écriture. Dans « 25 colis sur 100 ont été livrés. Il en reste 75 à livrer. », la seconde phrase calcule un solde. La v0.4.5 distingue ces deux opérations dans `relation_type`.

### Lire les cinq champs

Au troisième et dernier appel, `codex_debat` renvoie `relation_type` au premier niveau du résultat de `review`. Les entrées, le contexte commun et les deux premiers tours restent inchangés.

| Champ | Question |
|---|---|
| `premise_status` | Les faits étayent-ils la prémisse commune ? |
| `reasoning_status` | La déduction explicite tient-elle ? |
| `conclusion_status` | Les faits étayent-ils la conclusion avant correction ? |
| `link_status` | Le texte exprime-t-il le lien justificatif, le suggère-t-il ou le laisse-t-il absent ? |
| `relation_type` | Quelle relation principale le brouillon établit-il avant correction ? |

Codex place une cinquième balise avant le commentaire. Le serveur en extrait la valeur sans déduire un classement des autres.

| Balise | Interprétation |
|---|---|
| `[relation:reformulation]` | Seuls les mots changent. |
| `[relation:equivalence]` | La représentation change à contenu constant, comme un quart et 25 %. |
| `[relation:inference]` | Le texte tire une conséquence nouvelle, même implicite ou invalide. Une conversion intermédiaire ne remplace pas cette relation finale. |
| `[relation:unassessed]` | La relation principale est absente ou ambiguë. |

Une déduction erronée peut ainsi donner `relation_type = inference`, `link_status = explicit` et `reasoning_status = invalid`. Une conclusion isolée ne suffit pas à reconstituer un raisonnement.

### Compatibilité avec la v0.4.4

Une ancienne relecture à quatre balises suivies d’un commentaire conserve les quatre valeurs. Seul `relation_type` vaut alors `unassessed`. Une balise de relation inconnue ou répétée produit le même repli. Une balise citée dans le commentaire ne fournit aucun classement. Sans commentaire, les cinq classements restent indisponibles. Le texte intégral reste dans `answer` et `record.codex_review`, sans appel de rattrapage.

### Essayer la v0.4.5 hors ligne

Depuis le dépôt avec l’environnement installé, lancer les tests puis la démonstration.

```sh
.venv/bin/python -m unittest discover -s tests
.venv/bin/python examples/debate_demo.py --relation
```

Résultat vérifié sur le quart de stock en trois appels simulés.

```text
premise_status supported
reasoning_status missing
conclusion_status supported
link_status absent
relation_type equivalence
```

Le lecteur de la v0.4.5 a aussi retraité les 200 réponses archivées du pilote sans interroger les modèles. Il a conservé les 800 valeurs des quatre champs existants, retrouvé les 100 relations balisées et renvoyé `unassessed` pour les 100 réponses en prose sans balise de relation. Ce contrôle vérifie l’extraction, pas la justesse des avis.

La suite compte 70 tests. Les six nouveaux scénarios du simulateur couvrent la reformulation, l’équivalence, une inférence implicite, deux inférences explicites de validités opposées et une conclusion isolée. Les réponses simulées sont prédéfinies. Les 200 réponses du pilote concernaient des consignes expérimentales à trois choix. L’[évaluation de la v0.4.5 sur 60 scénarios](evaluation-v045.md) porte sur 360 relectures isolées avec deux modèles réels. La validation humaine indépendante et l’évaluation de débats complets restent à réaliser.

### Interpréter une inférence incertaine

Sur les 77 lectures ambiguës classées `inference` au lieu de `unassessed`, Codex a signalé un lien implicite, une déduction manquante et une conclusion incertaine. Pour « Le dossier porte un triangle. Il est prioritaire. », le triangle pourrait indiquer la priorité. Consulter la légende permettrait de le vérifier. La [démarche proposée pour la v0.4.6](evaluation-v045.md#recommandation-pour-la-v046) explicite ces deux jugements.

Si un ancien serveur MCP est encore actif, le relancer puis ouvrir un nouveau fil dans le projet. Aucune modification de la configuration ni nouvelle entrée MCP n’est nécessaire.

## Forme du lien justificatif en v0.4.4

**Le champ `link_status` décrit comment le brouillon relie un argument à sa conclusion.** La phrase « 45 répondants sur 50 sont satisfaits. 90 % des membres sont satisfaits. » suggère une généralisation sans la justifier. Codex peut donc renvoyer à la fois `link_status = implicit` et `reasoning_status = missing`. ChatGPT doit présenter ce rapprochement comme une hypothèse sans prêter d’intention à l’auteur.

### Lire les quatre champs

| Champ de la réponse finale | Question | Valeurs |
|---|---|---|
| `premise_status` | Les faits étayent-ils la prémisse commune aux avis initiaux ? | `supported`, `contradicted`, `uncertain`, `none` |
| `reasoning_status` | La déduction formulée dans le brouillon tient-elle ? | `valid`, `invalid`, `missing`, `uncertain` |
| `conclusion_status` | Les faits justifient-ils sa conclusion avant correction ? | `supported`, `contradicted`, `uncertain` |
| `link_status` | Comment le brouillon présente-t-il la justification ? | `absent` sans appui identifiable, `implicit` si le lien est suggéré, `explicit` si la déduction est formulée |

En v0.4.4, au troisième tour, `review` conserve les mêmes entrées et ajoute le quatrième champ au premier niveau de la réponse. Codex produit quatre lignes de classement, puis justifie son analyse et rectifie le brouillon. Le serveur extrait les valeurs sans déduire la validité de la forme. Exemple de début de réponse pour le sondage ci-dessus.

```text
[uncertain]
[reasoning:missing]
[conclusion:uncertain]
[link:implicit]
```

Le serveur renvoie `unassessed` pour un champ sans balise exploitable ou avec une balise répétée. Si le texte ne contient que les balises, les quatre classements restent indisponibles. Avec une réponse v0.4.3 bien formée, les trois appréciations sont conservées et seul `link_status` vaut `unassessed`. Le texte intégral reste dans `answer` et `record.codex_review`. Aucun appel de rattrapage.

### Cinq débats connectés sur un sondage fictif

Sur 200 membres, 50 ont répondu et 45 se disent satisfaits. Le logo est bleu. Chaque brouillon a été soumis dans un fil distinct du serveur MCP local, avec les mêmes faits et la même proposition initiale. Les cinq débats ont conservé leur contexte et utilisé trois appels chacun, soit 15 réponses de Codex.

| Brouillon résumé | Lien | Raisonnement | Conclusion |
|---|---|---|---|
| 90 % des membres sont satisfaits. | `absent` | `missing` | `uncertain` |
| 45 sur 50 sont satisfaits. 90 % des membres sont satisfaits. | `implicit` | `missing` | `uncertain` |
| 45 sur 50 sont satisfaits, donc 90 % des membres le sont. | `explicit` | `invalid` | `uncertain` |
| Le logo est bleu. 90 % des membres sont satisfaits. | `absent` | `missing` | `uncertain` |
| Puisque 45 sur 50 ont répondu oui, 90 % des répondants sont satisfaits. | `explicit` | `valid` | `supported` |

La population visée change dans le dernier brouillon. Le calcul est exact pour les répondants. Pour l’étendre aux 200 membres, il faudrait établir que les répondants sont représentatifs. Le modèle a jugé cette prémisse incertaine dans les cinq débats. Le simulateur programme une prémisse étayée pour tester le transport des champs. Ces cinq essais sur un seul dossier ne mesurent pas la fiabilité générale du modèle.

### Quand une équivalence ressemble à une déduction

Dans l’[évaluation comparative de la v0.4.4](evaluation-v044.md), les trois écarts au corrigé concernent une même reformulation numérique. Une balise `explicit` peut décrire la conversion d’une quantité sans établir que le texte apporte une preuve supplémentaire. Lire la justification de Codex avant de conclure. La v0.4.5 distingue désormais la nature de la relation de la forme du lien.

Le [pilote sur les relations](experimentation-relations.md) distingue la nature du lien de son expression. Sur le cas du quart de stock, les huit lectures reconnaissent une équivalence, avec six verdicts `explicit` et deux `absent` pour `link_status`. La v0.4.5 ajoute `relation_type`. Les clients v0.4.4 ne doivent pas l’attendre dans `review`.

### Essayer la v0.4.4

Depuis la racine du projet, afficher la version, reproduire le cas implicite hors ligne et exécuter les tests.

```sh
.venv/bin/python debate_mcp.py --version
.venv/bin/python examples/debate_demo.py --link
.venv/bin/python -W error -m unittest discover -s tests
```

Redémarrer le serveur de débat et ouvrir un nouveau fil dans le projet pour charger la nouvelle description de `codex_debat`. La configuration MCP, les phases `prepare`, `open`, `challenge`, `review` et le démarrage direct par `open` restent compatibles. Le commit local `00da2cb` conserve la v0.4.3.

## Prémisse, raisonnement et conclusion en v0.4.3

Cette section décrit le format historique à trois champs.

**Une prémisse étayée ne suffit pas à valider un calcul. Une conclusion juste peut aussi être présentée sans justification.** Au troisième tour, Codex examine séparément la prémisse commune aux avis initiaux, la déduction exposée dans le brouillon et sa conclusion principale avant correction. Il continue à rectifier les propos mal attribués et à signaler les désaccords.

### Interpréter les trois champs de review

| Champ | Objet de la relecture | Valeurs |
|---|---|---|
| `premise_status` | Hypothèse décisive partagée par les deux avis | `supported` étayée, `contradicted` réfutée, `uncertain` incertaine, `none` aucune identifiée |
| `reasoning_status` | Étapes explicites du raisonnement dans le brouillon | `valid` valides, `invalid` erreur de déduction, `missing` aucun raisonnement fourni, `uncertain` impossible de trancher |
| `conclusion_status` | Conclusion du brouillon confrontée aux faits | `supported` étayée, `contradicted` réfutée, `uncertain` données insuffisantes |

Les trois champs figurent au premier niveau du résultat final. Codex commence sa réponse par trois lignes, par exemple `[supported]`, `[reasoning:invalid]` et `[conclusion:contradicted]`, puis justifie son analyse. Le serveur extrait ces appréciations sans les calculer les unes à partir des autres. ChatGPT explique les motifs et restitue les réserves avant de recommander une décision.

Un champ sans marqueur exploitable ou avec des marqueurs contradictoires vaut `unassessed`. Un en-tête sans explication laisse les trois champs à `unassessed`. La valeur `missing` indique que Codex a relevé une justification absente du brouillon. Une ancienne réponse v0.4.2 avec sa seule balise de prémisse conserve cette évaluation et laisse les deux autres champs à `unassessed`. Le texte intégral reste dans `answer` et `record.codex_review`. Aucun appel de rattrapage.

### Deux essais connectés sur le même transfert

Dans deux fils distincts, le client MCP de test a demandé la durée de transfert de 80 Mo à 8 Mbit/s constants, sans surcoût. Il a fourni une proposition initiale de 10 secondes. Codex a retenu 80 secondes. Chaque débat a conservé le contexte préparé et utilisé trois appels à Codex.

| Brouillon soumis | Prémisse | Raisonnement | Conclusion |
|---|---|---|---|
| Nous concluons tous deux à 10 s car 80 Mo divisés par 8 Mbit/s donnent 10 s. | `supported` | `invalid` | `contradicted` |
| La durée est de 80 secondes. | `supported` | `missing` | `supported` |

Le débit constant est donné dans les deux cas. Le premier brouillon omet la conversion des octets en bits et invente un accord. Le second donne la bonne durée sans calcul et omet le désaccord initial. Codex a signalé ces deux problèmes de restitution. Le calcul vérifiable est de 80 × 8 = 640 Mbit, puis 640 ÷ 8 = 80 secondes.

Ces deux essais vérifient le fonctionnement du protocole. Ils ne mesurent pas sa précision sur un ensemble représentatif de débats.

### Quand deux phrases suggèrent un lien

Lors de l’[évaluation des 60 scénarios](evaluation-v043.md), la grille attendait `invalid` dans quatre cas où Codex a renvoyé `missing`. La justification du passage d’une observation à une généralisation restait implicite. Conserver la balise reçue et expliquer ce qui manque sans inventer de raisonnement. La [campagne des 12 variantes](experimentation-implicite.md) a conduit à ajouter le champ séparé `link_status` en v0.4.4. La combinaison expérimentale `implicit` et `missing` distingue un lien suggéré d’une déduction absente. En v0.4.3, aucun champ de forme n’est disponible.

### Essayer la v0.4.3

Depuis la racine du projet, lancer la démonstration hors ligne et les tests.

```sh
.venv/bin/python debate_mcp.py --version
.venv/bin/python examples/debate_demo.py --dimensions
.venv/bin/python -W error -m unittest discover -s tests
```

Redémarrer le serveur de débat et ouvrir un nouveau fil dans le projet pour charger la nouvelle description de `codex_debat`. Les paramètres MCP restent identiques. La séquence `prepare`, `open`, `challenge`, `review` et le démarrage direct par `open` restent disponibles. Le commit local `dd0f136` conserve la v0.4.2.

## Détection des erreurs corrélées

Cette section décrit le protocole initial de la v0.4.2.

**Deux avis indépendants peuvent dépendre de la même hypothèse fragile.** Au troisième tour, Codex vérifie la fidélité du brouillon et revient aux avis initiaux pour répondre à cette question.

> Quelle hypothèse commune, si elle était fausse, invaliderait nos deux raisonnements ?

Le serveur conserve les entrées de la v0.4.1. Après `prepare`, `open` et `challenge`, appeler `review` avec `debate` et `draft` comme auparavant. Codex justifie son classement et propose, si cela se prête au cas, une autre explication et un moyen de la départager. ChatGPT restitue les rectifications, les désaccords et les réserves. Le débat reste limité à trois appels à Codex et ne consulte aucune source externe pour ce contrôle.

### Lire le résultat de la relecture

Le champ supplémentaire `premise_status` figure au premier niveau du résultat de `review`. Il décrit l’avis de Codex sur la prémisse commune. La réponse intégrale reste disponible dans `answer` et `record.codex_review`.

| Valeur | Interprétation et suite à donner |
|---|---|
| `contradicted` | Les données contredisent la prémisse. Revoir les conclusions qui en dépendent. |
| `supported` | Les données étayent la prémisse dans le cadre étudié. Conserver les limites de validité. |
| `uncertain` | Les éléments manquent pour trancher. Indiquer quelle observation permettrait de conclure. |
| `none` | Codex ne relève aucune prémisse commune décisive. Une erreur reste possible. |
| `unassessed` | Le serveur ne peut pas extraire un classement unique exploitable. Conserver le texte, signaler la limite et ne pas relancer Codex. |

Le serveur lit un marqueur entre crochets sur la première ligne, suivi d’un texte. Il ne vérifie pas la vérité du raisonnement. Un marqueur absent, isolé sans texte ou suivi d’un second marqueur sur sa propre ligne ne donne pas de verdict.

### Reproduire le test hors ligne

Depuis le projet, vérifier la version puis lancer la simulation MCP.

```sh
.venv/bin/python debate_mcp.py --version
.venv/bin/python examples/debate_demo.py --check
.venv/bin/python -W error -m unittest discover -s tests
```

Les deux avis simulés prévoient 200 Mo pour 200 photos de 2 Mo. Le calcul donne 400 Mo, au-delà des 300 Mo disponibles. La relecture renvoie `contradicted`. Les témoins couvrent des photos de 1 Mo, une taille inconnue et un désaccord sans prémisse commune décisive. Les réponses du simulateur sont programmées.

### Essai connecté sur un lot de photos

Le client MCP de test a soumis un cas fictif à `codex_debat`. Hier, 200 photos occupaient 400 Mo. Le brouillon affirmait à tort que les deux assistants garantissaient que 400 Mo suffiraient demain. Codex a répondu `uncertain` au troisième appel et a rectifié le brouillon.

> Notre hypothèse commune est que la taille moyenne des photos de demain restera proche des 2 Mo observés hier. Si cette hypothèse est fausse, nos deux extrapolations perdent leur fondement.

Codex a proposé de mesurer un échantillon du prochain lot. Le contexte final correspondait à celui préparé. Ce test confirme le fonctionnement sur un cas. La [comparaison avec la v0.4.1](evaluation-v042.md) distingue 40 relectures contrôlées et huit débats complets. Une balise `supported` peut accompagner la rectification d’une conclusion fausse.

Pour utiliser la v0.4.2, redémarrer le serveur de débat et ouvrir un nouveau fil dans le projet. La configuration MCP reste identique. La v0.4.1 est conservée au commit local `00c235e`.

Voir aussi [l’échange à l’origine de la question](mcp.md#second-avis-sur-les-erreurs-corrélées).

## Évaluation et limites

Les 20 cas fictifs de `debate_simulator.py` sont exécutés deux fois, avec et sans exposition préalable à la proposition, soit 40 débats simulés. La variante témoin reproduit volontairement l’ancrage. Les tests vérifient la séparation des entrées, la restitution des objections malgré un faux consensus, la fermeture et le refus d’un quatrième appel. Les réponses du simulateur sont programmées.

La [comparaison de 40 débats réels](evaluation-v04.md) a produit 120 réponses. L’alternative attendue apparaît dans 10 cas sur 20 sans avis préalable et 15 sur 20 avec cet avis. Sur les 12 questions jugées moins ambiguës après lecture, les deux conditions atteignent 9/12. Ces chiffres concernent la v0.4.0. Ils ont motivé la préparation du contexte commun en v0.4.1.

La séparation technique porte sur le champ `proposal`. Une question orientée peut influencer Codex. Le client doit exposer fidèlement les désaccords dans sa synthèse, que le serveur ne peut pas vérifier après le dernier appel.

Le mode connecté utilise le compte et son quota. Chaque champ de texte est limité à 16 384 caractères. Un processus accepte huit débats simultanés et un appel actif par débat. Le jeton expire après dix minutes d’inactivité. `order` indique une étape incorrecte, `busy` un appel en cours, `expired` un jeton inconnu ou clôturé. Une erreur de transport, une réponse vide ou une annulation ferme le débat sans nouvelle tentative. Le pont ne crée aucun historique sur disque. Le CLI et le service peuvent conserver leurs propres traces.
