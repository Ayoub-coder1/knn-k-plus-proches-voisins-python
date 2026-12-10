# Créé par inssi2, le 17/05/2022 en Python 3.7

import pandas
import matplotlib.pyplot as plt
## Affichage du jeu de données
individus=pandas.read_csv("donnée_acheteur_suv.csv")
x=individus.loc[:,"Age"]
y=individus.loc[:,"Salaire"]
lab=individus.loc[:,"acheteur"]
plt.axis('equal')
plt.scatter(x[lab == 0], y[lab == 0], color='g', label='non acheteur')
plt.scatter(x[lab == 1], y[lab == 1], color='r', label='acheteur')
# placer le nouvel individu
plt.scatter(33,28.5,color='b', label='inconnu')
plt.legend()
plt.show()
import csv
jeuDeDonnees=[]
with open("donnée_acheteur_suv.csv",newline="") as csvfile:
    lignes=csv.reader(csvfile,delimiter=",")
    print(lignes)
    for l in lignes:
        jeuDeDonnees.append((l))

jeuDeDonnees.pop(0)
print(jeuDeDonnees)
from math import *
def distance(indA:list,indB:list):
    xA=float(indA[0])
    yA=float(indA[1])
    xB=float(indB[0])
    yB=float(indB[1])
    d=sqrt((xB-xA)**2+(yB-yA)**2)
    return d

def tri(ind:list):
    return ind[0]

def plus_proches_voisins(indN:list,jeuDeDonnees,k:int):
    L_dist_classe=[]
    for ind in jeuDeDonnees:
        d=distance(indN,ind)
        L_dist_classe.append([d,ind[2]])
    L_dist_classe=sorted(L_dist_classe,key=tri)
    return L_dist_classe[0:k]


def prediction(indN:list,jeuDeDonnees,k:int):
    knn=plus_proches_voisins(indN,jeuDeDonnees,k)
    A=0
    for ind in knn:
        if ind[1]=='0':
            A+=1
    C=k-A
    if A>C:
        return '0'
    else:
        return '1'

