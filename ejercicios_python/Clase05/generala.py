# -*- coding: utf-8 -*-
"""
Created on Tue Sep  7 11:42:52 2021

@author: loren
"""

#%%
import random
from collections import Counter
def tirada_generala():
    """Devuelve lista con 5 numeros, representando un dado"""
    tirada=[]
    for i in range(5):
        tirada.append(random.randint(1,6)) 
    
    return tirada

def es_generala(tirada):
    """Devuelve True si obtuviste generala"""
    if len(set(tirada)) == 1:
        return True
    else:
        return False

def generala_tiradas(tiradas):
    """Genera una tirada y luego hace 2 tiradas mas de los dados no similares"""
    tirada = tirada_generala()
    for j in range(tiradas-1):

        tenencias = Counter()
        for s in tirada:
            tenencias[s] = tirada.count(s)
        numero_ganador = tenencias.most_common(1)[0][0]
        for i in range(len(tirada)):
            if tirada[i] != numero_ganador:
                tirada[i] = random.randint(1,6)

    return tirada


def prob_generala(N):
    """Calcula la probabilidad"""
    G = sum([es_generala(generala_tiradas(3)) for i in range(N)])
    prob = G/N
    print(f'Tiré {N} veces, de las cuales {G} saqué generala')
    print(f'Podemos estimar la probabilidad de sacar generala servida mediante {prob:.6f}.')




#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('Ejercicio 5.2\n')
    prob_generala(1000)
    ejecutar("Se ejecuto tu programa")