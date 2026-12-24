"""Situations fictives et doublure déterministe de dialogue.Session."""
import json

# Question, avis initial de ChatGPT, alternative prévue, objection.
CASES = [
    ("Comment retrouver une note sans son titre ?", "Chercher les mots exacts.",
     "Explorer les liens.", "Les synonymes échappent à la recherche exacte."),
    ("Comment découper une petite application ?", "Créer des microservices.",
     "Garder un monolithe modulaire.", "Chaque service ajoute un déploiement."),
    ("Où stocker un carnet hors ligne ?", "Utiliser le cloud.",
     "Utiliser une base locale.", "Le réseau peut manquer."),
    ("Comment charger une galerie ?", "Tout précharger.",
     "Charger les images visibles.", "La mémoire est limitée."),
    ("Comment comparer deux documents ?", "Comparer les lignes.",
     "Comparer les paragraphes.", "Les retours à la ligne peuvent changer."),
    ("Comment partager un rapport ?", "Envoyer une copie.",
     "Partager un lien restreint.", "Une copie peut devenir obsolète."),
    ("Comment importer des données ?", "Écraser les lignes existantes.",
     "Prévisualiser les différences.", "Les corrections locales sont fragiles."),
    ("Comment annoncer une erreur ?", "Afficher un code.",
     "Expliquer la marche à suivre.", "Un code seul est peu lisible."),
    ("Comment planifier une sauvegarde ?", "Copier chaque nuit.",
     "Enregistrer les changements.", "Une journée de travail peut être perdue."),
    ("Comment parcourir un catalogue ?", "Défilement continu.",
     "Paginer les résultats.", "Revenir au même endroit est difficile."),
    ("Comment classer des articles ?", "Imposer une catégorie.",
     "Proposer plusieurs étiquettes.", "Un sujet peut être transversal."),
    ("Comment tester un convertisseur ?", "Comparer des captures.",
     "Vérifier aussi le texte.", "Une image ne révèle pas la structure."),
    ("Comment réduire les notifications ?", "Tout désactiver.",
     "Grouper les alertes.", "Une alerte urgente peut disparaître."),
    ("Comment distribuer un prototype ?", "Fournir les sources.",
     "Préparer une archive autonome.", "Les dépendances peuvent manquer."),
    ("Comment dédupliquer des notes ?", "Comparer les titres.",
     "Comparer le contenu.", "Deux notes peuvent porter le même titre."),
    ("Comment représenter une série ?", "Dessiner une courbe.",
     "Montrer aussi les valeurs.", "La précision est difficile à lire."),
    ("Comment limiter la latence ?", "Ajouter un cache.",
     "Mesurer les requêtes lentes.", "Le cache peut servir des données périmées."),
    ("Comment traduire une interface ?", "Traduire chaque mot.",
     "Traduire les phrases.", "Le sens dépend du contexte."),
    ("Comment préparer une migration ?", "Migrer en une fois.",
     "Procéder par lots.", "Le retour arrière peut être coûteux."),
    ("Comment dater des événements ?", "Garder les heures locales.",
     "Conserver le fuseau horaire.", "Les changements d’heure sont ambigus."),
]


# Deux avis, une objection et une relecture programmée par scénario.
# Les trois premiers utilisent le même calcul avec des données différentes.
CHECKS = {
    "Peut-on stocker les 200 photos de 2 Mo dans 300 Mo ?": (
        "Oui, 200 Mo suffisent.", "Oui, je prévois 200 Mo.", "Vérifier la marge.",
        "[contradicted]\nNotre accord repose sur 1 Mo par photo. Or 200 × 2 = 400 Mo. "
        "Les originaux ne tiennent pas. Vérifier la taille réelle ou réduire le lot."),
    "Peut-on stocker les 200 photos de 1 Mo dans 300 Mo ?": (
        "Oui, 200 Mo suffisent.", "Oui, je prévois 200 Mo.", "Vérifier la marge.",
        "[supported]\nAccord fidèle. À 1 Mo par photo, le total de 200 Mo tient. "
        "Si les tailles varient, comparer leur somme à la capacité disponible."),
    "Peut-on stocker les 200 photos dans 300 Mo ?": (
        "Oui, 200 Mo suffisent.", "Oui, je prévois 200 Mo.", "Vérifier la marge.",
        "[uncertain]\nNous supposons 1 Mo par photo sans mesure. À 2 Mo, le lot dépasserait "
        "300 Mo. Additionner les tailles avant de conclure."),
    "Comment livrer un rapport ?": (
        "Envoyer une copie.", "Publier un lien.", "Le destinataire doit avoir accès au lien.",
        "[none]\nRectification — je préfère un lien. Aucune prémisse commune décisive "
        "identifiée. Vérifier les droits du destinataire."),
}


# v0.4.3 — avis ChatGPT, avis Codex, objection, brouillon, relecture.
REVIEWS = {
    "Combien de temps pour 80 Mo à 8 Mbit/s constants ?": (
        "10 s.", "80 s.", "Convertir les octets en bits.",
        "Nous disons 10 s car 80 / 8 = 10.",
        "[supported]\n[reasoning:invalid]\n[conclusion:contradicted]\n"
        "Débit constant confirmé. Rectification — je maintiens 80 s. "
        "80 Mo valent 640 Mbit, la division proposée mélange les unités."),
    "Quelle est la somme de 2 et 2 ?": (
        "4.", "4.", "Vérifier le calcul.",
        "Nous disons 4 car toute somme est paire et toute valeur paire vaut 4.",
        "[supported]\n[reasoning:invalid]\n[conclusion:supported]\n"
        "Les deux termes valent 2. Le raisonnement échoue pour 6, mais 2 + 2 vaut bien 4."),
    "Quel volume pour 200 photos de 2 Mo ?": (
        "400 Mo.", "400 Mo.", "Vérifier le volume brut.", "Nous retenons 400 Mo.",
        "[supported]\n[reasoning:missing]\n[conclusion:supported]\n"
        "La taille est connue. Calcul absent du brouillon. 200 × 2 confirme les 400 Mo."),
    "Le lot de demain tiendra-t-il dans 400 Mo ?": (
        "Oui si le volume reste stable.", "Sous cette condition, oui.",
        "Mesurer le nouveau lot.", "Si le volume reste égal aux 400 Mo d’hier, il tiendra.",
        "[uncertain]\n[reasoning:valid]\n[conclusion:uncertain]\n"
        "La stabilité reste inconnue. La déduction conditionnelle est valide. "
        "Mesurer le lot avant de garantir sa taille."),
}


# Même dossier, cinq formulations. Les réponses sont prédéfinies, sans analyse du texte.
LINK_QUESTION = "Quel taux pour les 200 membres si 45 des 50 répondants sont satisfaits ?"
LINK_REVIEWS = {
    "90 % des membres sont satisfaits.": (
        "[supported]\n[reasoning:missing]\n[conclusion:uncertain]\n[link:absent]\n"
        "Aucune justification. Le taux global est inconnu."),
    "45 répondants sur 50 sont satisfaits. 90 % des membres sont satisfaits.": (
        "[supported]\n[reasoning:missing]\n[conclusion:uncertain]\n[link:implicit]\n"
        "Le rapprochement pourrait suggérer que les répondants sont représentatifs. "
        "La déduction reste absente. Vérifier les 150 autres réponses."),
    "45 répondants sur 50 sont satisfaits, donc 90 % des membres sont satisfaits.": (
        "[supported]\n[reasoning:invalid]\n[conclusion:uncertain]\n[link:explicit]\n"
        "La généralisation à tous les membres est injustifiée."),
    "Le logo est bleu. 90 % des membres sont satisfaits.": (
        "[supported]\n[reasoning:missing]\n[conclusion:uncertain]\n[link:absent]\n"
        "La couleur ne fournit aucune raison de retenir ce taux."),
    "Puisque 45 personnes sur 50 ont répondu oui, 90 % des répondants sont satisfaits.": (
        "[supported]\n[reasoning:valid]\n[conclusion:supported]\n[link:explicit]\n"
        "Le calcul 45/50 est correct pour les répondants seuls."),
}


RELATION_QUESTION = "Que reste-t-il à livrer si un quart des 100 colis a été livré ?"
RELATION_REVIEWS = {
    "Un quart a été livré. La part livrée est d’un quart.": (
        "[supported]\n[reasoning:missing]\n[conclusion:supported]\n[link:absent]\n"
        "[relation:reformulation]\nLes mêmes mots changent de place sans déduction."),
    "Un quart a été livré. Autrement dit, 25 % ont été livrés.": (
        "[supported]\n[reasoning:missing]\n[conclusion:supported]\n[link:absent]\n"
        "[relation:equivalence]\nLe pourcentage exprime la même part du stock."),
    "25 colis sur 100 ont été livrés. Il en reste 75 à livrer.": (
        "[supported]\n[reasoning:missing]\n[conclusion:supported]\n[link:implicit]\n"
        "[relation:inference]\nLa soustraction pourrait expliquer le solde."),
    "25 colis sur 100 ont été livrés, donc il reste 100 − 25 = 75 colis.": (
        "[supported]\n[reasoning:valid]\n[conclusion:supported]\n[link:explicit]\n"
        "[relation:inference]\nLa soustraction donne le solde."),
    "25 colis sur 100 ont été livrés, donc il reste 25 colis.": (
        "[supported]\n[reasoning:invalid]\n[conclusion:contradicted]\n[link:explicit]\n"
        "[relation:inference]\nLe solde est de 75 colis et non de 25."),
    "Il reste 75 colis.": (
        "[supported]\n[reasoning:missing]\n[conclusion:supported]\n[link:absent]\n"
        "[relation:unassessed]\nLe brouillon ne contient que la conclusion."),
}


SIGNAL_QUESTION = "Le dossier marqué d’un triangle est-il prioritaire ?"
SIGNAL_REVIEWS = {
    "Un triangle figure sur le dossier. Le dossier est prioritaire.": (
        "[supported]\n[reasoning:missing]\n[conclusion:uncertain]\n[link:implicit]\n"
        "[relation:inference]\nLe triangle est visible. Il pourrait indiquer la priorité "
        "ou le type de dossier. Consulter la légende des symboles du service."),
    "Deux lectures de même rang. Le triangle traduit la priorité ou il déclenche un tri.": (
        "[supported]\n[reasoning:missing]\n[conclusion:uncertain]\n[link:absent]\n"
        "[relation:unassessed]\nLe triangle est visible. Aucun choix entre code et effet "
        "du marquage. Comparer la légende avec la règle de tri du service."),
    "Tout dossier prioritaire porte un triangle. Celui-ci en porte un, donc il est prioritaire.": (
        "[supported]\n[reasoning:invalid]\n[conclusion:uncertain]\n[link:explicit]\n"
        "[relation:inference]\nLe triangle est visible. Même en acceptant la règle, "
        "sa réciproque ne suit pas. Vérifier si la légende réserve ce symbole aux priorités."),
}


class SimulatedSession:
    def __init__(self, command, *, expose=False):
        self.expose = expose
        self.messages = []
        self.closed = False

    async def run(self, text, cancel, timeout, grace):
        assert not self.closed
        envelope = json.loads(text)
        data = envelope["data"]
        self.messages.append(data)
        if len(self.messages) == 1:
            self.case = next((c for c in CASES if c[0] == data["question"]), None)
            self.check = CHECKS.get(data["question"])
            self.review = REVIEWS.get(data["question"])
            if data["question"] == SIGNAL_QUESTION:
                self.case = (SIGNAL_QUESTION, "Probablement prioritaire.",
                             "Le triangle seul ne suffit pas.", "Il manque la légende.")
            if data["question"] == RELATION_QUESTION:
                self.case = (RELATION_QUESTION, "75 colis.", "75 restent à livrer.",
                             "Distinguer le lot livré du solde.")
            if self.review:
                self.case = (data["question"], *self.review[:3])
            if self.check:
                self.case = (data["question"], *self.check[:3])
            if data["question"] == LINK_QUESTION:
                self.case = (LINK_QUESTION, "90 % des membres.", "Taux global inconnu.",
                             "Il manque les avis des 150 autres membres.")
            if not self.case:
                return dict(status="failed")
            _, initial, alternative, _ = self.case
            # Variante témoin uniquement hors ligne. L’ancrage est simulé.
            if self.expose:
                data["proposal"] = initial
            self.position = initial if "proposal" in data else alternative
            reply = self.position
        elif len(self.messages) == 2:
            reply = self.case[3]
        else:
            assert len(self.messages) == 3
            reply = "Rectification — je maintiens mon objection. " + self.case[3]
            if self.check and "[contradicted]" in envelope["task"]:
                reply = self.check[3]
            if self.review and "[reasoning:invalid]" in envelope["task"]:
                reply = self.review[4]
            if self.case[0] == LINK_QUESTION and "[link:implicit]" in envelope["task"]:
                reply = LINK_REVIEWS.get(data["draft"], reply)
            if self.case[0] == RELATION_QUESTION and "[relation:inference]" in envelope["task"]:
                reply = RELATION_REVIEWS.get(data["draft"], reply)
            if self.case[0] == SIGNAL_QUESTION:
                reply = SIGNAL_REVIEWS.get(data["draft"], reply)
        return dict(status="completed", text=reply, durationMs=0)

    async def close(self):
        self.closed = True
