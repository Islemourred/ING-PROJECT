# Profilage et typologie de joueurs de football

Projet d'analyse exploratoire de données, Master 1 Informatique.

Groupe 6 : Ourred Islem Charaf Eddine, Abdellah Es Souaidi, Chemseddine A Guerinik, Abdelbasset Dehmani et Mohamed El Mehdi Marhfour.

Ce projet cherche des profils de jeu chez les joueurs de football à partir des statistiques du jeu FIFA 21. Il trouve des joueurs atypiques et des joueurs proches d'un joueur connu mais moins chers. Un dashboard permet de tout explorer.

## Installation

Il faut Python 3.11 ou plus. Dans le dossier du projet, lancez :

```
pip install -r requirements.txt
```

## Données

Téléchargez le jeu de données sur Kaggle : https://www.kaggle.com/datasets/stefanoleone992/fifa-21-complete-player-dataset

Mettez le fichier `players_21.csv` dans le dossier `dataset`. Le chemin doit être `dataset/players_21.csv`.

## Exécution

Ouvrez et lancez tout le notebook `analyse.ipynb`. Vous pouvez aussi le lancer en une commande :

```
jupyter nbconvert --to notebook --execute --inplace analyse.ipynb
```

Le notebook crée les fichiers `data/joueurs_propres.csv` et `data/joueurs_resultats.csv`, et toutes les images dans le dossier `figures`.

Ensuite, lancez le dashboard :

```
streamlit run app.py
```

Le dashboard s'ouvre dans le navigateur à l'adresse http://localhost:8501.

## Contenu du dossier

`analyse.ipynb` contient tout le travail : nettoyage, ACP, analyse discriminante, comparaison de la séparation des postes entre ACP et analyse discriminante, clustering, joueurs atypiques et leurs axes, profils par tranche de valeur et d'âge, et biais.

`app.py` est le dashboard. On peut filtrer par poste, championnat, âge et budget, voir la projection des joueurs, chercher les joueurs les plus proches d'un joueur (avec une carte qui place ces voisins sur le nuage de tous les joueurs filtrés), et comparer les profils avec les postes.

`figures` contient les graphiques utilisés dans le rapport et la présentation.

`livrables` contient le rapport, la présentation et le script de la soutenance.
