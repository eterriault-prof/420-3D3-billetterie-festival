# ============================================================
# app.py — Story 2
# Stratégie d'affichage : par jour, par scène, par catégorie
# ============================================================
from flask import Flask, render_template, request, redirect, url_for
from festival import Festival, Journee, Spectacle
from strategies import ContexteAffichage
from billets import BilletSpectacle
from registre import Registre
from fabrique import get_billet
import random
from observateurs import LoggerReservation, StatistiquesVentes, ConfirmationCourriel

app = Flask(__name__)


# ============================================================
# Données du festival
# ============================================================

mon_festival = Festival("Festival Montréal en Fête")

vendredi = Journee("Vendredi")
samedi   = Journee("Samedi")
dimanche = Journee("Dimanche")

vendredi.ajouter(Spectacle("Les Étoiles du Nord",  "Grande Scène",    "19h00", "pop",       5, 45.0))
vendredi.ajouter(Spectacle("DJ Soleil",             "Grande Scène",    "22h00", "électro",   5, 40.0))
vendredi.ajouter(Spectacle("Trio Harmonie",         "Scène Jazz",      "18h00", "jazz",      3, 35.0))

samedi.ajouter(Spectacle("Voix du Fleuve",          "Grande Scène",    "20h00", "folk",      5, 50.0))
samedi.ajouter(Spectacle("Quatuor Montréal",        "Scène Classique", "17h00", "classique", 4, 55.0))
samedi.ajouter(Spectacle("Rythmes du Monde",        "Scène Jazz",      "21h00", "world",     3, 38.0))

dimanche.ajouter(Spectacle("Grand Finale",          "Grande Scène",    "21h00", "pop",       5, 60.0))
dimanche.ajouter(Spectacle("Jazz Fusion Session",   "Scène Jazz",      "16h00", "jazz",      3, 35.0))
dimanche.ajouter(Spectacle("Acoustic Corner",       "Scène Émergence", "14h00", "folk",      2, 25.0))

mon_festival.ajouter(vendredi)
mon_festival.ajouter(samedi)
mon_festival.ajouter(dimanche)

# ============================================================
# Abonnement des observateurs au Registre
# ============================================================

registre = Registre()
registre.abonner(LoggerReservation())
registre.abonner(StatistiquesVentes(mon_festival))
registre.abonner(ConfirmationCourriel())



# ============================================================
# Routes
# ============================================================

@app.route("/")
def accueil():
    tri       = request.args.get("tri", "jour")
    contexte  = ContexteAffichage(tri)
    programme = contexte.organiser(mon_festival)
    return render_template("accueil.html",
                           festival=mon_festival,
                           programme=programme,
                           tri=tri)

@app.route("/reserver", methods=["GET"])
def reserver():
    disponibles = [s for j in mon_festival.journees for s in j.spectacles if s.statut != "complet"]
    return render_template("reservation.html",
                           spectacles=disponibles,
                           journees=mon_festival.journees)

@app.route("/reserver", methods=["POST"])
def reserver_post():
    nom_client  = request.form["nom_client"]
    type_billet = request.form["type_billet"]

    # Trouver la cible selon le type
    if type_billet == "spectacle":
        cible_nom = request.form["spectacle"]
        cible = next((s for j in mon_festival.journees for s in j.spectacles if s.nom == cible_nom), None)
    elif type_billet == "journee":
        cible_nom = request.form["journee"]
        cible = next((j for j in mon_festival.journees if j.nom == cible_nom), None)
    else:
        cible     = mon_festival
        cible_nom = "Festival complet"

    if cible is None:
        return render_template("reservation.html",
                               spectacles=[s for j in mon_festival.journees for s in j.spectacles if s.statut != "complet"],
                               journees=mon_festival.journees,
                               erreur="Sélection introuvable.")

    # Simulation d'échec de paiement (10 % du temps)
    # IMPORTANT : cette vérification se fait AVANT Registre().ajouter()
    # pour qu'aucune place ne soit décrémentée en cas d'échec.
    if random.random() < 0.1:
        return redirect(url_for("erreur_paiement"))

    # Fabrique + enregistrement atomique
    billet      = get_billet(type_billet, cible)
    billet.reserver()  # Décrémente les places et met à jour le statut si nécessaire
    Registre().ajouter(nom_client, billet)

    return redirect(url_for("traitement",
                            nom=nom_client,
                            type_billet=billet.type_billet(),
                            cible=cible_nom,
                            prix=billet.prix()))


@app.route("/traitement")
def traitement():
    return render_template("traitement.html",
                           nom=request.args.get("nom"),
                           type_billet=request.args.get("type_billet"),
                           cible=request.args.get("cible"),
                           prix=request.args.get("prix"))


@app.route("/confirmation")
def confirmation():
    return render_template("confirmation.html",
                           nom=request.args.get("nom"),
                           type_billet=request.args.get("type_billet"),
                           cible=request.args.get("cible"),
                           prix=request.args.get("prix"))


@app.route("/erreur-paiement")
def erreur_paiement():
    return render_template("erreur_paiement.html")


if __name__ == "__main__":
    app.run(debug=True)