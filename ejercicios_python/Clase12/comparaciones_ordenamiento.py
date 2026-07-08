# -*- coding: utf-8 -*-
"""
Created on Tue Nov  2 15:42:09 2021

@author: loren
"""

#%% Seleccion
def ord_seleccion(lista):
    """Ordena una lista de elementos según el método de selección.
       Pre: los elementos de la lista deben ser comparables.
       Post: la lista está ordenada."""

    # posición final del segmento a tratar
    n = len(lista) - 1
    comparaciones = 0
    # mientras haya al menos 2 elementos para ordenar
    while n > 0:
        # posición del mayor valor del segmento
        comparaciones += n-0
        pos_maximo = buscar_max(lista, 0, n)

        # intercambiar el valor que está en p con el valor que
        # está en la última posición del segmento
        # print("DEBUG: ", pos_maximo, n, lista)
        lista[pos_maximo], lista[n] = lista[n], lista[pos_maximo]
        # print("DEBUG: ", pos_maximo, n, lista)

        # reducir el segmento en 1
        n = n - 1

    return comparaciones

def buscar_max(lista, a, b):
    """Devuelve la posición del máximo elemento en un segmento de
       lista de elementos comparables.
       La lista no debe ser vacía.
       a y b son las posiciones inicial y final del segmento"""

    pos_max = a
    for i in range(a + 1, b + 1):
        if lista[i] > lista[pos_max]:
            pos_max = i
    return pos_max


#%%

def ord_insercion(lista):
    """Ordena una lista de elementos según el método de inserción.
       Pre: los elementos de la lista deben ser comparables.
       Post: la lista está ordenada."""
    comparaciones = 0
    for i in range(len(lista) - 1):
        # Si el elemento de la posición i+1 está desordenado respecto
        # al de la posición i, reubicarlo dentro del segmento [0:i]
        # comparaciones += 1 # deberia ser asi o algo similar
        if lista[i + 1] < lista[i]:
            comparaciones+= len(lista[0:i+1]) # deberia ser asi o algo similar
            comparaciones += 2 # slack?
            

            reubicar(lista, i + 1)
            
        # print("DEBUG: ", lista)
    return comparaciones

def reubicar(lista, p):
    """Reubica al elemento que está en la posición p de la lista
       dentro del segmento [0:p-1].
       Pre: p tiene que ser una posicion válida de lista."""
    v = lista[p]

    # Recorrer el segmento [0:p-1] de derecha a izquierda hasta
    # encontrar la posición j tal que lista[j-1] <= v < lista[j].
    j = p
    while j > 0 and v < lista[j - 1]:
        # Desplazar los elementos hacia la derecha, dejando lugar
        # para insertar el elemento v donde corresponda.
        lista[j] = lista[j - 1]
        j -= 1

    lista[j] = v
    # return  v, comparaciones

#%%
    
def ord_burbujeo(lista):
       repeticion = len(lista)
       comparaciones = 0
       while repeticion > 0:
           for i in range(len(lista) - 1):
               # comparaciones+=1 # deberia ser asi
               if lista[i + 1] < lista[i]:
                   lista[i],lista[i+1]=lista[i+1],lista[i] 
                   comparaciones+=1 # para que de como esta en slack
           repeticion -= 1
       return comparaciones   
   
    
    
#%%
import random
import matplotlib.pyplot as plt
def generar_lista(N):
    return random.sample(range(1, 1000), N)


def experimento(N, k):
    selec = []
    inser = []
    bur = []
    
    for i in range(k):
        lista = generar_lista(N)
        selec.append(ord_seleccion(lista.copy()))
        inser.append(ord_insercion(lista.copy()))
        bur.append(ord_burbujeo(lista.copy()))
    
    return (sum(selec)/k,sum(inser)/k,sum(bur)/k)
    
# print(experimento(10,2))    
    
def experimento_vectores(nmax):
    selec = []
    inser = []
    bur = []
    largos = []
    for i in range(nmax):
        # print(i+1)
        l = generar_lista(i)
        # print(l)
        largos.append(i)
        selec.append(ord_seleccion(l.copy()))
        inser.append(ord_insercion(l.copy()))
        bur.append(ord_burbujeo(l.copy()))
    plt.plot(largos, selec, label='Seleccin')
    plt.plot(largos, inser,linestyle="-.", label='Insercion')
    plt.plot(largos, bur,label='Burbujeo')
    plt.legend()
    plt.show()
    
#%%
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 12.7 \n')  
    print(experimento_vectores(10))    
    ejecutar("\nSe ejecuto tu programa")
    
#%%

import timeit as tt
import numpy as np

tt.timeit('"-".join(str(n) for n in range(100))', number = 1)


listas = []
for N in range(1, 256):
    listas.append(generar_lista(N))
    
def experimento_timeit_seleccion(listas, num):
    """
    Realiza un experimento usando timeit para evaluar el método
    de selección para ordenamiento de listas
    con las listas pasadas como entrada
    y devuelve los tiempos de ejecución para cada lista
    en un vector.
    El parámetro 'listas' debe ser una lista de listas.
    El parámetro 'num' indica el número de veces que repite el ordenamiento para cada lista.
    """
    tiempos_seleccion = []

    global lista

    for lista in listas:

        # evalúo el método de selección
        # en una copia nueva para cada iteración
        tiempo_seleccion = tt.timeit('ord_seleccion(lista.copy())', number = num, globals = globals())

        # guardo el resultado
        tiempos_seleccion.append(tiempo_seleccion)

    # paso los tiempos a arrays
    tiempos_seleccion = np.array(tiempos_seleccion)

    return tiempos_seleccion

tiempos_seleccion = experimento_timeit_seleccion(listas, 100)
plt.plot(tiempos_seleccion)    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    