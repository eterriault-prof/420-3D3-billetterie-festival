# ============================================================
# strategies.py — Story 2
# Patron : STRATÉGIE — modes d'affichage du programme
# ============================================================
# Pourquoi Stratégie ?
#   • On veut plusieurs façons de regrouper les spectacles.
#   • Changer ou ajouter un mode ne touche ni à app.py ni au template.
#   • Le contexte reçoit une clé ("jour", "scene", "categorie") et
#     délègue le regroupement à la bonne stratégie.
# ============================================================
from __future__ import annotations # Pour les annotations de type dans les signatures de méthodes
from abc import ABC, abstractmethod
from festival import Festival, Spectacle


# ============================================================
# Interface commune (composant abstrait)
# ============================================================

class StrategieAffichage(ABC):
    @abstractmethod
    def organiser(self, festival: Festival) -> dict[str, list[Spectacle]]:
        """Retourne un dict {nom_groupe: [spectacles]}."""
        pass


# ============================================================
# Stratégies concrètes
# ============================================================

class AffichageParJour(StrategieAffichage):
    def organiser(self, festival: Festival) -> dict[str, list[Spectacle]]:
        result = {}
        for journee in festival.journees:
            result[journee.nom] = journee.spectacles
        return result


class AffichageParScene(StrategieAffichage):
    def organiser(self, festival: Festival) -> dict[str, list[Spectacle]]:
        result = {}
        for spectacle in festival.tous_les_spectacles():
            if spectacle.scene not in result:
                result[spectacle.scene] = []
            result[spectacle.scene].append(spectacle)
        return result


class AffichageParCategorie(StrategieAffichage):
    def organiser(self, festival: Festival) -> dict[str, list[Spectacle]]:
        result = {}
        for spectacle in festival.tous_les_spectacles():
            cle = spectacle.categorie.capitalize()
            if cle not in result:
                result[cle] = []
            result[cle].append(spectacle)
        return result


# ============================================================
# Contexte — délègue à la stratégie choisie
# ============================================================

class ContexteAffichage:
    _strategies = {
        "jour":      AffichageParJour(),
        "scene":     AffichageParScene(),
        "categorie": AffichageParCategorie(),
    }

    def __init__(self, cle: str = "jour"):
        self._strategie = self._strategies.get(cle, self._strategies["jour"])

    def organiser(self, festival: Festival) -> dict[str, list[Spectacle]]:
        return self._strategie.organiser(festival)