# Creamos la funcion
def costo_camion(nombre_archivo):
# Leemos el archivo (colocar hoja de ruta)
    f = open(f'{nombre_archivo}.csv', 'rt')
    costo_total=0

# lo recorremos buscando lo que queremos
    for line in f:
        try:
            row = line.split(',')

            costo_total += (int(row[1])*float(row[2][:-1]))
        except:
            next(f).split(',')


    return costo_total

costo = costo_camion('camion')
print('Costo total:', costo)