# -*- coding: utf-8 -*-
"""
Created on Sat Oct 23 17:21:45 2021

@author: loren
"""


def medidas_hoja_A(N):
    res = None

    def medidas_hoja_A_aux(N, lista,hoj):
        if N>0: #Donde hacemos la recursion
            lista[1] = hoja[1]//2
            lista.reverse()
            hoj += 1
            return medidas_hoja_A_aux(N-1,lista,hoj)
        elif N == 0:    # llegamos al final de la recursion
            return lista,hoj
        
    hoja= [841,1189] # defino la lista inical de valores AyL
    if N == 0:
        res =(841,1189)    
    else:
        hoj = 0
        res,numerohoja = medidas_hoja_A_aux(N,hoja,hoj)
        
    print(f'Has elegido una hoja A{numerohoja} que tiene las siguiente especificaciones:')
    print('Ancho y Largo (mm)')
    return tuple(res)

#%% 
    
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 11.13 \n')  
    print(medidas_hoja_A(4))    
    ejecutar("\nSe ejecuto tu programa")