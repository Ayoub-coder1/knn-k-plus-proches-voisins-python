# k plus proches voisins (k-NN) en Python

Implémentation à la main de l'algorithme des **k plus proches voisins**, sans bibliothèque de machine learning, pour prédire si une personne va acheter un SUV à partir de son âge et de son salaire. Projet personnel réalisé en 2022.

## Contenu

| Fichier | Rôle |
|---|---|
| `KNN_SUV.py` | Prédit si une personne va acheter un SUV à partir de son âge et de son salaire. Affiche aussi le jeu de données avec Matplotlib. |
| `donnée_acheteur_suv.csv` | Jeu de données utilisé par `KNN_SUV.py` (âge, salaire, acheteur 0/1). |

## Principe

1. Calcul de la **distance euclidienne** entre le nouvel individu et chaque individu connu.
2. Tri des individus par distance et sélection des **k plus proches**.
3. **Vote majoritaire** : la classe la plus représentée parmi ces k voisins est la prédiction.

## Lancer le projet

```bash
pip install pandas matplotlib
python KNN_SUV.py
```

Puis, dans la console Python :

```python
prediction([33, 28.5], jeuDeDonnees, 3)   # renvoie '0' (non acheteur) ou '1' (acheteur)
```

## Technologies

Python · pandas · Matplotlib · module `csv`

## Auteur

- Ayoub INSSI
