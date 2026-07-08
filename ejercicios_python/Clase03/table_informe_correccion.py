#%% 
import csv


def leer_camion(filename):  # devuelve una lista de listas, uno por cada linea del csv
    with open(filename, 'rt') as f:
        rows = csv.reader(f)
        return [row for row in rows]


def leer_precios(filename):   # devuelve in diccionario del tipo: k = nombre del producto,
                              # v = precio del producto
    with open(filename, 'rt') as f:
        rows = csv.reader(f)
        return {row[0]:float(row[1]) for row in rows if row}

def hacer_informe(productos, precios):
    header = productos.pop(0)
    lista = []
    for producto in productos:
        registro = dict(zip(header,producto))
        lista.append((registro['nombre'],int(registro['cajones']),float(precios[registro['nombre']]),
                      float(precios[registro['nombre']]) - float(registro['precio'])))
    header.append('cambio')
    return(header,lista)



# camion = leer_camion('../Data/camion.csv')
# precios = leer_precios('../Data/precios.csv')
# headers, informe = hacer_informe(camion,precios)


def imprimir_informe(informe,headers):
    
    print(f'{headers[0]:>10s} {headers[1]:>10s} {headers[2]:>10s} {headers[3]:>10s}')
    print(f'{10*"-"} {10*"-"} {10*"-"} {10*"-"}')
    for n,c,p,ca in informe:
        print(f'{n:>10s} {c:>10d} {"$" + f"{p:>.2f}":>10s} {ca:>10.2f}')
        
def informe_camion(nombre_archivo_camion, nombre_archivo_precios):
    camion = leer_camion(nombre_archivo_camion)
    precios = leer_precios(nombre_archivo_precios)
    headers, informe = hacer_informe(camion,precios)
    
    imprimir_informe(informe,headers)



#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 6.4\n')
    # imprimir_informe()
    informe_camion('../Data/camion.csv', '../Data/precios.csv')
    ejecutar("\nSe ejecuto tu programa")
    