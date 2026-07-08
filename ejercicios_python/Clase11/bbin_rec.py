# -*- coding: utf-8 -*-
"""
Created on Sat Oct 23 17:21:45 2021

@author: loren
"""


def bbinaria_rec(lista, e):
    res = None
    if len(lista) == 0:
        res = False
    elif len(lista) == 1:
        res = lista[0] == e
    else:
        medio = len(lista)//2
        if e < lista[medio]:
            return bbinaria_rec(lista[:medio], e)
        elif e >= lista[medio]:
            return bbinaria_rec(lista[medio:], e)
                
    return res

#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 11.13 \n')  
    print(bbinaria_rec([1,2,3,5,6,7,8,9,10],10))     
    ejecutar("\nSe ejecuto tu programa")    
   