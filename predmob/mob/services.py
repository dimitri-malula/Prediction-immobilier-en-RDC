from pathlib import Path
import numpy as np
import pandas as pd
import joblib

from .ml.prediction_utils import preparer_et_predire

MODEL_PATH = Path(__file__).resolve().parent / "ml" / "modele_prix_immobilier.pkl"

# Chargé une seule fois au démarrage du serveur
_pipeline = joblib.load(MODEL_PATH)


def predire_prix(zone, surface_m2, nombre_pieces, anciennete_ans):
    donnees = pd.DataFrame({
        'Zone': [zone if zone else np.nan],
        'Surface_m2': [surface_m2 if surface_m2 is not None else np.nan],
        'Nombre_Pieces': [nombre_pieces],
        'Anciennete_Ans': [anciennete_ans],
    })
    prix = preparer_et_predire(donnees, _pipeline)[0]
    return round(float(prix), 2), surface_m2 is None