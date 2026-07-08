# -*- coding: utf-8 -*-
"""
Created on Mon Aug 23 17:16:30 2021

@author: loren
"""

#%% 3.17
# Ejercicio 3.17. Función tablasmult()
def tabla_mult():
    guion = '-------------------------------------'
    espacio = ''
    import numpy as np
    numeros = np.arange(0,10, 1).tolist()
    print(f'{espacio:>8s}{numeros[0]}{numeros[1]:>3}{numeros[2]:>3}{numeros[3]:>3}{numeros[4]:>3}{numeros[5]:>3}{numeros[6]:>3}{numeros[7]:>3}{numeros[8]:>3}{numeros[9]:>3}')
    print(guion)
    for i in numeros:
        # print(f'{espacio:>4s}')
        print(f'{i:>3}:{numeros[0]*i:>5}{numeros[1]*i:>3}{numeros[2]*i:>3}{numeros[3]*i:>3}{numeros[4]*i:>3}{numeros[5]*i:>3}{numeros[6]*i:>3}{numeros[7]*i:>3}{numeros[8]*i:>3}{numeros[9]*i:>3}')
    # print('\n')
    print(guion)

tabla_mult()
