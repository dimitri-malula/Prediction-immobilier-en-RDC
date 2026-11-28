import joblib
import pandas as pd

def charger_modele(chemin='modele_prix_immobilier.pkl'):
    """Charge le pipeline entraîné depuis le disque."""
    return joblib.load(chemin)

def preparer_et_predire(nouvelles_donnees_brutes, pipeline):
    """
    Prend un DataFrame brut (Zone, Surface_m2, Nombre_Pieces, Anciennete_Ans)
    et retourne les prédictions de Prix, en gérant automatiquement 
    l'indicateur Surface_manquante.
    """
    df = nouvelles_donnees_brutes.copy()
    df['Surface_manquante'] = df['Surface_m2'].isna().astype(int)
    predictions = pipeline.predict(df)
    return predictions
