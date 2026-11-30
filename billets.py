# ============================================================
# billets.py — Story 5
# Patron : COMPOSITE — trois types de billets avec interface commune
# ============================================================
# Hiérarchie :
#   BilletSpectacle  ← feuille   (un seul spectacle)
#   BilletJournee    ← composite (tous les spectacles d'une journée)
#   BilletFestival   ← composite (tous les spectacles du festival)
#
# Interface commune aux trois :
#   prix()              → float
#   reserver()          → None
#   spectacles_inclus() → list[Spectacle]
#   description()       → str
#   type_billet()       → str
# ============================================================
from __future__ import annotations
from festival import Spectacle, Journee, Festival

RABAIS_JOURNEE  = 0.15   # -15 %
RABAIS_FESTIVAL = 0.25   # -25 %


class BilletSpectacle:
    """Feuille — un seul spectacle."""

    def __init__(self, spectacle: Spectacle):
        self._spectacle = spectacle

    def prix(self) -> float:
        return self._spectacle.prix_base

    def reserver(self) -> None:
        self._spectacle._places -= 1
        if self._spectacle._places == 0:
            self._spectacle.statut = "complet"

    def spectacles_inclus(self) -> list[Spectacle]:
        return [self._spectacle]

    def description(self) -> str:
        return f"{self._spectacle.nom} ({self._spectacle.heure})"

    def type_billet(self) -> str:
        return "spectacle"


class BilletJournee:
    """Composite — tous les spectacles d'une journée, rabais de 15 %."""

    def __init__(self, journee: Journee):
        self._journee = journee

    def prix(self) -> float:
        total = sum(s.prix_base for s in self._journee.spectacles)
        return round(total * (1 - RABAIS_JOURNEE), 2)

    def reserver(self) -> None:
        for spectacle in self._journee.spectacles:
            spectacle._places -= 1
            if spectacle._places == 0:
                spectacle.statut = "complet"

    def spectacles_inclus(self) -> list[Spectacle]:
        return list(self._journee.spectacles)

    def description(self) -> str:
        return f"Journée {self._journee.nom}"

    def type_billet(self) -> str:
        return "journee"


class BilletFestival:
    """Composite — tous les spectacles du festival, rabais de 25 %."""

    def __init__(self, festival: Festival):
        self._festival = festival

    def prix(self) -> float:
        total = sum(s.prix_base for s in self._festival.tous_les_spectacles())
        return round(total * (1 - RABAIS_FESTIVAL), 2)

    def reserver(self) -> None:
        for spectacle in self._festival.tous_les_spectacles():
            spectacle._places -= 1
            if spectacle._places == 0:
                spectacle.statut = "complet"

    def spectacles_inclus(self) -> list[Spectacle]:
        return self._festival.tous_les_spectacles()

    def description(self) -> str:
        return f"Festival {self._festival.nom}"

    def type_billet(self) -> str:
        return "festival"