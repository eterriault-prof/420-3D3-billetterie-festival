# ============================================================
# fabrique.py — Story 5
# Patron : FABRIQUE — point d'entrée unique pour créer les billets
# ============================================================
# Pourquoi Fabrique ?
#   • app.py ne connaît pas les classes concrètes de billets.
#   • On ajoute un nouveau type de billet en modifiant seulement
#     ce fichier, sans toucher aux routes Flask.
#
# Usage :
#   billet = get_billet("spectacle", spectacle_obj)
#   billet = get_billet("journee",   journee_obj)
#   billet = get_billet("festival",  festival_obj)
# ============================================================
from __future__ import annotations
from billets import BilletSpectacle, BilletJournee, BilletFestival
from festival import Spectacle, Journee, Festival


def get_billet(type_billet: str, cible):
    """Retourne le billet approprié selon le type et la cible."""
    if type_billet == "spectacle":
        return BilletSpectacle(cible)
    elif type_billet == "journee":
        return BilletJournee(cible)
    elif type_billet == "festival":
        return BilletFestival(cible)
    raise ValueError(f"Type de billet inconnu : {type_billet!r}")