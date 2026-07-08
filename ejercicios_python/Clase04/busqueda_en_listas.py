# -*- coding: utf-8 -*-
"""
Created on Fri Aug 27 12:35:11 2021

@author: loren
"""

#%% 4.3
def buscar_u_elemento(lista, elemento):
    '''Si e está en la lista devuelve su posición, de lo contrario devuelve -1.
    '''
    pos = -1  # comenzamos suponiendo que e no está
    i = 0     
    for z in lista:  # recorremos los elementos de la lista
        if z == elemento:   # si encontramos a e
            pos = i  # guardamos su posición
        i += 1       
    return pos




#%% 4.3
def buscar_n_elemento(lista, elemento):
    '''Reciba una lista y un elemento y devuelva la cantidad de veces que aparece el elemento en la lista. 
    '''
    i = 0     
    cantidad = 0
    for z in lista:  # recorremos los elementos de la lista
        if z == elemento:   # si encontramos a e
            cantidad += 1
        i += 1       
    return cantidad

#%% Probando las funciones

"""U elemento"""
# print(buscar_u_elemento([1,2,3,2,3,4],1))

# print(buscar_u_elemento([1,2,3,2,3,4],2))

# print(buscar_u_elemento([1,2,3,2,3,4],3))

# print(buscar_u_elemento([1,2,3,2,3,4],5))

"""N elemento"""
# print(buscar_n_elemento([1,2,3,2,3,4],1))

# print(buscar_n_elemento([1,2,3,2,3,4],2))

# print(buscar_n_elemento([1,2,3,2,3,4],3))

# print(buscar_n_elemento([1,2,3,2,3,4],5))
    
#%% 4.4 maximo
def maximo(lista):
    '''Devuelve el máximo de una lista, la lista debe ser no vacía y de números positivos.
    '''
    # m guarda el máximo de los elementos a medida que recorro la lista. 
    m = lista[0] # Lo inicializo en el primer elemento
    for e in lista: # Recorro la lista y voy guardando el mayor
        if e > m:
            m = e
    return m

#%% Probando funcion
"""Maximo"""
# print(maximo([1,2,7,2,3,4]))

# print(maximo([1,2,3,4]))

# print(maximo([-5,4]))

# print(maximo([0,-2,-3]))

#%% 4.4 minimo
def minimo(lista):
    '''Devuelve el minimo de una lista, la lista debe ser no vacía.
    '''
    # m guarda el minimo de los elementos a medida que recorro la lista. 
    m = lista[0] # Lo inicializo en el primer elemento
    for e in lista: # Recorro la lista y voy guardando el menor
        if e < m:
            m = e
    return m
#%% Probando funcion
"""Minimo"""    
# print(minimo([1,2,7,2,3,4]))

# print(minimo([1,2,3,4]))

# print(minimo([-5,4]))

# print(minimo([0,-2,-3]))
