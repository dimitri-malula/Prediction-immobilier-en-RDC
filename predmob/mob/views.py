from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from django.shortcuts import render

from .ml.prediction_utils import preparer_et_predire

# Chargé une seule fois au démarrage (comme ton pipeline AVC)
MODEL_PATH = Path(__file__).resolve().parent / "ml" / "modele_prix_immobilier.pkl"
pipeline = joblib.load(MODEL_PATH)

ZONES = [
    {"nom": "Gombe",    "image": "mob/img/gombe.jpg"},
    {"nom": "Limete",   "image": "mob/img/limete.jpg"},
    {"nom": "Kalamu",   "image": "mob/img/kalamu.png"},
    {"nom": "Ngaliema", "image": "mob/img/ngaliema.jpg"},
]

def prediction_prix(request):
    resultat = None

    if request.method == "POST":
        try:
            # Zone vide  -> NaN (le pipeline met "Inconnu")
            zone = request.POST.get('zone') or np.nan

            # Surface vide -> NaN (le KNNImputer l'estime)
            surface_text = request.POST.get('surface_m2', '').strip()
            surface = float(surface_text) if surface_text else np.nan

            pieces = int(request.POST.get('nombre_pieces'))
            anciennete = float(request.POST.get('anciennete_ans'))

            df = pd.DataFrame([{
                "Zone": zone,
                "Surface_m2": surface,
                "Nombre_Pieces": pieces,
                "Anciennete_Ans": anciennete,
            }])

            prix = preparer_et_predire(df, pipeline)[0]

            resultat = {
                "prix": round(float(prix), 0),
                "surface_estimee": np.isnan(surface),
            }
        except Exception as e:
            print(f"Erreur : {e}")
            resultat = {"erreur": "Données invalides."}

    return render(request, 'mob/prediction.html', {"resultat": resultat, "zones": ZONES})