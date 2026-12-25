# v0.5 — Que faudrait-il observer pour changer d’avis ?

La baisse de latence de 800 à 300 ms est mesurable. Peut-on en attribuer le mérite à la purge du cache si le serveur a été mis à jour dans la même minute ? Le dialogue critique permet à ChatGPT de demander à Codex ce qui fragilise cette conclusion, puis de lui soumettre une nouvelle observation. Les deux assistants peuvent conserver un désaccord si les preuves manquent.

## Essayer le dialogue critique

Sur la branche locale `dev/v0.5`, le serveur `bridge_mcp.py` passe à 0.5.0. Il conserve le pilotage direct d’App Server, MCP 2.4.1 et Codex CLI 0.180.0. Le débat `codex_debat` reste en v0.4.7 avec ses avis initiaux indépendants. L’essai privé v0.4.8 a montré que l’adaptateur SDK devait intervenir sur des interfaces internes pour garantir la limite de lecture de 32 Mio.

Depuis la racine du projet, avec l’environnement [de la v0.4.7](migration-v047.md), lancer la démonstration hors ligne.

```sh
.venv/bin/python bridge_mcp.py --version
.venv/bin/python examples/quality_demo.py
.venv/bin/python -m unittest discover -s tests -v
```

Pour un essai connecté, redémarrer le serveur puis ouvrir un nouveau fil ChatGPT dans le projet. Vérifier que `codex_dialogue` expose `quality` et `resume`. Le serveur déjà chargé dans un ancien fil peut encore exposer le contrat précédent.

> Via codex_dialogue en mode critique, demande à Codex si la purge explique le passage de 800 à 300 ms alors que le serveur a aussi été mis à jour dans la même minute. Donne ton propre avis. Demande-lui ensuite dans le même fil quelle observation départagerait vos hypothèses. Montre les objections et ce qui reste inconnu. Ne lance aucune vérification.

## Lire les réponses

Avec `quality=true` à chaque tour, ChatGPT lit six champs dans `quality` et conserve la réponse originale dans `text`. Sans cette option, le dialogue libre garde son format habituel. Chaque tour demandé déclenche au plus un appel au modèle.

| Champ | Question à poser |
|---|---|
| `position` | Quelle conclusion Codex défend-il et dans quelles limites ? |
| `objection` | Quelle objection concrète fragilise cette conclusion ? |
| `revision` | Quel élément change ou changerait son avis ? |
| `evidence_status` | Les preuves sont-elles insuffisantes, partielles ou suffisantes pour cette question ? |
| `missing_evidence` | Quelle observation manque encore ? |
| `verification` | Quel test pourrait départager les hypothèses et comment interpréter son résultat ? |

Les valeurs `insufficient`, `partial` et `sufficient` expriment le jugement de Codex. Bridge contrôle la structure. Si un champ manque, se répète ou sort du format attendu, `quality` vaut `unassessed`. Le texte reste disponible sans nouvel appel. L’accord entre assistants ne prouve rien à lui seul.

## Reprendre après une coupure

ChatGPT présente les faits, les décisions retenues, le désaccord et l’état du dernier tour. L’utilisateur peut corriger ou refuser le résumé. Après approbation explicite de la version exacte, ChatGPT transmet la nouvelle question et le résumé dans un fil neuf, sans ancien jeton, historique complet ni accès au coffre. Voici un exemple fictif de requête approuvée.

```json
{
  "text": "Que révises-tu si la charge a changé ?",
  "quality": true,
  "resume": {
    "facts": "Médiane de 800 à 300 ms après une purge et une mise à jour.",
    "decisions": "Tester sur une copie uniquement.",
    "disagreement": "Purge seule ou interaction avec la version ?",
    "last_turn": "completed",
    "approved": true
  }
}
```

Le serveur exige les cinq champs. Chaque texte du résumé est limité à 2 048 caractères. Le dernier tour doit être terminé (`completed`) ou son interruption confirmée (`interrupted`). Si l’issue est inconnue, arrêter et la clarifier avant toute reprise. Bridge ne rejoue aucune action automatiquement. Il ne conserve aucun registre capable de détecter une demande manuelle répétée après redémarrage. L’approbation est déclarée par le client. Le serveur ne peut pas authentifier le consentement humain. Garder une copie du résumé si une reprise ultérieure est souhaitée.

## Résultat du simulateur

Après redémarrage, la décision de travailler sur une copie est conservée. Le changement de charge rend les médianes difficiles à comparer. Quand un essai contrôlé confirme un effet de la purge sur la copie, le simulateur passe de `insufficient` à `partial`. Il reste à établir si la charge reproduit celle de la production. Cette distinction évite de transformer un résultat local en explication générale.

La suite locale compte 82 tests réussis, dont sept nouveaux. Elle couvre les coupures entre les tours, les interruptions pendant chacun des trois tours simulés, les réponses mal formées et la reprise entre deux processus MCP. Ces essais vérifient le protocole. L’[évaluation de 20 dialogues](evaluation-v05.md) analyse 60 réponses réelles sur des situations fictives et présente les quatre valeurs proposées pour `revision_type` en v0.5.1.

Le [pilote de `revision_type`](pilote-v051.md) compare une copie expérimentale à la v0.5 sur 48 réponses. Il documente quatre échanges et les limites du classement.

## Contrat et retour arrière

Le client active le mode critique à chaque tour. `text` reste obligatoire et limité à 16 384 caractères. Pour continuer, transmettre `conversation` dans le même chat. Pour reprendre, utiliser exclusivement `resume` avec `quality=true`. Le serveur retire le champ de consentement avant de construire la consigne et transmet les quatre autres champs comme données JSON avec la question. Une reprise ne restaure ni un ancien processus ni les phases internes de `codex_debat`. La vérification proposée nécessite une demande distincte. Aucune nouvelle source locale n’est ouverte.

Pour retrouver l’état antérieur, terminer les échanges, vérifier que le répertoire est propre, revenir à la branche locale `main` (référence au démarrage de la v0.5, `c74793e`) puis redémarrer les serveurs et ouvrir un nouveau fil. Les dépendances sont identiques.
