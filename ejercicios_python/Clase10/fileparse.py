
#%% 7.1
import csv


def parse_csv(nombre_archivo, select = None, types=None, has_headers=True,silence_errors = False):
    '''
    Parsea un archivo CSV en una lista de registros.
    Se puede seleccionar sólo un subconjunto de las columnas, determinando el parámetro select, que debe ser una lista de nombres de las columnas a considerar.
    '''
    try:
        with open(nombre_archivo) as f:
            filas = csv.reader(f)
            # Lee los encabezados del archivo
            if has_headers:
                encabezados = next(filas)
            # Si se indicó un selector de columnas, buscar los índices de las columnas especificadas.
            # Y en ese caso achicar el conjunto de encabezados para diccionarios  
            if select:
                indices = [encabezados.index(nombre_columna) for nombre_columna in select]
                encabezados = select
            else:
                indices = []   
            registros = []
            for fila in filas:

                try:
                    if not fila:    # Saltear filas vacías
                        continue
                    # Filtrar la fila si se especificaron columnas
                    if indices:
                        fila = [fila[index] for index in indices]
        
                    if types:
                        fila = [func(val) for func, val in zip(types, fila) ]
                    # Armar el diccionario
                    if has_headers:
                        registro = dict(zip(encabezados, fila))
                        registros.append(registro)
                    if has_headers == False:
                        registro = (fila[0],fila[1])
                        registros.append(registro)

                except ValueError as e:
                    if not silence_errors:
                        print(f'\nNo pude convertir: {fila}.' )
                        print('Motivo: Porque...', e)    
        return registros

    except Exception as e:
        if not silence_errors:
            # except RuntimeError,NameError as e:        
            print('Hubo un error. Porque...', e)
        
def parse_csv_67(filas, select = None, types=None, has_headers=True,silence_errors = False):
    '''
    Parsea un archivo CSV en una lista de registros.
    Se puede seleccionar sólo un subconjunto de las columnas, determinando el parámetro select, que debe ser una lista de nombres de las columnas a considerar.
    '''
    try:
        if has_headers:
            encabezados = next(filas)
            if isinstance(encabezados, str):
                encabezados = list(encabezados.split(","))
                encabezados[2] = encabezados[2][:-1]
                # print(encabezados)
        if select:
            indices = [encabezados.index(nombre_columna) for nombre_columna in select]
            encabezados = select
            
        else:
            indices = []   
        registros = []

        for fila in filas:
            if isinstance(fila, str):
                fila = list(fila.split(","))
            try:
                if not fila:    # Saltear filas vacías
                    continue
                # Filtrar la fila si se especificaron columnas
                if indices:
                    fila = [fila[index] for index in indices]
    
                if types:
                    fila = [func(val) for func, val in zip(types, fila)]
                # Armar el diccionario
                if has_headers:
                    registro = dict(zip(encabezados, fila))
                    registros.append(registro)
                if has_headers == False:
                    registro = (fila[0],fila[1])
                    registros.append(registro)

            except ValueError as e:
                if not silence_errors:
                    print(f'\nNo pude convertir: {fila}' )
                    print('Motivo: Porque...', e)    
        return registros

    except Exception as e:
        if not silence_errors:
            # except RuntimeError,NameError as e:        
            print('Hubo un error. Porque...', e)
        


#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    # print('\nEjercicio 6.9\n')
    # camion = parse_csv('../Data/camion.csv',select=['nombre','cajones'], types=[str, int])
    # precios= parse_csv('../Data/precios.csv', types=[str, float],has_headers=False)
    # print(camion)
    # print(precios)
    # informe_camion('../Data/camion.csv', '../Data/precios.csv')
    
    print('\nEjercicio 7.1')
    print('Recordar que este ejercicio tiene que devolver un error\n')
    
    a = parse_csv('../Data/precios.csv', select = ['nombre','precio'], has_headers = False)
    # print(a)

    print('\nEjercicio 7.2\n')
    camion = parse_csv('../Data/missing.csv', types = [str, int, float],silence_errors = True)
    # print(camion)
    
    print('\nEjercicio 7.6\n')
    import gzip
    with gzip.open('../Data/camion.csv.gz', 'rt') as file:
        camion2 = parse_csv_67(file, types=[str,int,float],silence_errors = False)
    print(camion2)
    ejecutar("\nSe ejecuto tu programa")
    
    filename= '../Data/camion.csv'
    with open(filename) as file:
        camiondicts = fileparse.parse_csv_67(file,select = ['nombre', 'cajones', 'precio'],types = [str, int, float])
    print(camiondicts)
    