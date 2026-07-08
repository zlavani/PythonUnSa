# Creamos la funcion
import informe_funciones

def costo_camion(nombre_archivo):
    # Leemos el archivo (colocar hoja de ruta) 
    camion = informe_funciones.leer_camion(nombre_archivo)
    costo_total=0

    # lo recorremos buscando lo que queremos
    for line in camion:
        costo_total += (line['cajones'])*(line['precio'])
    return costo_total

costo = costo_camion('../Data/camion.csv')
print('Costo total:', costo)