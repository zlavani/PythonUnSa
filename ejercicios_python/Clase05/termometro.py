# -*- coding: utf-8 -*-
"""
Created on Tue Sep  7 11:43:15 2021

@author: loren
"""
#%%  5.6
def gaussiana():
    temp = []
    for i in range(99):
        temperatura = random.normalvariate(37.5,0.2)
        temp.append(temperatura)
        # print(f'{temperatura:.2f}', end=', ')
    
    print('Maximo', f'{max(temp):.2f}')
    print('Minimo',f'{min(temp):.2f}')
    print('Promedio',f'{sum(temp)/99:.2f}')
    temp.sort()
    print('Mediana',f'{temp[50]:.2f}')


#%%  5.8
import random 
import numpy as np
def temperaturas(n):
    temp = []
    for i in range(n):
        temperatura = random.normalvariate(37.5,0.2)
        temp.append(temperatura)

    print('Maximo', f'{max(temp):.2f}')
    print('Minimo',f'{min(temp):.2f}')
    print('Promedio',f'{sum(temp)/99:.2f}')
    temp.sort()
    print('Mediana',f'{temp[50]:.2f}')

    np.save('../Data/temperaturas', temp)

    

#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('Ejercicio 5.6\n')
    gaussiana()
    print('\n')
    print('Ejercicio 5.8\n')
    temperaturas(999)
    ejecutar("Se ejecuto tu programa")