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
            if self.check:
                self.case = (data["question"], *self.check[:3])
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
        return dict(status="completed", text=reply, durationMs=0)

    async def close(self):
        self.closed = True
