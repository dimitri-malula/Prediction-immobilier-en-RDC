# 🏠 PREDIMOB — Analyse Exploratoire (EDA), Modélisation & Déploiement Django

> ⚠️ **AVERTISSEMENT IMPORTANT — CADRE ACADÉMIQUE UNIQUEMENT**
>
> Ce dépôt constitue un **projet académique à vocation pédagogique, expérimentale et de recherche**. Les données utilisées sont entièrement synthétiques (générées aléatoirement via simulation numérique) et ne reflètent en aucun cas les prix réels du marché immobilier. **Ce projet n'est pas destiné à un usage commercial ni à un déploiement en production pour des clients finaux.**

## 📋 Table des matières

 1. [Présentation du projet](#1-présentation-du-projet)

 2. [Objectifs pédagogiques](#2-objectifs-pédagogiques)

 3. [Architecture des données (Dataset Synthétique)](#3-architecture-des-données-dataset-synthétique)

 4. [Méthodologie d'Analyse Exploratoire (EDA) & Pipeline ML](#4-méthodologie-danalyse-exploratoire-eda--pipeline-ml)

 5. [Principaux résultats observés](#5-principaux-résultats-observés)

 6. [Déploiement Web avec Django (`PREDIMOB` / `PRICE AI`)](#6-déploiement-web-avec-django-predimob--price-ai)

 7. [Prérequis, Installation et Lancement](#7-prérequis-installation-et-lancement)

 8. [Structure du dépôt](#8-structure-du-dépôt)

 9. [Perspectives et évolutions](#9-perspectives-et-évolutions)

10. [Auteur](#10-auteur)

## 1. Présentation du projet

**PREDIMOB** est un projet complet de Data Science de bout en bout (*end-to-end*) appliqué à une problématique de **régression supervisée** : l'estimation du prix de biens immobiliers en fonction de leurs caractéristiques intrinsèques et géographiques.

Le projet couvre deux volets complémentaires :

1. **Recherche & Modélisation (Jupyter Notebook) :** Génération d'un jeu de données contrôlé simulant des communes de la ville de Kinshasa (*Gombe, Limete, Kalamu, Ngaliema*), Analyse Exploratoire des Données (EDA), prétraitement (imputation et encodage) et entraînement d'un pipeline de régression sérialisé.

2. **Déploiement Applicatif (Django) :** Intégration du pipeline entraîné (`modele_prix_immobilier.pkl`) au sein d'une application web Django dotée de l'interface **PRICE AI**, permettant aux utilisateurs d'obtenir une estimation interactive en temps réel.

## 2. Objectifs pédagogiques

* **Simulation de données réalistes :** Générer un dataset incluant des corrélations linéaires positives et négatives, du bruit gaussien et des valeurs manquantes (`NaN`).

* **Diagnostic et Analyse Exploratoire (EDA) :** Étudier les distributions univariées, les relations bivariées et la matrice de corrélation avant tout prétraitement.

* **Ingénierie des pipelines Machine Learning :** Gérer automatiquement les valeurs manquantes (notamment l'estimation de la surface manquante via `KNNImputer` et des zones inconnues) et sérialiser le modèle avec `joblib`.

* **Mise en production locale avec Django :** Exposer le modèle prédictif via une architecture MVT (Model-View-Template) optimisée (chargement unique du modèle en mémoire au démarrage du serveur).

## 3. Architecture des données (Dataset Synthétique)

Le jeu de données comporte **300 observations** et **5 variables** :

| Variable | Type | Description | Caractéristiques / Simulation | 
| ----- | ----- | ----- | ----- | 
| **`Zone`** | Catégorielle (`object`) | Commune du bien immobilier | *Gombe* (30%), *Limete* (30%), *Kalamu* (20%), *Ngaliema* (15%), `NaN` (5%) | 
| **`Surface_m2`** | Numérique (`float64`) | Surface habitable en $m^2$ | Comprise entre $20\,m^2$ et $170\,m^2$ (avec 15 valeurs manquantes injectées) | 
| **`Nombre_Pieces`** | Numérique (`int32`) | Nombre total de pièces | Entier aléatoire entre $1$ et $5$ | 
| **`Anciennete_Ans`** | Numérique (`float64`) | Âge du bâtiment en années | Comprise entre $0$ et $20$ ans | 
| **`Prix`** *(Cible)* | Numérique (`float64`) | Valeur estimée du bien | Calculée selon l'équation linéaire ci-dessous | 

### Équation de génération du prix

La variable cible `Prix` est modélisée selon la formule mathématique suivante :

$$
\text{Prix} = (1200 \times \text{Surface\_m2}) + (5000 \times \text{Nombre\_Pieces}) - (800 \times \text{Anciennete\_Ans}) + \epsilon
$$

Où $\epsilon \sim \mathcal{N}(0, 2000^2)$ représente un bruit aléatoire gaussien simulant les fluctuations réelles du marché (état général, négociation, vis-à-vis, etc.).

## 4. Méthodologie d'Analyse Exploratoire (EDA) & Pipeline ML

Le workflow expérimental (`regressor 3 (1).ipynb`) est structuré en étapes séquentielles :

1. **Génération & Inspection structurelle (`info()`, `head()`) :** Vérification des dimensions du DataFrame ($300 \times 5$) et repérage des valeurs nulles sur `Surface_m2` (285 valeurs non-nulles) et `Zone`.

2. **Analyse Univariée (`describe()` & Histogrammes) :** Calcul des indicateurs statistiques (moyenne, écart-type, quartiles) et visualisation des distributions de `Surface_m2` et `Prix`.

3. **Analyse Bivariée :**

   * *Variable continue vs Cible :* Nuage de points (`Scatter plot`) croisant la surface et le prix.

   * *Variable catégorielle vs Cible :* Diagramme en barres (`Bar plot`) comparant le prix moyen par commune.

4. **Analyse de Corrélation :** Calcul et visualisation (`Heatmap`) des coefficients de corrélation linéaire de Pearson entre toutes les variables numériques.

5. **Prétraitement & Exportation du Pipeline :** Imputation des surfaces manquantes par plus proches voisins (`KNNImputer`), gestion de la modalité `"Inconnu"` pour `Zone`, entraînement du régresseur et exportation dans `modele_prix_immobilier.pkl`.

## 5. Principaux résultats observés

* **Forte linéarité Surface / Prix :** Le coefficient de corrélation entre `Surface_m2` et `Prix` atteint $r \approx 0.987$, confirmant que la surface est le prédicteur principal du modèle.

* **Impact secondaire des autres variables numériques :** `Nombre_Pieces` présente une corrélation positive modérée ($r \approx 0.208$) tandis que `Anciennete_Ans` affiche une corrélation négative ($r \approx -0.169$), traduisant l'effet de décote lié à la vétusté.

* **Distribution normale de la cible :** La variable `Prix` suit une distribution globalement symétrique en cloche (moyenne $\approx 122\,480$, médiane $\approx 123\,651$), favorable à l'entraînement des modèles de régression.

## 6. Déploiement Web avec Django (`PREDIMOB` / `PRICE AI`)

Le modèle entraîné est intégré dans une application web **Django** nommée **PREDIMOB** (application `mob`, interface utilisateur **PRICE AI**) permettant d'estimer le prix d'un logement en temps réel via une requête `POST`.

### Architecture Django & Inférence ML

* **Chargement optimisé au démarrage :** Dans `predmob/mob/views.py`, le pipeline `modele_prix_immobilier.pkl` est chargé une seule fois au démarrage du serveur via `joblib.load(MODEL_PATH)` afin d'éviter toute latence liée aux lectures disque à chaque requête HTTP.

* **Logique d'inférence (`prediction_prix`) :** La vue récupère les paramètres du formulaire, construit un `DataFrame` Pandas (`Zone`, `Surface_m2`, `Nombre_Pieces`, `Anciennete_Ans`) et délègue le calcul à la fonction `preparer_et_predire(df, pipeline)` définie dans `predmob/mob/ml/prediction_utils.py`.

* **Tolérance aux données manquantes en production :**

  * Si aucune commune n'est sélectionnée (*Zone inconnue*), `zone` prend la valeur `np.nan`, automatiquement traitée comme `"Inconnu"` par le pipeline.

  * Si le champ `Surface (m²)` est laissé vide, `surface` prend la valeur `np.nan` et est automatiquement imputée par le `KNNImputer` intégré au modèle.

* **Interface graphique (`PRICE AI`) :** Sélection visuelle par cartes illustrées des communes (*Gombe*, *Limete*, *Kalamu*, *Ngaliema*, *Zone inconnue*) et formulaire réactif construit avec `templates/mob/` (`layout.html`, `index.html`, `prediction.html`).

## 7. Prérequis, Installation et Lancement

### Bibliothèques requises

* Python 3.8 ou supérieur

* `django`

* `numpy`

* `pandas`

* `scikit-learn`

* `joblib`

* `matplotlib` / `seaborn` / `jupyter` *(pour l'exploration dans le notebook)*

### Installation et démarrage du serveur Django

```
# 1. Cloner le dépôt
git clone https://github.com/projet-utilisateur/PREDIMOB.git
cd PREDIMOB

# 2. Créer et activer l'environnement virtuel (Windows)
python -m venv .venv
.venv\Scripts\activate

# 3. Se placer dans le répertoire contenant manage.py et installer les dépendances
cd predmob
pip install -r requirements.txt

# 4. Appliquer les migrations et démarrer le serveur local
python manage.py migrate
python manage.py runserver

```

Une fois le serveur actif, ouvrir **`http://127.0.0.1:8000`** dans un navigateur web pour utiliser l'interface **PRICE AI**.

## 8. Structure du dépôt

```
PREDIMOB/
├── .venv/                                  # Environnement virtuel Python
├── predmob/
│   ├── manage.py                           # Utilitaire en ligne de commande Django
│   ├── requirements.txt                    # Dépendances Python du projet
│   ├── db.sqlite3                          # Base de données SQLite locale
│   ├── predmob/                            # Configuration globale du projet Django (settings, urls, wsgi)
│   └── mob/                                # Application principale PREDIMOB (PRICE AI)
│       ├── ml/
│       │   ├── modele_prix_immobilier.pkl  # Pipeline ML entraîné et sérialisé
│       │   ├── prediction_utils.py         # Fonctions de préparation des données et d'inférence
│       │   └── regressor 3 (1).ipynb       # Notebook Jupyter (EDA, modélisation et export .pkl)
│       ├── static/
│       │   └── mob/img/                    # Visuels des communes (gombe.jpg, limete.jpg, kalamu.png, ngaliema.jpg)
│       ├── templates/mob/
│       │   ├── index.html                  # Page d'accueil
│       │   ├── layout.html                 # Gabarit HTML de base
│       │   └── prediction.html             # Interface PRICE AI (formulaire et affichage du résultat)
│       ├── admin.py
│       ├── apps.py
│       ├── forms.py
│       ├── models.py
│       ├── services.py
│       ├── tests.py
│       ├── urls.py                         # Routage des URLs de l'application mob
│       └── views.py                        # Vue prediction_prix et chargement du pipeline
└── README.md                               # Documentation complète du projet

```

## 9. Perspectives et évolutions

Dans la continuité de ce travail académique, les prochaines étapes d'amélioration consisteront à :

* **Comparer plusieurs familles d'algorithmes :** Évaluer les performances ($R^2$, $RMSE$, $MAE$) entre la Régression Linéaire Multiple, Ridge, Lasso et des méthodes ensemblistes (*Random Forest*, *Gradient Boosting*).

* **Historique des estimations :** Persister les requêtes et prédictions utilisateurs en base de données via `models.py` et les exposer dans l'interface d'administration Django.

* **Exposition d'une API REST :** Ajouter un endpoint JSON (via *Django REST Framework* ou `JsonResponse`) pour permettre l'interrogation du modèle par des applications tierces.

## 10. Auteur

* **Dimitri Malula** *(MAND MALULA)* — Étudiant en Informatique (Spécialisation Intelligence Artificielle).

* *Projet réalisé dans un cadre strictement universitaire et de recherche.*