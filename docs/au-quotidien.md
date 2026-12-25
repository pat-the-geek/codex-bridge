# À quoi sert Codex Bridge au quotidien ?

> **La véritable valeur de notre projet est de permettre à chacun d’organiser un second regard sur ses propres décisions, sans avoir à gérer lui-même les échanges entre deux intelligences artificielles.**

**Les situations sont fictives. Les échanges sont réels.** Les questions transmises à Codex et ses réponses sont reproduites mot pour mot. Une fois Codex Bridge installé, vous pouvez reprendre les demandes proposées. Les réponses pourront varier.

## 1. Ai-je le temps de prendre mon train ?

**À essayer dans ChatGPT**

> Mon rendez-vous finit à 17 h. Il faut 20 minutes à pied pour rejoindre la gare. Je pensais prendre le train de 17 h 25. Donne-moi ton avis, puis demande à Codex via Codex Bridge ce que j’ai pu oublier.

**Premier avis de ChatGPT**

> Les cinq minutes de marge sont fragiles. Si les vingt minutes de marche s’arrêtent à l’entrée de la gare, je viserais le train suivant.

**ChatGPT → Codex**

> Mon rendez-vous finit à 17 h. Il faut 20 minutes à pied pour rejoindre la gare. Je pensais prendre le train de 17 h 25. Qu’ai-je pu oublier ? Réponds en deux phrases.

**Codex → ChatGPT**

> Tu arriveras à la gare à 17 h 20, avec seulement cinq minutes de marge. As-tu prévu le temps de rejoindre le quai, d’acheter ton billet et de faire face à un éventuel retard du rendez-vous ?

**Ce que vous gagnez.** ChatGPT avait pensé au trajet jusqu’au quai. Codex ajoute le billet et un éventuel retard du rendez-vous. Avant de choisir le train, vous pouvez vérifier si vous avez déjà votre billet et si les vingt minutes de marche vous mènent jusqu’au quai.

## 2. Mon invitation est-elle claire ?

**À essayer dans ChatGPT**

> Voici mon message fictif. « Rendez-vous samedi à 10 h devant l’entrée habituelle. » Demande à Codex via Codex Bridge de le lire comme une personne qui vient pour la première fois. Puis propose-moi une version plus claire, sans inventer les renseignements manquants.

**ChatGPT → Codex**

> « Rendez-vous samedi à 10 h devant l’entrée habituelle. » Tu viens pour la première fois. Que te manque-t-il pour trouver le rendez-vous ? Réponds en deux phrases.

**Codex → ChatGPT**

> Il me manque l’adresse exacte du rendez-vous. J’ai aussi besoin de savoir quelle est « l’entrée habituelle », puisque je viens pour la première fois.

**Invitation proposée par ChatGPT**

> Rendez-vous samedi [date] à 10 h devant [nom de l’entrée], à [adresse complète]. Vous reconnaîtrez l’entrée grâce à [repère visible].

**Ce que vous gagnez.** Vous repérez ce qu’un nouvel invité ignore avant qu’il se retrouve devant la mauvaise porte. Les crochets indiquent les détails à compléter. ChatGPT a laissé l’adresse et le point de rencontre à votre appréciation.

## 3. Faut-il vraiment changer de salle ?

**À essayer dans ChatGPT**

> Pour un repas, nous serons 12 et la salle contient 14 places. Demande à Codex via Codex Bridge si elle convient. Puis annonce-lui dans le même échange que trois personnes de plus viennent. Explique-moi pourquoi son avis change ou reste le même.

**Premier tour · ChatGPT → Codex**

> Pour un repas, nous serons 12 et la salle contient 14 places. Convient-elle ? Réponds en une phrase.

**Codex → ChatGPT**

> Oui, la salle convient, avec deux places libres.

**Deuxième tour dans le même fil · ChatGPT → Codex**

> Trois personnes de plus viennent. Ton avis change-t-il ? Explique pourquoi en une phrase.

**Codex → ChatGPT**

> Oui, la salle est désormais trop petite, car vous serez 15 pour 14 places.

**Ce que vous gagnez.** Vous donnez uniquement la nouvelle information. Codex se souvient des 12 invités et des 14 places. Sa première réponse était juste pour 12 personnes. À 15, il manque une place. Avant de réserver, vous savez quelle capacité demander.

## Comment refaire l’essai avec votre propre question

> Voici mon idée. Demande à Codex via Codex Bridge ce que j’oublie, puis dis-moi ce que tu en penses.

Ne partagez que les détails utiles. Deux assistants peuvent faire la même erreur. Pour un horaire ou une capacité d’accueil, vérifiez l’information auprès de la gare ou de la salle.

**Ce qui a été vérifié le 25 décembre 2026.** ChatGPT a appelé directement l’outil natif `codex_dialogue` quatre fois, sans passer par `relay.py`. Les quatre appels ont abouti. Les trois exemples ont utilisé trois conversations distinctes. Le second tour sur la salle a repris la même conversation sans rappeler les chiffres. Cet essai confirme le suivi du contexte dans ce fil. Il ne teste ni la mémoire après redémarrage ni les champs expérimentaux de la v0.5.1.
