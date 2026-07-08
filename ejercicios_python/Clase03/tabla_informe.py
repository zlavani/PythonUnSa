# -*- coding: utf-8 -*-
"""
Created on Mon Aug 23 17:16:30 2021

@author: loren
"""

#%% 3.5
# Ejercicio 3.5. Función tiene_uno()
##### Comentario: El error era que solo generaba un registro y el mismo era el inicial, 
#    pero al cambiarlo de lugar se genera un registro para cada lineaimport csv

def leer_precios(nombre_archivo):
    import csv
    f = open(f'{nombre_archivo}.csv')
    filas = csv.reader(f)
    # rows = csv.reader(f)
    # return {row[0]:float(row[1]) for row in rows if row}
    # print(next(filas))
    encabezados = ['nombre','cajones']
    # print(encabezados)
    record_frutal = {}
    for n_fila, fila in enumerate(filas, start=1):
        # print(fila)
        record = dict(zip(encabezados, fila))
        # print(record_frutal)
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
    # print(encabezados)
    camion_total=[]
    for n_fila, fila in enumerate(filas, start=1):
        # print(fila)
        record = dict(zip(encabezados, fila))
        # print(record)
        camion_total.append(record)
    return camion_total
b = leer_camion('../Data/camion')
# print(b)

precios = leer_precios('../Data/precios')
# print(precios)   
camiones = leer_camion('../Data/camion')

def hacer_informe(camion, precios):
    lista_informe = []
    for p in precios:

        for c in camiones:
            if c['nombre'] == p:

                dif = float(precios[c['nombre']]) - float(c['precio'])
                lista_informe.append((p,c['cajones'],float(c['precio']),dif))
    return lista_informe

informe = hacer_informe(camiones , precios)

espacio =''
guion = '-'
print(f'{espacio:>4s}Nombre{espacio:>4s}Cajones{espacio:>4s}Precio{espacio:>4s}Cambio')
print(f'{espacio:^2}{espacio:->8}{espacio:^3}{espacio:->8}{espacio:^3}{espacio:->8}{espacio:^2}{espacio:->8}')

for nombre, cajones, precio, cambio in informe:
    precio2 = f'${precio:.2f}'
    print(f'{nombre:>10s} {cajones:>10s} {precio2:>9} {cambio:>9.2f}')

