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


class SimulatedSession:
    def __init__(self, command, *, expose=False):
        self.expose = expose
        self.messages = []
        self.closed = False

    async def run(self, text, cancel, timeout, grace):
        assert not self.closed
        data = json.loads(text)["data"]
        self.messages.append(data)
        if len(self.messages) == 1:
            self.case = next((c for c in CASES if c[0] == data["question"]), None)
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
        return dict(status="completed", text=reply, durationMs=0)

    async def close(self):
        self.closed = True
