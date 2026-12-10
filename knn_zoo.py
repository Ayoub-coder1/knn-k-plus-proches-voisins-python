# Créé par inssi2, le 19/05/2022 en Python 3.7
import csv
categories=["mammifére", "oiseau", "reptile", "poisson", "amphibien", "insecte", "crustacé"]
zoo=[]
with open('zoo.csv',newline="r") as csvfile:
    lignes=csv.reader(csvfile,delimiter=",")
    for l in lignes:
        zoo.append((l))


from math import *
def distance(indA:list,indB:list):
    s=0
    for i in range(1,len(indA)-1):
        s+=(float(indA[i])-float(indB[i]))**2
    d=sqrt(s)
    return d


def plus_proches_voisins(indN:list,zoo,k:int):
    L_dist_classe=[]
    for ind in zoo:
        d=distance(indN,ind)
        L_dist_classe.append([d,ind[-1]])
    L_dist_classe=sorted(L_dist_classe,key=tri)
    return L_dist_classe[0:k]


def tri(ind:list):
    return ind[1]


def prediction(indN:list,zoo,k:int):
    knn=plus_proches_voisins(indN,zoo,k)
    A=0
    B=0
    C=0
    D=0
    E=0
    F=0
    G=0
    for ind in knn:
        if ind[-1]=='1':
            A+=1
        elif ind[-1]=='2':
            B+=1
        elif ind[-1]=='3':
            C+=1
        elif ind[-1]=='4':
            D+=1
        elif ind[-1]=='5':
            E+=1
        elif ind[-1]=='6':
            F+=1
        else:
            G+=1
    count_classe=[[1,A],[2,B],[3,C],[4,D],[5,E],[6,F],[7,G]]
    count_classe=sorted(count_classe,key=tri)
    clas=count_classe[-1][0]

    return categories[clas-1]


