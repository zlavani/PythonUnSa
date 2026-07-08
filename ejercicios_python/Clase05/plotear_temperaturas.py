# -*- coding: utf-8 -*-
"""
Created on Tue Sep  7 11:43:25 2021

@author: loren
"""


#%%  5.9

import numpy as np
import matplotlib.pyplot as plt

def graf_temperaturas():
    temperaturas = np.load('../Data/Temperaturas.npy')
    plt.hist(temperaturas,bins=25)
    plt.show()

    

#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('Ejercicio 5.9\n')
    graf_temperaturas()
    print('\n')

    ejecutar("Se ejecuto tu programa")