# -*- coding: utf-8 -*-
"""
Created on Wed Nov  3 11:57:31 2021

@author: loren
"""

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
 
    # mientras haya al menos 2 elementos para ordenar
    while n > 0:
        # posición del mayor valor del segmento

        pos_maximo = buscar_max(lista, 0, n)

        # intercambiar el valor que está en p con el valor que
        # está en la última posición del segmento
        lista[pos_maximo], lista[n] = lista[n], lista[pos_maximo]
        
        # reducir el segmento en 1
        n = n - 1

    return lista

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

    for i in range(len(lista) - 1):
        # Si el elemento de la posición i+1 está desordenado respecto
        # al de la posición i, reubicarlo dentro del segmento [0:i]
        # comparaciones += 1 # deberia ser asi o algo similar
        if lista[i + 1] < lista[i]:
            reubicar(lista, i + 1)
    return lista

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
import timeit as tt
import random
import matplotlib.pyplot as plt
def generar_lista(N):
    return random.sample(range(1, 1000), N)


def generar_listas(Nmax):
    listas = []
    for i in range(Nmax):
        listas.append(generar_lista(i))
    return listas
    
def experimento_timeit(Nmax):
    selec = []
    inser = []
    bur = []
    largos = []
    listas = generar_listas(Nmax)
    for lista in listas:
        # print(i+1)
        largos.append(len(lista))        
        # print(i)

        selec.append(tt.timeit('ord_seleccion(lista.copy())', number = 100, globals = globals()))
        inser.append(tt.timeit('ord_insercion(lista.copy())', number = 100, globals = globals()))
        bur.append(tt.timeit('ord_burbujeo(lista.copy())', number = 100, globals = globals()))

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
    print(experimento_timeit(100))    
    ejecutar("\nSe ejecuto tu programa")
    

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    