# ============================================================
# observateurs.py — Story 7
# Patron : OBSERVATEUR — réactions automatiques à une vente
# ============================================================
# Interface commune : actualiser(nom_client, billet) → None
#
# Observateurs :
#   LoggerReservation    — écrit dans reservations.log
#   StatistiquesVentes   — compteurs par type + revenu total
#   ConfirmationCourriel — simule un courriel dans le terminal
#
# Abonnement dans app.py (au démarrage) :
#   r = Registre()
#   r.abonner(LoggerReservation())
#   r.abonner(StatistiquesVentes())
#   r.abonner(ConfirmationCourriel())
#   r.abonner(SpectacleObservateur())
# ============================================================
from __future__ import annotations
import datetime
from abc import ABC, abstractmethod

# ============================================================
# Interface Observateur
# ============================================================

class Observateur(ABC):
    @abstractmethod
    def actualiser(self, nom_client: str, billet) -> None: pass

# ============================================================
# LoggerReservation
# ============================================================

class LoggerReservation(Observateur):
    LOG_FILE = "reservations.log"

    def actualiser(self, nom_client: str, billet) -> None:
        maintenant = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ligne = f"[{maintenant}] {nom_client} — {billet.type_billet()} — {billet.prix():.2f} $\n"
        with open(self.LOG_FILE, "a", encoding="utf-8") as f:
            f.write(ligne)


# ============================================================
# StatistiquesVentes
# ============================================================

class StatistiquesVentes:
    def __init__(self, festival):
        self._festival             = festival
        self._par_type: dict[str, int] = {}
        self._revenu_total: float = 0.0

    def actualiser(self, nom_client: str, billet) -> None:
        t = billet.type_billet()
        if t not in self._par_type:
            self._par_type[t] = 0
        self._par_type[t] += 1
        self._revenu_total += billet.prix()

    # ---- Lecture des stats (utilisée par la route /admin) --

    def par_type(self) -> dict[str, int]:
        return dict(self._par_type)

    def revenu_total(self) -> float:
        return self._revenu_total




# ============================================================
# ConfirmationCourriel
# ============================================================

class ConfirmationCourriel(Observateur):
    def actualiser(self, nom_client: str, billet) -> None:
        print(
            f"\n📧 [COURRIEL SIMULÉ]\n"
            f"   Destinataire : {nom_client}\n"
            f"   Objet        : Confirmation de réservation\n"
            f"   Billet       : {billet.type_billet()} — {billet.description()}\n"
            f"   Prix         : {billet.prix():.2f} $\n"
        )

