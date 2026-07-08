# -*- coding: utf-8 -*-
"""
Created on Mon Oct 18 12:02:35 2021

@author: loren
"""


from vigilante import vigilar
import csv

# Parsea como csv
# def parsear_datos(lines):
#     rows = csv.reader(lines)
#     return rows

def elegir_columnas(rows, indices):
    for row in rows:
        yield [row[index] for index in indices]

# Parsea como csv y elige columnas
# def parsear_datos(lines):
#     rows = csv.reader(lines)
#     rows = elegir_columnas(rows, [0, 2])
#     return rows

# Parsea y genera un diccionario
def cambiar_tipo(rows, types):
    for row in rows:
        yield [func(val) for func, val in zip(types, row)]

def hace_dicts(rows, headers):
    for row in rows:
        yield dict(zip(headers, row))

def parsear_datos(lines):
    rows = csv.reader(lines)
    rows = elegir_columnas(rows, [0, 1, 2])
    rows = cambiar_tipo(rows, [str, float, int])
    rows = hace_dicts(rows, ['nombre', 'precio', 'volumen'])
    return rows


# Filtrando Datos
def filtrar_datos(rows, nombres):
    for row in rows:
        if row['nombre'] in nombres:
            yield row

def imprimir_informe(data_informe, formateador):
    '''
    Imprime una tabla prolija desde una lista de tuplas
    con (nombre, cajones, precio, diferencia) 
    '''
    # print(data_informe)
    formateador.encabezado(['Nombre', 'Precio', 'Volumen'])
    for nombre, precio, volumen in data_informe:
        # print(nombre,precio,volumen)
        rowdata = [nombre, f'{precio:0.2f}', f'{volumen:0.2f}']
        formateador.fila(rowdata)    
        

def ticker(archivo_camion,archivo_mercado, fmt='txt', has_headers=False):
    '''
    Crea un informe por camion a partir de archivos camion y precio.
    '''
    # from formato_tabla import crear_formateador
    import formato_tabla
    import informe_final
    camion = informe_final.leer_camion(archivo_camion)
    rows = parsear_datos(vigilar(archivo_mercado))
    rows = filtrar_datos(rows, camion)
    sumatoria = []
    if has_headers:
        encabezados = next(rows)
    for row in rows:
        sumatoria.append((row['nombre'],float(row['precio']),int(row['volumen'])))

    # Imprimir
    formateador = formato_tabla.crear_formateador(fmt)
    imprimir_informe(sumatoria, formateador)

#%%
        
#%%     
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 10.15\n')  
    # imprimir_informe()
    # informe_camion('../Data/camion.csv', '../Data/precios.csv')
    ticker('../Data/camion.csv','../Data/mercadolog.csv', fmt = 'txt', has_headers=False)
    ejecutar("\nSe ejecuto tu programa")
   
