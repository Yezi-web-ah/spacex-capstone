# SpaceX Falcon 9 – Prédiction de l'atterrissage du premier étage

Projet final du cours **IBM Applied Data Science Capstone** (Coursera).

**Problème :** SpaceX propose des lancements Falcon 9 à environ 62 M$, contre plus de 165 M$ chez ses concurrents, grâce à la réutilisation du premier étage. Prédire si le premier étage va atterrir permet d'estimer le coût d'un lancement.

## Contenu du dépôt

| # | Fichier | Étape |
|---|---------|-------|
| 1 | `1_jupyter-labs-spacex-data-collection-api.ipynb` | Collecte des données via l'API SpaceX |
| 2 | `2_jupyter-labs-webscraping.ipynb` | Web scraping de Wikipedia (BeautifulSoup) |
| 3 | `3_labs-jupyter-spacex-Data-wrangling.ipynb` | Nettoyage des données, création de la variable `Class` |
| 4 | `4_jupyter-labs-eda-sql-coursera_sqllite.ipynb` | Analyse exploratoire avec SQL (SQLite) |
| 5 | `5_jupyter-labs-eda-dataviz.ipynb` | Analyse exploratoire par la visualisation, one-hot encoding |
| 6 | `6_lab_jupyter_launch_site_location.ipynb` | Carte interactive Folium des sites de lancement |
| 7 | `7_spacex_dash_app.py` | Tableau de bord Plotly Dash |
| 8 | `8_SpaceX_Machine_Learning_Prediction_Part_5.ipynb` | Classification : régression logistique, SVM, arbre de décision, KNN |

## Résultats principaux

- 90 lancements Falcon 9, taux de réussite de l'atterrissage : **67 %**
- Le taux de réussite passe de 0 % (2010-2013) à 84 % (2020)
- **KSC LC-39A** est le site le plus performant (77 % de réussite)
- Meilleur modèle : **KNN**, 83,33 % de précision sur le jeu de test

## Exécution

```bash
pip install pandas numpy requests beautifulsoup4 matplotlib seaborn scikit-learn folium jupyter ipython-sql dash plotly
jupyter notebook
python 7_spacex_dash_app.py   # puis ouvrir http://127.0.0.1:8050
```

Données : API SpaceX v4, Wikipedia, jeux de données IBM Skills Network.
