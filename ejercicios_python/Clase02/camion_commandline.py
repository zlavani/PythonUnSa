# Creamos la funcion
import csv
import sys

def costo_camion(nombre_archivo):
    import csv
    f = open(f'{nombre_archivo}.csv')
    costo_total=0

    for line in f:
        try:
            row = line.split(',')

            costo_total += (int(row[1])*float(row[2][:-1]))
        except:
            next(f).split(',')

    f.close()
    return costo_total

if len(sys.argv) == 2:
    nombre_archivo = sys.argv[1]
else:
    nombre_archivo = 'camion.csv'

costo = costo_camion('camion')
print('Costo total:', costo)