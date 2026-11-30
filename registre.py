# ============================================================
# registre.py — Story 3
# Patron : SINGLETON — une seule instance du registre de ventes
# ============================================================
# Pourquoi Singleton ?
#   • Le registre doit être unique : toutes les routes Flask
#     lisent et écrivent dans le même état.
#   • On veut pouvoir écrire Registre() n'importe où et toujours
#     obtenir le même objet, sans variable globale explicite.
#
# Vérification : r1 = Registre(); r2 = Registre(); assert r1 is r2
# ============================================================


class Registre:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ventes = []   # liste de dicts {nom, billet}
        return cls._instance

    # --------------------------------------------------------
    # Méthode principale d'ajout d'une vente (story 3)
    # --------------------------------------------------------

    def ajouter(self, nom_client: str, billet) -> None:
        """Enregistre un achat et notifie les observateurs."""
        self._ventes.append({"nom": nom_client, "billet": billet})

    # --------------------------------------------------------
    # Méthodes de consultation
    # --------------------------------------------------------

    def liste(self) -> list:
        """Retourne la liste brute des ventes."""
        return list(self._ventes)

    def total(self) -> int:
        """Nombre total de billets vendus."""
        return len(self._ventes)
