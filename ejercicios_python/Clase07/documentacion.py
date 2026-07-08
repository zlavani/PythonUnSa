
def valor_absoluto(n):
    """
    Devuelve el valor absoluto de un numero n
    """
    if n >= 0:
        return n
    else:
        return -n

def suma_pares(l):
    """
    Devuelve la suma de los valores pares de una lista
    """
    res = 0
    for e in l: 
        if e % 2 ==0: # es par?
            res += e
        else:
            res += 0
    return res
    # invariante al recorrer la lista, se recorre desde inicio a fin

def veces(a, b):
    """
    Devuelve la suma del valor a una determinada b veces
    """
    res = 0
    nb = b
    while nb != 0:
        # print(nb * a + res)

        res += a
        nb -= 1
    return res
    # b es invariante


def collatz(n):
    """
    
    """
    res = 1

    while n!=1:
        if n % 2 == 0:
            print(f'nprevio {n}')
            n = n//2
            print(f'nfin {n}')

        else:
            n = 3 * n + 1
        res += 1

    return res

#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":

    ejecutar("\nSe ejecuto tu programa")
    

    