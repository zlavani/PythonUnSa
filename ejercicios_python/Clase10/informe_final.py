
#%% CLASE 9
import csv

import formato_tabla
import fileparse

def leer_camion(filename):  # devuelve una lista de listas, uno por cada linea del csv
    from camion import Camion   
    # from camion_correccion import Camion 
    from lote import Lote
    '''
    Lee un archivo con el contenido de un camión
    y lo devuelve como un objeto Camion.
    '''
    with open(filename) as file:
        camiondicts = fileparse.parse_csv_67(file,
                                        select = ['nombre', 'cajones', 'precio'],
                                        types = [str, int, float])
    camion = [Lote(d['nombre'], d['cajones'], d['precio']) for d in camiondicts]
    return Camion(camion)

def leer_precios(filename):   # devuelve in diccionario del tipo: k = nombre del producto,
    return dict(fileparse.parse_csv_67(filename, types = [str, float], has_headers = False))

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
    formateador.encabezado(['Nombre', 'Cantidad', 'Precio', 'Cambio'])
    for nombre, cajones, precio, cambio in data_informe:
        rowdata = [nombre, str(cajones), f'{precio:0.2f}', f'{cambio:0.2f}']
        formateador.fila(rowdata)    
        
def informe_camion(archivo_camion, archivo_precios,fmt='txt'):
    '''
    Crea un informe por camion a partir de archivos camion y precio.
    '''

    camion = leer_camion(archivo_camion)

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
    informe_camion('../Data/camion.csv', '../Data/precios.csv', fmt = 'csv')
    ejecutar("\nSe ejecuto tu programa")