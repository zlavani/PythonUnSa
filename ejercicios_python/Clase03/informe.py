# -*- coding: utf-8 -*-
"""
Created on Mon Aug 23 17:30:33 2021

@author: loren
"""


#%% informe.py
# Modificá el programa informe.py que escribiste antes (ver Ejercicio 2.18) para que use esta técnica para elegir las columnas 
# a partir de sus encabezados.

# Probá correr el programa informe.py sobre el archivo Data/fecha_camion.csv y fijate si da la misma salida que antes.
# Primero las dos funciones necesarias para leer los archivos
def leer_precios(nombre_archivo):
    import csv
    f = open(f'{nombre_archivo}.csv')
    filas = csv.reader(f)
    # encabezados = next(filas)
    record_frutal = {}
    for n_fila, fila in enumerate(filas, start=1):
        # print(fila)
        record = dict(zip(encabezados, fila))
        # print(record)
        try:
            record_frutal[record['nombre']] = record['cajones']
        except ValueError:
            print(f'Fila {n_fila}: No pude interpretar: {fila}')
        except:
            continue
    return record_frutal
a = leer_precios('../Data/precios')
# print(a)


def leer_camion(nombre_archivo):
    import csv
    f = open(f'{nombre_archivo}.csv')
    filas = csv.reader(f)
    encabezados = next(filas)
    camion_total=[]
    for n_fila, fila in enumerate(filas, start=1):
        # print(fila)
        record = dict(zip(encabezados, fila))
        # print(record)
        camion_total.append(record)
    return camion_total
b = leer_camion('../Data/camion')
# print(b)
# Generadora del balance
def balance():
# Generamos las listas para luego recorrerlas 
    precios = leer_precios('../Data/precios')   
    camiones = leer_camion('../Data/camion')
    # print(precios)
    # print(camiones)

# Ganancia
    ganancia = 0
    for p in precios:
        # print(p)
        for c in camiones:
            if c['nombre'] == p:
                # print(precios[c['nombre']])
                ganancia +=  float(precios[c['nombre']]) * int(c['cajones'])
     
    # Costo Total del camion
    costo = 0.0
    for s in camiones:
        costo += int(s['cajones']) * float(s['precio'])
        # print(s['cajones'])

    print(f"Su ganancia de este mes fue de {ganancia}, los gastos en los camiones fue de {costo}: ")
    print(f"Lo que da un balance de {ganancia-costo:0.2f} ")
    
balance()
