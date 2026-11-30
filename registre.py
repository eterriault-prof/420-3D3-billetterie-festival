
# ============================================================
# registre.py — Story 7
# Patron : SINGLETON + SUJET (Observateur)
# ============================================================
# Nouveautés par rapport à story 6 :
#   • Le Registre devient un sujet : il maintient une liste
#     d'observateurs et les notifie à chaque vente confirmée.
#   • abonner(observateur) — enregistre un observateur
#   • _notifier(nom_client, billet) — appel interne après ajouter()
# ============================================================
from abc import ABC, abstractmethod

class Sujet(ABC):
    @abstractmethod
    def abonner(self, observateur) -> None: pass

    @abstractmethod
    def _notifier(self, nom_client: str, billet) -> None: pass


class Registre:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ventes = []   # liste de dicts {nom, billet}
            cls._instance._observateurs = []
        return cls._instance

    # --------------------------------------------------------
    # Interface sujet (Observateur) — story 6
    # --------------------------------------------------------


    def abonner(self, observateur) -> None:
        self._observateurs.append(observateur)

    def _notifier(self, nom_client: str, billet) -> None:
        for obs in self._observateurs:
            try:
                obs.actualiser(nom_client, billet)
            except Exception as e:
                print(f"[Registre] Erreur observateur {obs.__class__.__name__} : {e}")
    
    # --------------------------------------------------------
    # Méthode principale d'ajout d'une vente (story 3)
    # --------------------------------------------------------

    def ajouter(self, nom_client: str, billet) -> None:
        """Enregistre un achat et notifie les observateurs."""
        self._ventes.append({"nom": nom_client, "billet": billet})
        self._notifier(nom_client, billet)

    # --------------------------------------------------------
    # Méthodes de consultation
    # --------------------------------------------------------

    def liste(self) -> list:
        """Retourne la liste brute des ventes."""
        return list(self._ventes)

    def total(self) -> int:
        """Nombre total de billets vendus."""
        return len(self._ventes)

