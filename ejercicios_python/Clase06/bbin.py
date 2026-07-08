
#%% 6.13

def donde_insertar(lista, x, verbose = False):
    '''Búsqueda binaria
    Precondición: la lista está ordenada
    Devuelve p tal que lista[p] == x, si x está en lista
    Devuelve p tal que x no está en lista, donde p posicion donde deberia insertar el x    
    '''
    if verbose:
        print(f'[DEBUG] izq |len-1 |medio')
    pos = -1 # Inicializo respuesta, el valor no fue encontrado
    izq = 0
    der = len(lista) - 1

    while izq <= der:
        
        medio = (izq + der) // 2
        
        if verbose:
            print(f'[DEBUG] {izq:3d} |{der:>3d} |{medio:3d}')
        
        if lista[medio] == x:
            pos = medio     # elemento encontrado!
        if lista[medio] > x:
            der = medio - 1 # descarto mitad derecha
        else:               # if lista[medio] < x:
            izq = medio + 1 # descarto mitad izquierda
        if lista[medio] > x and lista[medio-1] < x :
            return medio
    return pos 

def insertar(lista, x, verbose = False):
    '''Búsqueda binaria
    Precondición: la lista está ordenada
    Devuelve p tal que lista[p] == x, si x está en lista
    Devuelve p tal que x no está en lista, e inserta donde deberia
    '''
    if verbose:
        print(f'[DEBUG] izq |len-1 |medio')
    pos = -1 # Inicializo respuesta, el valor no fue encontrado
    izq = 0
    der = len(lista) - 1

    while izq <= der:
        
        medio = (izq + der) // 2
        
        if verbose:
            print(f'[DEBUG] {izq:3d} |{der:>3d} |{medio:3d}')
        
        if lista[medio] == x:
            pos = medio     # elemento encontrado!
        if lista[medio] > x:
            der = medio - 1 # descarto mitad derecha
        else:               # if lista[medio] < x:
            izq = medio + 1 # descarto mitad izquierda
        if lista[medio] > x and lista[medio-1] < x :
            lista.insert(medio, x)
            return medio, lista
        elif lista[medio] < x and len(lista)==izq: 
            lista.append(x)
            return medio+1, lista
    return pos,lista


#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 6.13\n')
    a= donde_insertar([0,2,4,6], 4)
    print(a)
    b,c = insertar([0,2,4,6], 7)
    print(b,c)
    
    
    ejecutar("\nSe ejecuto tu programa")
    

    