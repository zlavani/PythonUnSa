# -*- coding: utf-8 -*-
"""
Created on Thu Aug 26 17:39:06 2021

@author: loren
"""

#%% 4.0
def tiene_a(expresion):
    n = len(expresion)
    i = 0
    while i<n:
        if expresion[i] == 'a':
            return True
        else:
            return False
        i += 1

rta = tiene_a ('palabra')
print(rta)


#%% 4.1

def invertir_lista(lista):
    '''Recibe una lista L y la develve invertida.'''
    invertida = []
    i = len(lista)
    while i > 0:    # tomo el último elemento 
        i = i-1
        invertida.append (lista.pop(i))  # Paso Clave
    return invertida

l = [1, 2, 3, 4, 5]    
m = invertir_lista(l)
print(f'Entrada {l}, Salida: {m}')

#%% 4.2 
import csv
from pprint import pprint

def leer_camion(nombre_archivo):
    camion = []
    registro = {}
    with open(nombre_archivo,"rt") as f:
        filas = csv.reader(f)
        encabezado = next(filas)
        for fila in filas:
            print(fila)
            registro[encabezado[0]] = fila[0]
            registro[encabezado[1]] = int(fila[1])
            registro[encabezado[2]] = float(fila[2])
            camion.append(registro)
    return camion

camion = leer_camion('../Data/camion.csv')
pprint(camion)


#%% 4.11 

import csv
f = open('Data/fecha_camion.csv') 
rows = csv.reader(f)
headers = next(rows)
print(headers)
select = ['nombre', 'cajones', 'precio']

indices = [headers.index(ncolumna) for ncolumna in select]
print(indices)

row = next(rows)
record = {ncolumna: row[index] for ncolumna, index in zip(select, indices)}   # comprensión de diccionario
print(record)

camion = [{ ncolumna: row[index] for ncolumna, index in zip(select, indices)} for row in rows]
print(camion)


#%% 4.4

import csv
f = open('Data/fecha_camion.csv') 
rows = csv.reader(f)
headers = next(rows)
print(headers)
select = ['nombre', 'cajones', 'precio']

indices = [headers.index(ncolumna) for ncolumna in select]
print(indices)

row = next(rows)
record = {ncolumna: row[index] for ncolumna, index in zip(select, indices)}   # comprensión de diccionario
print(record)

camion = [{ ncolumna: row[index] for ncolumna, index in zip(select, indices)} for row in rows]
print(camion)




#%% 4.12
types = [str, int, float]
import csv
f = open('../Data/camion.csv')
rows = csv.reader(f)

headers = next(rows)
row = next(rows)
print(row)

converted = [func(val) for func, val in zip(types, row)]
print(converted)
# converted = []
# for func, val in zip(types, row):
#           converted.append(func(val))
# ...
# >>> converted
# ['Lima', 100, 32.2]
# >>> converted[1] * converted[2]
# 3220.0000000000005

def costo_camion(nombre_archivo):
    f = open(nombre_archivo, 'rt')
    costo_total=0

    for line in f:
        try:
            row = line.split(',')
            converted = [func(val) for func, val in zip(types, row)]
            costo_total += (int(row[1])*float(row[2][:-1]))
        except:
            next(f).split(',')


    return costo_total

costo = costo_camion('../Data/camion.csv')
print('Costo total:', costo)



diccionario = { name: func(val) for name, func, val in zip(headers, types, row) }
print(diccionario)

#%% 4.15
def lectura_stock():
    f = open('../Data/dowstocks.csv')
    rows = csv.reader(f)
    headers = next(rows)
    # row = next(rows)
    print(headers)    
    for line in rows:    
        # print(line)
        
        types = [str, float, str, str, float, float, float, float, int]
        converted = [func(val) for func, val in zip(types, line)]
        
        record = dict(zip(headers, converted))
        print(record)
        # break.


lectura_stock()















