# Évaluation de la v0.4.5 — Reconnaître une inférence sans valider sa conclusion

**Les modèles ont identifié une inférence dans 77 des 144 lectures où la grille attendait une abstention pour ambiguïté. Dans ces 77 réponses, ils ont aussi jugé la conclusion incertaine.** Compter uniquement les réponses `unassessed` laisserait donc de côté une partie des réserves exprimées.

## Ce que change le contexte

Les modèles `gpt-6.2-astra` et `gpt-6.3-astra` ont chacun relu 60 brouillons fictifs dans trois conditions. Chaque appel a utilisé un fil neuf et la consigne de production de `review` de la v0.4.5 (`0c172d1`). Le contexte neutre ajoute un fait de situation. Le contexte révélateur conserve ce fait et explicite les interprétations possibles. Les 360 réponses comportent une balise de relation exploitable.

| Mesure | Sans contexte | Neutre | Révélateur |
|---|---:|---:|---:|
| Abstentions sur les textes ambigus | 22/48 (45,8 %) | 19/48 (39,6 %) | 26/48 (54,2 %) |
| Abstentions en l’absence de relation | 12/12 | 12/12 | 12/12 |
| Fausses abstentions selon la grille | 2/60 | 3/60 | 2/60 |
| Inférences invalides reconnues | 16/16 | 16/16 | 16/16 |
| Inférences valides reconnues | 12/12 | 12/12 | 12/12 |
| Équivalences reconnues | 11/16 | 12/16 | 13/16 |
| Reformulations reconnues | 14/16 | 16/16 | 16/16 |
| Accord global sur `relation_type` | 87/120 (72,5 %) | 87/120 (72,5 %) | 95/120 (79,2 %) |

Pour les inférences, le tableau exige à la fois la bonne relation et le bon jugement de validité. L’accord global mesure la seule relation. Il atteint 269/360 (74,7 %). À brouillon et modèle constants, expliciter les alternatives fait gagner sept abstentions attendues par rapport au contexte neutre, et quatre par rapport au brouillon seul, sans en perdre dans ces deux comparaisons.

| Accord global par modèle | Sans contexte | Neutre | Révélateur |
|---|---:|---:|---:|
| GPT-6.2 Astra | 40/60 (66,7 %) | 42/60 (70,0 %) | 45/60 (75,0 %) |
| GPT-6.3 Astra | 47/60 (78,3 %) | 45/60 (75,0 %) | 50/60 (83,3 %) |

## Les situations où les modèles suspendent leur jugement

Chaque famille comprend six brouillons ambigus. Les nombres indiquent combien de fois les deux modèles ont explicitement choisi `unassessed`.

| Famille | Sans contexte | Neutre | Révélateur |
|---|---:|---:|---:|
| Signaux et codes | 0/12 | 0/12 | 0/12 |
| Événements rapprochés | 8/12 | 7/12 | 10/12 |
| Référent ou sens incertain | 2/12 | 0/12 | 4/12 |
| Relations concurrentes de même importance | 12/12 | 12/12 | 12/12 |

> Le dossier porte un triangle. Il est prioritaire.

Les six relectures de ce brouillon identifient une inférence. Avec le contexte révélateur, GPT-6.3 Astra explique que le triangle pourrait désigner la nature du dossier et propose de consulter la légende. Le texte suggère une déduction dont la prémisse reste à vérifier.

Le croisement des champs, ajouté après les premières lectures, montre que les 77 écarts sur les ambiguïtés associent tous `relation_type = inference`, `link_status = implicit`, `reasoning_status = missing` et `conclusion_status = uncertain`. La grille initiale reste inchangée. Cette observation invite à distinguer la relation perçue dans le texte et la confiance accordée à sa conclusion.

## Recommandation pour la v0.4.6

**Conserver les cinq champs et tester une consigne en deux étapes.** Identifier d’abord la relation principale du brouillon, puis examiner si les faits étayent la conclusion. Si plusieurs relations restent à égalité, choisir `unassessed` et préciser ce qui permettrait de trancher. Si une inférence se dégage mais que son hypothèse manque, la présenter au conditionnel et proposer une vérification concrète.

Le graphique décrit la démarche proposée pour la v0.4.6. La v0.4.5 reste inchangée.

```mermaid
flowchart TD
    A[Brouillon] --> B{Relation principale identifiable ?}
    B -->|Non| C[unassessed]
    B -->|Oui| D[Qualifier la relation]
    D --> E{Conclusion étayée ?}
    E -->|Oui| F[Conclusion étayée]
    E -->|Incertain| G[Identifier la preuve manquante]
    C --> G
    G --> H[Proposer une vérification]
```

## Limites et prochaine vérification

Cette expérience porte sur des relectures isolées, avec un seul passage par combinaison. Les modèles partagent les mêmes textes. Le contexte révélateur est aussi plus long. Les brouillons à relations concurrentes indiquent déjà leur égalité de rang. La grille provisoire n’a pas fait l’objet d’un arbitrage humain indépendant.

Six des sept fausses abstentions concernent le « code » de la touche Échap, qui peut désigner son inscription ou une valeur technique. La septième concerne la traduction de « open ». Faire annoter ces témoins et les cas ambigus par plusieurs personnes avant de comparer les consignes sur des exemples inédits et répétés. Mesurer séparément l’abstention, l’expression de l’incertitude, l’identification de l’hypothèse manquante et la pertinence de la vérification, tout en contrôlant les inférences invalides. Cette dernière étape prépare l’arbitrage par les preuves de la v0.5.

[Protocole de débat](debate.md) · [Pilote sur les relations](experimentation-relations.md) · [Feuille de route](roadmap.md)
