# -*- coding: utf-8 -*-
"""
Created on Fri Aug 27 14:17:06 2021

@author: loren
"""

#%% 4.6 Propagar
def propagar(lista):
    # propagada = [0]*len(lista)
    for e in range(len(lista)-1): # Recorro la lista
        # print(e, lista[e])
        if lista[e] == 1 and lista[e+1] == 0:
            # print("cumplo")
            lista[e]=1
            lista[e+1] = 1

    for e in range(len(lista)-1,0,-1): # Recorro la lista
        # print(e)
        # print(e, lista[e])
        if lista[e] == 1 and lista[e-1] == 0:
            # print("cumplo")
            lista[e]=1
            lista[e-1] = 1


    return lista


#%% Probando Propagar (descomentar para probar)
# bprevio = [ 0, 0, 0,-1, 1, 0, 0, 0,-1, 0, 1, 0, 0]

# print('Pre ',bprevio)
# b = propagar(bprevio)
# print('Post',b)

# cprevio = [ 0, 0, 0, 1, 0, 0]
# print('Pre ',cprevio)
# c = propagar(cprevio)
# print('Post',c)