# Creamos la funcion
import sys
sys.path.insert(0, '../Clase07')
import fileparse

def costo_camion(nombre_archivo):
    with open(nombre_archivo) as lineas:
        camion_dicts = fileparse.parse_csv_67(lineas, select = ['nombre', 'cajones', 'precio'], types = [str, int, float])
    
    camion = [Lote(d['nombre'], d['cajones'], d['precio']) for d in camion_dicts]
    costo_total = sum([c.costo() for c in camion])
    return costo_total

#%%
costo = costo_camion('../Data/camion.csv')
print('Costo total:', costo)