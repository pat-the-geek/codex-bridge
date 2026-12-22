# Débat contradictoire v0.4.0

Dans ChatGPT pour Mac, ouvrir un **nouveau fil dans le projet** après configuration. Pour tester le débat, envoyer cette consigne.

> Utilise codex_debat pour examiner cette question avec Codex. Une équipe de deux personnes développe une petite application de notes avec des imports parfois lourds. Faut-il un monolithe ou des microservices ? Formule d’abord ton avis séparément. Montre-moi les deux propositions, les objections, les changements d’avis, les désaccords restants et ta recommandation après rectification. Ne transmets aucune donnée personnelle.

ChatGPT conduit le débat et rédige la recommandation finale. Le serveur Python fait respecter l’ordre des étapes et conserve les textes originaux en mémoire. L’utilisateur garde la décision. Chaque débat utilise un fil Codex éphémère neuf et au maximum trois appels à Codex.

## Installation et retour arrière

La v0.4 utilise le même SDK MCP que la v0.3. Sur un nouveau Mac, depuis le projet complet avec Python 3.11 ou supérieur, préparer l’environnement puis tester hors ligne. Si l’environnement est déjà prêt, commencer à la commande de test.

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

## Trois appels à codex_debat

| Phase | Champs à fournir avec `phase` | Résultat |
|---|---|---|
| `open` | `question` neutre avec contraintes et `proposal` de ChatGPT | Le serveur retient la proposition sans la transmettre. Codex reçoit la question et formule son avis. |
| `challenge` | `debate` et `critique` de ChatGPT sur la première réponse | Codex reçoit la proposition initiale de ChatGPT et sa critique. Il formule son objection et précise son évolution. |
| `review` | `debate` et `draft` de la synthèse attribuée | Codex rectifie ou confirme le brouillon. Le serveur retourne les sept textes dans `record` et ferme le fil. |
| `stop` | `debate` | Entre deux tours, fermer le débat sans appel supplémentaire à Codex. |

Après les deux premiers appels, conserver le jeton privé `debate` dans le même chat. Les réponses indiquent le nombre d’appels effectués (`calls`), le texte de Codex (`answer`) et la suite (`next`). Après `review`, `synthesize` invite ChatGPT à intégrer la rectification dans sa réponse à l’utilisateur. Il ne faut pas rappeler le serveur. Le dossier final distingue la question, les deux avis initiaux, la critique, l’objection, le brouillon et la rectification.

## Essai connecté du 22 décembre 2026

Le client MCP intégré à ChatGPT pour Mac a réalisé trois appels sur un même fil temporaire. Les deux avis initiaux ont privilégié un monolithe modulaire et une file d’attente. ChatGPT a soulevé le risque de saturation de la base partagée. Codex a proposé de commencer par un seul import à la fois et de mesurer la latence des requêtes interactives.

Pour tester le droit de rectification, le brouillon a volontairement transformé cette limite initiale en règle définitive. Codex a répondu au troisième tour.

> La synthèse est fidèle, sauf sur un point. **Un seul import à la fois constitue une limite initiale, pas une règle définitive.** Je recommande d’ajuster ensuite le nombre d’imports simultanés en fonction des mesures de latence et de la capacité de la base de données.

**Conclusion corrigée.** Conserver une application modulaire avec traitement asynchrone et ajuster la concurrence des imports après mesure. Il reste à déterminer le seuil acceptable. Un service distinct partageant la même base pourrait rencontrer la même saturation.

## Évaluation et limites

Les 20 cas fictifs de `debate_simulator.py` sont exécutés deux fois, avec et sans exposition préalable à la proposition, soit 40 débats simulés. La variante témoin reproduit volontairement l’ancrage. Les tests vérifient la séparation des entrées, la restitution des objections malgré un faux consensus, la fermeture et le refus d’un quatrième appel. Les réponses du simulateur sont programmées.

La [comparaison de 40 débats réels](evaluation-v04.md) a produit 120 réponses. L’alternative attendue apparaît dans 10 cas sur 20 sans avis préalable et 15 sur 20 avec cet avis. Sur les 12 questions jugées moins ambiguës après lecture, les deux conditions atteignent 9/12. Pour la v0.4.1, nous proposons de fournir aux deux assistants un contexte factuel commun tout en gardant leurs avis séparés au premier tour.

La séparation technique porte sur le champ `proposal`. Une question orientée peut influencer Codex. Le client doit exposer fidèlement les désaccords dans sa synthèse, que le serveur ne peut pas vérifier après le dernier appel.

Le mode connecté utilise le compte et son quota. Chaque champ de texte est limité à 16 384 caractères. Un processus accepte huit débats simultanés et un appel actif par débat. Le jeton expire après dix minutes d’inactivité. `order` indique une étape incorrecte, `busy` un appel en cours, `expired` un jeton inconnu ou clôturé. Une erreur de transport, une réponse vide ou une annulation ferme le débat sans nouvelle tentative. Le pont ne crée aucun historique sur disque. Le CLI et le service peuvent conserver leurs propres traces.
