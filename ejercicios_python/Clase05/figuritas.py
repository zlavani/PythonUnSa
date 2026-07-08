# -*- coding: utf-8 -*-
"""
Created on Tue Sep  7 11:43:42 2021

@author: loren
"""


#%% 5.10 al
import random 
import numpy as np
import matplotlib.pyplot as plt

def crear_album(figus_total):
    return [0]*figus_total

# crear_album(10)

def album_incompleto(A):
    if 0 in A:
        return True
    else:
        return False

# figus_total = 10
# A = crear_album(figus_total)
# album_incompleto(A)


def comprar_figu(figus_total):
    return random.randint(0,figus_total)
# comprar_figu(figus_total)

def cuantas_figus(figus_total):
    album = crear_album(figus_total)
    figus = 0
    while album_incompleto(album):
        figu = comprar_figu(figus_total-1)
        album[figu] = 1 
        figus += 1
    return figus

def ej5_14(figus, cantidad_veces):
    myn = [cuantas_figus(figus) for s in range(cantidad_veces)]
    return np.mean(myn)

def ej5_15(figus, cantidad_veces):
    myn = [cuantas_figus(figus) for s in range(cantidad_veces)]
    np.save('../Data/Figuritas.npy', myn)
    return np.mean(myn)

def comprar_paquete(figus_total,total_paquete):
    return [comprar_figu(figus_total-1) for s in range(total_paquete)]

def cuantos_paquetes(figus_total,figus_paquete=5):
    album = crear_album(figus_total)
    paquetes = 0
    while album_incompleto(album):
        paq = comprar_paquete(figus_total,figus_paquete)
        for i in paq: 
            album[i] = 1
        paquetes += 1
    return int(paquetes)

def ej5_19(figus, figus_paq ,cantidad_veces):
    myn = [cuantos_paquetes(figus,figus_paq) for s in range(cantidad_veces)]
    np.save('../Data/Figuritas_paquetes.npy', myn)
    return np.mean(myn)

def ej5_20y21(figus, figus_paq ,cantidad_veces):
    lista = [cuantos_paquetes(figus,figus_paq) for s in range(cantidad_veces)]
    n_paquetes_hasta_llenar=np.array(lista)
    print(f"La probabilidad de llenar el album con 850 paquetes es de {(n_paquetes_hasta_llenar <= 850).sum()}%")

    plt.hist(lista,bins=30)
    plt.show()
    

def ej5_22(figus, figus_paq ,cantidad_veces):
    lista = [cuantos_paquetes(figus,figus_paq) for s in range(cantidad_veces)]

    total_paq= np.array(lista)
    proba = 0
    paquetes = 0
    while proba <= 90:
        proba = (total_paq <= paquetes).sum()
        paquetes += 1
    print('Total de paquetes para una probabilidad del 90% es de:',paquetes)

    
#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('Ejercicio 5.14\n')
    print(f'   El promedio fue de {ej5_14(6,1000)}')
    
    print('\n')
    print('Ejercicio 5.15')
    print(f'   El promedio fue de {ej5_15(670,1000)}') # Ejecuta el 5.15
    
    
    print('Ejercicio 5.19')
    print(f'   El promedio fue de {ej5_19(670,5,100)}') # ejecuta el 5.19
    
    
    print('Ejercicio 5.20')
    ej5_20y21(670,5,100) # ejecuta el 5.20
    
    print('Ejercicio 5.22')
    ej5_22(670,5,100) # ejecuta el 5.22
    
    ejecutar("\nSe ejecuto tu programa")