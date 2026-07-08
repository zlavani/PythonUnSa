# -*- coding: utf-8 -*-
"""
Created on Fri Aug 27 12:46:18 2021

@author: loren
"""

#%% 4.5 Invertir 
def invertir_lista(lista):
    invertida = [0]*len(lista)
    print(lista)
    long = len(lista) -1
    for e in lista: # Recorro la lista
        invertida[long] = e
        print(long, invertida)
        long-= 1
    return invertida

#%% Probando la funcion
    
# invertir_lista([1, 2, 3, 4, 5])
# invertir_lista( ['Bogotá', 'Rosario', 'Santiago', 'San Fernando', 'San Miguel'])
