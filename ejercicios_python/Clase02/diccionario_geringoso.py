# Funcion geringoso
def geringoso(palabra):
    geringoso = ''
    for i in palabra:
        geringoso += i
        if i == 'a':
            geringoso += 'pa'
        elif i == 'e':
            geringoso += 'pe'
        elif i == 'i':
            geringoso += 'pi'
        elif i == 'o':
            geringoso += 'po'
        elif i == 'u':
            geringoso += 'pu'
    return geringoso

# Para armar el diccionario
def dict_geringoso(lista):
    d = {}
    for palabra in lista:
        d[palabra] = geringoso(palabra)
    return d

# Corremos todo con la lista_palabras
lista_palabras = ['banana', 'manzana', 'mandarina']
dict_geringoso(lista_palabras)to)