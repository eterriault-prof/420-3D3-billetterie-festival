# ============================================================
# festival.py — Story 1
# Modèle de données : Spectacle, Journee, Festival
# ============================================================
from __future__ import annotations


class Spectacle:
    def __init__(self, nom: str, scene: str, heure: str,
                 categorie: str, places: int, prix_base: float):
        self.nom       = nom
        self.scene     = scene
        self.heure     = heure
        self.categorie = categorie
        self._places   = places
        self.prix_base = prix_base
        self.statut    = "disponible"

    @property
    def places(self) -> int:
        return self._places

    def __repr__(self) -> str:
        return f"Spectacle({self.nom!r}, {self.heure})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Spectacle):
            return False
        return self.nom == other.nom and self.heure == other.heure


class Journee:
    def __init__(self, nom: str):
        self.nom        = nom
        self.spectacles: list[Spectacle] = []

    def ajouter(self, spectacle: Spectacle) -> None:
        self.spectacles.append(spectacle)


class Festival:
    def __init__(self, nom: str):
        self.nom      = nom
        self.journees: list[Journee] = []

    def ajouter(self, journee: Journee) -> None:
        self.journees.append(journee)

    def tous_les_spectacles(self) -> list[Spectacle]:
        return [s for j in self.journees for s in j.spectacles]