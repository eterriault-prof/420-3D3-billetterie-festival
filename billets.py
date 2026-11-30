# ============================================================
# billets.py — Story 4
# Classe BilletSpectacle
# ============================================================
from __future__ import annotations
from festival import Spectacle


class BilletSpectacle:
    def __init__(self, spectacle: Spectacle):
        self._spectacle = spectacle

    def prix(self) -> float:
        return self._spectacle.prix_base

    def reserver(self) -> None:
        self._spectacle._places -= 1
        if self._spectacle._places == 0:
            self._spectacle.statut = "complet"

    def description(self) -> str:
        return f"{self._spectacle.nom} ({self._spectacle.heure})"

    def type_billet(self) -> str:
        return "spectacle"