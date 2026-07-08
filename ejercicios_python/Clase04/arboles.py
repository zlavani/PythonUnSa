# -*- coding: utf-8 -*-
"""
Created on Fri Aug 27 14:17:06 2021

@author: loren
"""

#%% 4.15 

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

# arboleda = leer_parque('../Data/arbolado.csv')
# print(arboleda[1])

#%% 4.16  Lista de altos de Jacarandá
""" Usando comprensión de listas y la variable arboleda podés por ejemplo armar 
    la lista de la altura de los árboles. """
def altura_arboles(arboleda):
    alt = [float(arbol['altura_tot']) for arbol in arboleda]
    return alt 

def altura_especie(arboleda, especie):
    alt = [float(arbol['altura_tot']) for arbol in arboleda if arbol['nombre_com'] == especie]
    return alt

#%% 4.17: Lista de altos y diámetros de Jacarandá
"""En el ejercicio anterior usaste una sola linea para seleccionar las alturas de los Jacarandás en 
    parques porteños. 
    Ahora te proponemos que armes una nueva lista que tenga pares (tuplas de longitud 2) 
    conteniendo no solo el alto sino también el diámetro de cada Jacarandá en la lista. """
def lista_alto_diam(arboleda, especie):
    H =[float(arbol['altura_tot']) for arbol in arboleda if arbol['nombre_com'] == 'Jacarandá']
    D =[float(arbol['diametro']) for arbol in arboleda if arbol['nombre_com'] == 'Jacarandá']
    tupler = list(zip(H,D)) 
    return tupler


#%% 

def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    nombre_archivo = '../Data/arbolado.csv'
    arboleda = leer_parque(nombre_archivo)
    lista_altura_arboles = altura_arboles(arboleda)
    # print(lista_altura_arboles)
    altura_especie = altura_especie(arboleda,'Jacarandá')
    # print(altura_especie)
    lista_alto_diam(arboleda, 'Jacarandá')
    
    ejecutar("Se ejecuto tu programa")
    # print(funcion_a_corer)

