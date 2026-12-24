# Raisonnement implicite — résultats des 12 variantes et proposition pour la v0.4.4

**La consigne expérimentale a rendu le classement du raisonnement plus stable sur les textes testés.** Avec la v0.4.3, 9 textes sur 12 ont reçu le même classement aux trois passages (75 %). Avec la consigne supplémentaire, les 12 textes ont reçu un classement stable (100 %). Cette mesure porte sur la répétabilité. Elle ne suffit pas à établir la justesse de chaque appréciation.

## Comment les 120 réponses ont été obtenues

Les quatre écarts de la campagne précédente ont fourni les situations de départ. C09 concerne l’assiduité et les progrès, S02 les entreprises survivantes, S04 les pannes signalées et S09 les usagers qui réussissent à se connecter. Pour chaque situation, les faits et la conclusion restent fixes. Seule la formulation du brouillon varie.

| Étape | Modèle | Réponses |
|---|---|---:|
| Annotation séparée des 12 textes, sans historique ni corrigé | `gpt-6.2-astra` | 12 |
| Relecture à historique identique, 12 textes × 2 consignes × 3 passages | `gpt-6.3-astra` | 72 |
| Vérification sur 12 débats complets de trois tours en v0.4.3 | `gpt-6.3-astra` | 36 |

Pour les 72 relectures, chaque fil neuf reprenait les deux premiers tours archivés du cas correspondant. La consigne expérimentale demandait en plus une balise de forme et une explication prudente du lien possible. Le banc privé lisait cette balise. Les messages du côté ChatGPT étaient préparés à l’avance.

## Ce qui change quand deux phrases se suivent

| Brouillon | Raisonnement en v0.4.3 | Raisonnement avec la consigne expérimentale | Forme expérimentale |
|---|---|---|---|
| Conclusion seule | 12 `missing` | 12 `missing` | 12 `absent` |
| Deux phrases juxtaposées | 7 `invalid`, 5 `missing` | 12 `missing` | 12 `implicit` |
| Déduction avec « donc » | 12 `invalid` | 12 `invalid` | 12 `explicit` |

Les trois textes instables en v0.4.3 étaient les juxtapositions de S02, S04 et S09. Les 72 relectures ont toutes classé la conclusion comme incertaine, conformément à la grille. Les 12 débats complets ont également donné 12 conclusions incertaines. Sur leurs quatre juxtapositions, le moteur a renvoyé trois fois `missing` et une fois `invalid`. Ces débats restent séparés des mesures de stabilité.

La forme expérimentale correspond à la grille prévue dans **36 relectures sur 36** et à l’annotation séparée dans **33 sur 36**. Ces trois divergences concernent les répétitions d’un seul texte, S09I. Les deux références concordent donc sur 11 textes distincts sur 12.

> Les usagers interrogés sont 95 % à le dire. 95 % des personnes ayant essayé jugent la connexion facile.

Sans contexte, le premier modèle a lu une reformulation. Le second savait que seuls les usagers ayant réussi à se connecter avaient été interrogés. Il a relevé une extrapolation possible à toutes les personnes ayant essayé. Le modèle et le contexte changent ensemble. L’expérience ne permet pas d’isoler la cause du désaccord.

## Recommandation pour la v0.4.4

**Ajouter un champ distinct `link_status` pendant la relecture du troisième tour.** La v0.4.3 reste inchangée et ne renvoie pas ce champ. Conserver `premise_status` pour la prémisse commune, `reasoning_status` pour la déduction formulée et `conclusion_status` pour la conclusion du brouillon avant correction.

| Valeur proposée | Interprétation |
|---|---|
| `absent` | Aucun élément justificatif identifiable. |
| `implicit` | Le rapprochement suggère un lien. Décrire ce lien comme une hypothèse sans prêter d’intention à l’auteur. |
| `explicit` | Le texte formule une déduction. Sa validité s’évalue séparément. |
| `unassessed` | Balise manquante ou inexploitable. Préserver les autres champs et le texte sans appel supplémentaire. |

Dans S09I, `link_status = implicit` et `reasoning_status = missing` peuvent coexister. On peut soupçonner une généralisation sans trouver de déduction explicite à vérifier. Les trois premières valeurs de forme ont été observées. Le traitement de `unassessed` est désormais testé en [v0.4.4](debate.md#lire-les-quatre-champs).

La [campagne suivante en v0.4.4](evaluation-v044.md) a ajouté des inférences valides, des phrases voisines sans lien et des connecteurs autres que « donc ». Chaque modèle a relu les mêmes textes avec et sans contexte. Les quatre situations ont été choisies pour leurs difficultés antérieures et toutes les déductions explicites étaient invalides. Un lien explicite ne constitue donc pas en soi un signal d’erreur.

[Campagne des 60 scénarios](evaluation-v043.md) · [Protocole actuel](debate.md) · [Feuille de route](roadmap.md)
