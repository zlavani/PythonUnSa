
#%% CLASE 9
import csv
import sys
sys.path.insert(0, '../Clase07')
import fileparse
# from fileparse import parse_csv        
from fileparse import parse_csv_67    
from lote import Lote
import formato_tabla
import csv
       

def leer_camion(filename):  # devuelve una lista de listas, uno por cada linea del csv
    camion_dicts = parse_csv_67(filename, select = ['nombre', 'cajones', 'precio'], types = [str, int, float])
    # print(camion_dicts)
    camion = [Lote(d['nombre'], d['cajones'], d['precio']) for d in camion_dicts]
    # print(camion)
    return camion


def leer_precios(filename):   # devuelve in diccionario del tipo: k = nombre del producto,
    return dict(parse_csv_67(filename, types = [str, float], has_headers = False))

def hacer_informe(productos, precios):
    """"
    Recibe diccionario con los precios y productos y da una lista para imprimir informe 
    """
    lista = []
    for producto in productos:
        lista.append((producto.nombre,int(producto.cajones),float(precios[producto.nombre]),
                      float(precios[producto.nombre]) - float(producto.precio)))
    return lista

def imprimir_informe(data_informe, formateador):
    '''
    Imprime una tabla prolija desde una lista de tuplas
    con (nombre, cajones, precio, diferencia) 
    '''
    # formatero = formato_tabla.FormatoTablaHTML()
    formateador.encabezado(['Nombre', 'Cantidad', 'Precio', 'Cambio'])
    for nombre, cajones, precio, cambio in data_informe:
        rowdata = [nombre, str(cajones), f'{precio:0.2f}', f'{cambio:0.2f}']
        formateador.fila(rowdata)    
        
def informe_camion(archivo_camion, archivo_precios,fmt='txt'):
    '''
    Crea un informe por camion a partir de archivos camion y precio.
    '''
    # Leer archivos con datos
    with open(archivo_camion) as f:
        filas_camion = csv.reader(f)
        camion = leer_camion(filas_camion)

    with open(archivo_precios) as f:
        filas_precios = csv.reader(f)
        precios = leer_precios(filas_precios)
  
    # Obtener los datos para un informe
    data_informe = hacer_informe(camion, precios)

    # Imprimir
    formateador = formato_tabla.crear_formateador(fmt)
    imprimir_informe(data_informe, formateador)
    
#%%
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 9.7\n')
    # imprimir_informe()
    # informe_camion('../Data/camion.csv', '../Data/precios.csv')
    informe_camion('../Data/camion.csv', '../Data/precios.csv', fmt = 'html')
    ejecutar("\nSe ejecuto tu programa")
    
#%% Formato_tabla.py
# -*- coding: utf-8 -*-

# class FormatoTabla:
#     def encabezado(self, headers):
#         '''
#         Crea el encabezado de la tabla.
#         '''
#         raise NotImplementedError()

#     def fila(self, rowdata):
#         '''
#         Crea una única fila de datos de la tabla.
#         '''
#         raise NotImplementedError()
        
# class FormatoTablaTXT(FormatoTabla):
#     '''
#     Generar una tabla en formato TXT
#     '''
#     def encabezado(self, headers):
#         for h in headers:
#             print(f'{h:>10s}', end=' ')
#         print()
#         print(('-'*10 + ' ')*len(headers))

#     def fila(self, data_fila):
#         for d in data_fila:
#             print(f'{d:>10s}', end=' ')
#         print()
        
# class FormatoTablaCSV(FormatoTabla):
#     '''
#     Generar una tabla en formato CSV
#     '''
#     def encabezado(self, headers):
#         print(','.join(headers))

#     def fila(self, data_fila):
#         print(','.join(data_fila))
        
# class FormatoTablaHTML(FormatoTabla):
#     '''
#     Generar una tabla en formato HTML
#     '''
#     def encabezado(self, headers):
#         print('<tr>',end='')
#         for i in headers:
#             print(f'<th>{i}</th>',end='')
#         print('</tr>')

#     def fila(self, data_fila):
#         print('<tr>',end='')
#         for i in data_fila:
#             print(f'<td>{i}</td>',end='')
#         print('</tr>')
# def crear_formateador(fmt):
#     # Elige formato
#     if fmt == 'txt':
#         return FormatoTablaTXT()
#     elif fmt == 'csv':
#         return FormatoTablaCSV()
#     elif fmt == 'html':
#         return FormatoTablaHTML()
#     else:
#         raise RuntimeError(f'Unknown format {fmt}')
    