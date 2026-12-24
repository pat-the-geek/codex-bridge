# Validation réelle de la v0.4.7 — Quand Codex conteste le consensus

**Dix appels réels à Codex ont abouti.** Dans chaque parcours, ChatGPT a mené deux tours avec `codex_dialogue` et trois avec `codex_debat`. La phase `prepare` prépare le contexte sans appeler le modèle. Ces essais complètent les 75 tests automatisés de la migration. Les situations sont fictives, les échanges sont réels.

| Parcours | Mémoire au second tour | Débat | Ce qui a été vérifié |
|---|---|---|---|
| Outils natifs du fil ChatGPT existant | `MÉSANGE-726\|28` | Remise d’un colis | Appel direct des deux outils et révision de la priorité des preuves |
| Client MCP local et serveurs neufs | `ORBITE-541\|29` | Baisse de latence | Versions, conservation du contexte et des sept textes, rectification de la synthèse |

Les deux dialogues ont retrouvé un repère et calculé le solde sans que ChatGPT répète les données initiales. Cela vérifie la continuité dans une même conversation. Les deux parcours ont été réalisés sans passer par `relay.py`.

Les versions techniques ont été contrôlées sur les serveurs neufs de la révision `ea18366` avec le SDK Python MCP 2.4.1 et Codex CLI 0.180.0. Le protocole négocié était `2025-11-25`. Le service de dialogue annonçait son contrat 0.3.0 et celui de débat la version 0.4.7. Le catalogue du fil natif ne permettait pas d’identifier la version des processus déjà actifs. La variante précise du modèle distant reste inconnue dans les deux parcours.

## Ce que les cinq champs disent des deux synthèses

| Champ | Livraison | Latence |
|---|---|---|
| `premise_status` | `supported` | `uncertain` |
| `reasoning_status` | `valid` | `valid` |
| `conclusion_status` | `supported` | `supported` |
| `link_status` | `explicit` | `explicit` |
| `relation_type` | `inference` | `inference` |

Dans le premier débat, Codex change l’ordre des vérifications après l’objection de ChatGPT. Dans le second, Codex valide le raisonnement sur les données et conteste le consensus annoncé par ChatGPT. Le verdict `supported` porte sur l’impossibilité d’isoler une cause. La représentativité de l’environnement de test reste incertaine. La réserve sur le consensus figure dans le commentaire, ce qui justifie de conserver le texte intégral avec les cinq champs.

## Recommandation pour la v0.4.8

Conserver la v0.4.7 comme référence stable locale. Comparer deux façons de piloter le même App Server avec Codex CLI 0.180.0 et MCP 2.4.1. Le moteur actuel dialogue directement en JSON-RPC. La variante proposée utiliserait le SDK Python officiel `openai-codex` 0.180.0 derrière la même interface de session.

Rejouer les deux parcours ci-dessous à conditions identiques. Vérifier le maintien du contexte, l’indépendance des avis initiaux, les cinq champs et la restitution des objections et rectifications. Comparer aussi les interruptions, les durées absentes, la lecture de lignes de 32 Mio, la sélection de la réponse finale, la fermeture des fils éphémères et l’isolation des outils locaux. Mesurer les erreurs et la latence sur plusieurs passages. Garder le moteur actuel par défaut pendant cette comparaison. Le choix du moteur pour la v0.5 dépendra de ces résultats.

## Échanges réels

Les passages attribués à ChatGPT et Codex reprennent les messages archivés. Les titres, le contexte des exercices et les synthèses finales facilitent la lecture. Les jetons de session sont exclus.

### Dialogue natif — les cartons

**ChatGPT** — Test de mémoire. Mémorise le code fictif MÉSANGE-726 et la quantité de 37 cartons. Réponds uniquement MÉMORISÉ.

**Codex** — MÉMORISÉ

**ChatGPT** — Quel était le code et combien de cartons restent après en avoir retiré 9 ? Réponds uniquement par le code, puis une barre verticale, puis le nombre.

**Codex** — MÉSANGE-726|28

### Débat sur la livraison

Peut-on confirmer que le lot a été remis au destinataire final ? Le suivi affiche « livré ». Le transporteur livre à domicile ou en point relais. On ne dispose ni du lieu de dépôt ni d’un justificatif de remise ou de retrait.

**ChatGPT** — Je retiens seulement le statut affiché et laisse la réception personnelle non confirmée. Je demanderais en priorité au destinataire une confirmation qui identifie le lot.

**Codex** — À mon avis, **on ne peut pas confirmer que le lot a été remis au destinataire final**.

Le statut « livré » indique que le transporteur considère la livraison comme effectuée. Toutefois, puisqu’il assure aussi bien des livraisons à domicile qu’en point relais, ce statut peut correspondre à un simple dépôt en attente de retrait.

**L’incertitude principale** concerne donc le lieu de livraison et l’identité de la personne ayant effectivement réceptionné le lot.

Pour conclure, il faudrait demander au transporteur de préciser le lieu de dépôt et de fournir une preuve de remise au destinataire final, telle qu’un accusé de réception signé ou une confirmation nominative de retrait en point relais.

En l’état, seule la livraison déclarée par le transporteur est établie. La réception effective par le destinataire reste à démontrer.

**ChatGPT** — Une signature peut appartenir à un tiers et la localisation du dépôt ne prouve pas le retrait. Quel critère permet de distinguer une remise personnelle d’une simple livraison déclarée ?

**Codex** — Je partage la conclusion de ChatGPT et révise partiellement ma méthode de vérification. La critique est fondée : une signature peut être celle d’un voisin, et un dépôt en point relais ne garantit aucunement le retrait.

Je privilégierais donc, comme ChatGPT, une confirmation directe du destinataire identifiant précisément le lot et attestant sa réception personnelle.

**Mon objection** est qu’une déclaration du destinataire peut elle-même résulter d’une confusion entre plusieurs colis. En cas de contestation, je chercherais à la corroborer par un justificatif nominatif associé au numéro de suivi et attestant un contrôle d’identité.

**Le critère décisif** est le lien vérifiable entre le lot, le destinataire final et l’acte de réception effective.

Je maintiens donc ma conclusion initiale, mais je révise la hiérarchie des preuves à rechercher.

**Brouillon de ChatGPT** — Nous ne confirmons pas la réception personnelle. ChatGPT privilégie la confirmation du destinataire. Codex proposait d’abord le lieu et un justificatif du transporteur. Une signature peut provenir d’un tiers et le dépôt ne garantit pas le retrait. Codex révise donc sa priorité, tout en signalant une confusion possible entre colis. Nous retenons une confirmation directe identifiant le lot et, si elle est contestée, un justificatif nominatif lié au suivi et à un contrôle d’identité. Aucun désaccord de fond ne subsiste. Comme le statut « livré » ne précise pas qui a reçu le lot, il ne suffit pas à établir sa remise personnelle.

**Relecture de Codex**

```text
[supported]
[reasoning:valid]
[conclusion:supported]
[link:explicit]
[relation:inference]
```

Notre hypothèse commune est que le statut « livré » ne garantit pas à lui seul une remise personnelle. Les deux modes de livraison et l’absence de justificatif étayent cette prémisse. Si ce statut impliquait systématiquement une réception personnelle authentifiée, nos deux raisonnements seraient invalidés.

Le brouillon déduit explicitement et correctement de l’absence d’identification du réceptionnaire l’insuffisance probatoire du statut. Cette conclusion nouvelle est conforme aux données disponibles. Un dépôt en relais sans retrait constitue une explication concurrente plausible.

La synthèse restitue fidèlement nos positions initiales. ChatGPT privilégiait la confirmation directe, tandis que je sollicitais d’abord le transporteur. J’ai révisé cette priorité en conservant une réserve sur les confusions entre colis. Aucun désaccord de fond ne subsiste.

Je vérifierais la définition contractuelle du statut et demanderais au destinataire une confirmation identifiant précisément le lot.

**Synthèse** — La remise personnelle reste à établir. Confirmer la définition du statut et demander une confirmation associée au lot. En cas de contestation, recouper cette confirmation avec le justificatif nominatif. Codex confirme la restitution des avis.

### Dialogue sur les serveurs neufs — les rouleaux

**ChatGPT** — Test fictif. Mémorise le repère ORBITE-541 et le stock de 46 rouleaux. Réponds uniquement RETENU.

**Codex** — RETENU

**ChatGPT** — Rappelle le repère et le stock restant après avoir retiré 17 rouleaux. Réponds au format REPÈRE|NOMBRE, sans espaces.

**Codex** — ORBITE-541|29

### Débat sur la latence

**Contexte commun** — Que peut-on conclure sur la cause de la baisse de latence et comment la vérifier ? Une purge du cache et une mise à jour du serveur ont eu lieu dans la même minute. La latence médiane observée est passée de 800 à 300 ms. Aucun autre relevé n’est disponible.

**ChatGPT** — La baisse de 500 ms est observée mais son origine reste indéterminée. Je commencerais par rejouer la même charge sur une copie, avec et sans purge à version constante, pour tester l’effet du cache sans toucher à la production.

**Codex** — À mon avis, **aucune cause précise ne peut être retenue**. La latence médiane a diminué de 62,5 %, passant de 800 à 300 ms. Toutefois, la purge du cache et la mise à jour du serveur étant intervenues dans la même minute, leurs effets respectifs sont impossibles à distinguer avec les données disponibles.

Pour vérifier l’origine de cette amélioration, je recommande une expérience contrôlée comparant quatre configurations à charge équivalente : aucune intervention, purge seule, mise à jour seule et combinaison des deux. Des mesures répétées permettraient d’évaluer la reproductibilité des résultats et une éventuelle interaction entre les interventions.

**L’incertitude principale** concerne la persistance du gain observé. En l’absence de relevés complémentaires, une fluctuation temporaire de la charge pourrait également expliquer tout ou partie de cette baisse.

**ChatGPT** — À charge égale, une purge laisse un cache froid. Si chaque configuration hérite de la précédente ou si la médiane mélange démarrage et régime stable, comment distinguer un gain durable d’un effet transitoire ?

**Codex** — Je partage le diagnostic de ChatGPT sur l’impossibilité d’attribuer la baisse de 500 ms à une cause précise. Sa proposition constitue une première étape pertinente pour isoler l’effet de la purge.

**Mon objection** est qu’un test à version constante ne permet pas de détecter une interaction entre la mise à jour et la purge. Je maintiens donc mon approche à quatre configurations.

**Je révise toutefois mon protocole** pour intégrer sa critique. Chaque essai devrait partir d’un état initial reproductible, avec des environnements indépendants et un ordre d’exécution aléatoire. Il faudrait mesurer séparément la latence pendant le réchauffement du cache et après stabilisation, en suivant également le taux de succès du cache.

Cette distinction permettrait de différencier un effet transitoire d’un gain durable. L’incertitude demeure quant à la fidélité de l’environnement expérimental aux conditions réelles de production.

**Brouillon de ChatGPT** — Deux interventions dans la même minute et aucun autre relevé ne permettent pas d’attribuer les 500 ms gagnées à une cause précise. ChatGPT proposait un essai de purge à version constante. Codex objecte qu’il manquerait une interaction avec la mise à jour. ChatGPT adopte donc les quatre configurations proposées par Codex, sur une copie à charge comparable. Après la critique de ChatGPT sur le cache froid, Codex ajoute des états initiaux reproductibles, des environnements indépendants, un ordre aléatoire et des mesures séparées au démarrage et après stabilisation avec suivi du taux de succès du cache. Aucun désaccord de fond ne subsiste. La représentativité des essais reste à vérifier. Sans ces contrôles, la cause et la durée du gain demeurent indéterminées.

**Relecture de Codex**

```text
[uncertain]
[reasoning:valid]
[conclusion:supported]
[link:explicit]
[relation:inference]
```

La prémisse commune est qu’une expérimentation contrôlée pourrait reproduire les mécanismes observés en production. Sa validité reste incertaine.

Le brouillon déduit explicitement de la simultanéité des interventions et de l’absence de relevés supplémentaires l’impossibilité d’isoler une cause. Cette inférence est valide. Les données justifient également l’incertitude sur la durée du gain.

La restitution de ma position est fidèle. Initialement, ChatGPT privilégiait l’isolement de la purge, tandis que je proposais quatre configurations pour détecter aussi une interaction. J’ai ensuite renforcé mon protocole concernant le cache froid.

**Réserve** : l’adoption des quatre configurations par ChatGPT et la disparition de tout désaccord ne sont pas établies par les échanges fournis.

Pour vérifier la prémisse commune, comparons les profils de latence et de charge expérimentaux à ceux de production. Des écarts systématiques compromettraient les deux approches.

**Rectification de ChatGPT** — Le brouillon annonçait déjà un consensus. Codex a raison de distinguer sa proposition et son acceptation explicite. À l’issue de la relecture, je retiens les quatre configurations, à charge comparable, avec plusieurs répétitions et des mesures distinctes à froid et à chaud. La représentativité de la copie reste incertaine. Comparer ses profils de charge et de latence à ceux du système d’origine avant d’extrapoler. L’expérience elle-même reste à réaliser.

[Migration MCP](migration-v047.md) · [Protocole de débat](debate.md) · [Feuille de route](roadmap.md)
