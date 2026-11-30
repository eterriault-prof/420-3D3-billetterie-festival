# ============================================================
# app.py — Story 2
# Stratégie d'affichage : par jour, par scène, par catégorie
# ============================================================
from flask import Flask, render_template, request
from festival import Festival, Journee, Spectacle
from strategies import ContexteAffichage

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


if __name__ == "__main__":
    app.run(debug=True)