
#%% 
import csv
from fileparse import parse_csv        

import csv


def leer_camion(filename):  # devuelve una lista de listas, uno por cada linea del csv
    return parse_csv(filename, select = ['nombre', 'cajones', 'precio'], types = [str, int, float])


def leer_precios(filename):   # devuelve in diccionario del tipo: k = nombre del producto,
    return dict(parse_csv(filename, types = [str, float], has_headers = False))

def hacer_informe(productos, precios):
    """"
    Recibe diccionario con los precios y productos y da una lista para imprimir informe 
    """
    lista = []
    for producto in productos:
        lista.append((producto['nombre'],int(producto['cajones']),float(precios[producto['nombre']]),
                      float(precios[producto['nombre']]) - float(producto['precio'])))
    return lista


def imprimir_informe(informe,headers):
    """"
    Recibe lista para hacer el informe y los titulos e imprime
    """
    print(f'{headers[0]:>10} {headers[1]:>10} {headers[2]:>10} {headers[3]:>10}')
    print(f'{10*"-"} {10*"-"} {10*"-"} {10*"-"}')
    for n,c,p,ca in informe:
        print(f'{n:>10s} {c:>10d} {"$" + f"{p:>.2f}":>10s} {ca:>10.2f}')


def informe_camion(nombre_archivo_camion, nombre_archivo_precios):
    """"
    Parseador de archivos para generar el archivo y luego imprimirlo
    """
    camion = leer_camion(nombre_archivo_camion)
    precios = leer_precios(nombre_archivo_precios)
    
    informe = hacer_informe(camion,precios)
    headers = ['Nombre','Cajones','Precio','Cambio']

    imprimir_informe(informe,headers)



#%%
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 6.4\n')
    # imprimir_informe()
    informe_camion('../Data/camion.csv', '../Data/precios.csv')
    ejecutar("\nSe ejecuto tu programa")
    
    