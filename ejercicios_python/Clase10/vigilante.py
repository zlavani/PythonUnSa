# -*- coding: utf-8 -*-

def vigilar(archivo):
    f = open(archivo)
    # f.seek(0, os.SEEK_END)
    while True:
        line = f.readline()
        if line != '':
            yield line
        else:
            break
    
 #%%x`
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 10.7\n')  
    
    import informe_final

    camion = informe_final.leer_camion ('../Data/camion.csv')

    for line in vigilar('../Data/mercadolog.csv'):  
        fields = line.split(',')
        nombre = fields[0].strip('"')
        precio = float(fields[1])
        volumen = int(fields[2])

        if nombre in camion:    
            print(f'{nombre:>10s} {precio:>10.2f} {volumen:>10d}')

    ejecutar("\nSe ejecuto tu programa")
