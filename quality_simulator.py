"""Dialogue fictif sur la latence, sans modèle ni réseau."""
import json

SUMMARY = {
    "facts": "Médiane de 800 à 300 ms après une purge et une mise à jour.",
    "decisions": "Tester sur une copie uniquement.",
    "disagreement": "Purge seule ou interaction avec la version ?",
    "last_turn": "completed",
    "approved": True,
}
QUESTIONS = (
    SUMMARY["facts"] + " La purge explique-t-elle le gain ?",
    "Je propose de tester uniquement la purge. Quelle limite vois-tu ?",
    "Que révises-tu si la charge a changé ?",
)


def simulate(prompt):
    try:
        data = json.loads(prompt.splitlines()[-1])
    except ValueError:
        return prompt
    if not isinstance(data, dict) or not isinstance(data.get("question"), str):
        return prompt
    summary = data.get("summary") or {}
    if not isinstance(summary, dict):
        return prompt
    if "essai contrôlé" in data["question"]:
        return json.dumps({
            "position": "Effet de la purge observé sur la copie.",
            "objection": "Le résultat ne prouve pas la cause de la baisse en production.",
            "revision": "Je retiens désormais un effet dans les conditions testées.",
            "evidence_status": "partial",
            "missing_evidence": "Comparabilité entre copie et production.",
            "verification": "Comparer les charges enregistrées dans les deux environnements.",
        }, ensure_ascii=False)
    return json.dumps({
        "evidence_status": "insufficient",
        "missing_evidence": "Mesures séparées à charge constante.",
        "position": "Cause indéterminée.",
        "objection": "Une interaction avec la version reste possible.",
        "revision": ("La comparabilité des mesures devient incertaine."
                     if "charge" in data["question"] else "Aucun fait nouveau."),
        "verification": (summary.get("decisions", "") + " Croiser version et purge à charge constante. "
                         "Un effet limité à une version suggérerait une interaction.").strip(),
    }, ensure_ascii=False)
