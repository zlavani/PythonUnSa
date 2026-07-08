# -*- coding: utf-8 -*-
"""
Created on Tue Sep  7 11:43:52 2021

@author: loren
"""

#%% 
import matplotlib.pyplot as plt
import numpy as np

def leer_parque(nombre_archivo):
    import csv
    f = open(nombre_archivo, encoding="utf8")
    rows = csv.reader(f)
    headers = next(rows)
    arbolado_total=[]
    for n_fila, fila in enumerate(rows, start=1):
        record = dict(zip(headers, fila))
        arbolado_total.append(record)
    return arbolado_total

def medidas_de_especies(especies,arboleda):
    dict_final = { especie:[arbol for arbol in arboleda if arbol['nombre_com'] == especie] for especie in especies }
    return dict_final


def ej_5_25():    
    arboleda = leer_parque('../Data/arbolado.csv')
    A =[float(arbol['altura_tot']) for arbol in arboleda if arbol['nombre_com'] == 'Jacarandá']
    plt.hist(A,bins=30)
    plt.show()
    
def ej_5_26():    
    arboleda = leer_parque('../Data/arbolado.csv')    
    h =[float(arbol['altura_tot']) for arbol in arboleda if arbol['nombre_com'] == 'Jacarandá']
    h1= np.array(h)
    d =[float(arbol['diametro']) for arbol in arboleda if arbol['nombre_com'] == 'Jacarandá']
    d1= np.array(d)
    
    plt.scatter(d1,h1, c = 'r', alpha = 0.5)
    plt.xlabel("diametro (cm)")
    plt.ylabel("alto (m)")
    plt.title("Relación diámetro-alto para Jacarandás")    
    plt.show()

def ej_5_27(especie,color):
    arboleda = leer_parque('../Data/arbolado.csv')    
    especies = ['Eucalipto', 'Palo borracho rosado', 'Jacarandá']
    medidas = medidas_de_especies(especies, arboleda)

    h =[float(arbol['altura_tot']) for arbol in medidas[especie]]
    h1= np.array(h)
    d =[float(arbol['diametro']) for arbol in medidas[especie]]
    d1= np.array(d)
    plt.scatter(d1,h1, c = color, alpha = 0.5)
    plt.xlim(0,30) 
    plt.ylim(0,100) 
    plt.xlabel("diametro (cm)")
    plt.ylabel("alto (m)")
    plt.title(f"Relación diámetro-alto para {especie}")




#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('Ejercicio 5.25\n')
    ej_5_25() # ejecuta el 5.25

    print('Ejercicio 5.26\n')
    ej_5_26() # ejecuta el 5.25
    
    print('Ejercicio 5.27\n')
    ej_5_27('Eucalipto','r')
    ej_5_27('Palo borracho rosado','g')
    ej_5_27('Jacarandá','b')

    print('\n')
    
    ejecutar("\nSe ejecuto tu programa")