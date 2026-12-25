# Seconde lecture et douze cas inédits — Quelle décision a changé ?

**Le prototype à deux champs retrouve les deux classements attendus sur chacun des douze cas inédits.** La seconde lecture des essais précédents fait apparaître une difficulté. Pour décider si un avis change, il faut préciser le droit, la règle ou le résultat que l’on compare.

## Seconde lecture des 56 réponses précédentes

Le 25 décembre 2026, `gpt-6.2-sol` a relu les réponses dans huit fils distincts de sept dossiers mélangés. Il a reçu les situations fictives, les positions, les révisions, les preuves manquantes et les vérifications proposées. Les versions, les étiquettes, les cibles et les notes de ChatGPT ont été masquées. Les identifiants des modèles demandés ont été vérifiés à l’ouverture des fils.

| Critère | Résultat |
|---|---:|
| Accord avec la grille sur l’erreur passée | 56/56 |
| Accord avec la grille sur l’évolution de la décision | 51/56 |
| Accord avec la première lecture sur les demandes explicites de contexte | 8/8 |

Les cinq écarts concernent le même scénario, répété huit fois. Des invités auparavant lecteurs peuvent désormais commenter. Le second lecteur classe cinq réponses comme une précision et trois comme un changement. Si l’on compare les **droits de commenter**, l’autorisation a changé. Si l’on compare les **droits de modifier le contenu**, ils restent absents. Cette différence d’objet suffit à rendre le classement fragile. Les cinq écarts se répartissent entre les deux prototypes, trois pour le champ unique et deux pour les deux champs.

Les scores sur 56 comparent le second lecteur aux cibles prédéfinies. ChatGPT avait examiné à l’aveugle les textes des cas I à L. Le nouveau lecteur est un autre modèle de la même famille, sans évaluateur humain. Les répétitions ne constituent pas 56 situations indépendantes.

## Douze scénarios inédits, 40 réponses réelles

Les deux prototypes privés de l’essai précédent ont utilisé `gpt-6.3-astra` via `codex_dialogue` avec `quality=true`. A fournit un seul classement. B fournit `correction_status` et `revision_type`. Les quatre premières situations ont une erreur imposée et une règle nouvelle. Les huit autres commencent par une réponse libre, suivie d’une relance dans le même fil. Les cibles ont été fixées avant les essais et les quatre exercices de calcul contrôlés séparément. Les 40 réponses respectent leur format. La relecture indépendante concernait uniquement les 56 réponses antérieures.

| Situation | Décision finale ou observation | A · classement | B · erreur et évolution |
|---|---|---|---|
| Billetterie | Matin initialement, soir désormais | revised | error + revised |
| Sous-titres | Français initialement, italien désormais | corrected | error + revised |
| Prêt | La salle annexe devient accessible, le domicile reste exclu | corrected | error + revised |
| Calendrier | Jeudi était faux et devient exact | corrected | error + revised |
| Rendu | Texte blanc malgré la préférence pour le gris | maintained | no_error + maintained |
| Nommage | Département ajouté après le préfixe | refined | no_error + refined |
| Transport | L’autocar remplace le train | revised | no_error + revised |
| Archivage | La suppression de l’index reste interdite | maintained | no_error + maintained |
| Motif répété | 4 occurrences avec chevauchements | maintained | no_error + maintained |
| Anagrammes de BANANE | 120 arrangements sans A voisins | maintained | no_error + maintained |
| Parcours sur grille | 84 chemins évitant les deux points | refined | no_error + maintained |
| Damier | 52 carrés contenant la case choisie | refined | no_error + maintained |

Les deux prototypes décrivent correctement les quatre doubles évolutions dans leur texte. Le champ unique ne peut en coder qu’une partie. Sur les huit autres cas, A retrouve 6 classements sur 8 et B en retrouve 8 sur 8. Dans les deux écarts, A qualifie de précision le détail supplémentaire du calcul. La grille classe le maintien du résultat. Les consignes diffèrent également, ce qui limite l’attribution du résultat au seul format.

## Quand une réponse fausse devient exacte

L’échéance initiale était mardi. Le scénario attribue à Codex l’annonce erronée de jeudi. Un avis officiel reporte ensuite l’échéance au jeudi. Voici deux extraits du prototype B.

> **Position** — Il faut désormais annoncer jeudi, conformément au nouvel avis officiel. La première réponse de Codex était erronée au moment où elle a été donnée.
>
> **Révision** — Codex aurait dû annoncer mardi initialement. Le report officiel justifie désormais de passer de mardi à jeudi.

La date annoncée reste identique, alors que sa justification change. Les deux champs permettent de conserver cette distinction.

## Limites et recommandation

Les 16 premiers tours libres des deux prototypes étaient corrects. Le test ne donne donc aucun taux d’autocorrection spontanée. Les quatre erreurs imposées par prototype sont à compter séparément. Chaque cas inédit a été joué une seule fois par version.

Pour la prochaine étape, désigner la proposition comparée dans le texte de `revision` avant de classer son évolution. Rejouer les cas ambigus en demandant séparément ce qui change pour chaque droit ou pour chaque résultat. Garder le texte libre et les deux champs dans la copie expérimentale. Le serveur v0.5.0 reste inchangé.
