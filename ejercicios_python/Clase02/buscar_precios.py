# Creamos la funcion
def buscar_precio(fruta):
    # Leemos el archivo (colocar hoja de ruta)
    f = open('precios.csv', 'rt')
    headers = next(f).split(',')
     

    # lo recorremos buscando lo que queremos
    for line in f:
        row = line.split(',')
        if row[0] == fruta :
            return row[1][:-1]
            print("Precio de la naranja es: ",row[1][:-1])
    print("No se encuentra esa fruta en la lista")

buscar_precio('Kale')