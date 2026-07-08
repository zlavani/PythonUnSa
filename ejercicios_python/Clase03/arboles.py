# -*- coding: utf-8 -*-
"""
Created on Mon Aug 23 17:16:30 2021

@author: loren
"""

#%% 3.18

def leer_parque(nombre_archivo, parque):
    import csv
    f = open(f'{nombre_archivo}.csv',encoding="utf8")
    filas = csv.reader(f)
    encabezados = next(filas)
    arbolado_total=[]
    for n_fila, fila in enumerate(filas, start=1):
        # print(fila)
        record = dict(zip(encabezados, fila))
        # print(record)
        arbolado_total.append(record)
    contador=0
    filtro_parque = []
    for i in range(len(arbolado_total)):
        if parque == arbolado_total[i]['espacio_ve']:
            contador += 1
            filtro_parque.append(arbolado_total[i])
            # print(contador, arbolado_total[i]['espacio_ve'])
    print(f'Total de arboles encontrados fue de {contador}')
    return filtro_parque
# b = leer_camion('camion')
# print(b)
# Generadora del balance
lista_arboles = leer_parque('../Data/arbolado', "GENERAL PAZ")
# pprint(lista_arboles)

#%% 3.19

def funcion_especies(lista_arboles):
    arboles = []
    for i in range(len(lista_arboles)):
        arboles.append(lista_arboles[i]['nombre_com'])
    unicos = set(arboles)
    print(f'Total de arboles son {len(arboles)} pero especies son {len(unicos)}')
    return unicos


unicos = funcion_especies(lista_arboles)

#%% 3.20
def contar_ejemplares(lista_arboles):
    from collections import Counter
    tenencias = Counter()

    for i in range(len(lista_arboles)):
        tenencias[lista_arboles[i]['nombre_com']] += 1
        
    return tenencias

# unicos_dict = contar_ejemplares(lista_arboles)
# print("La cantidad de ejemplares de las especies con mas ejemplares son: \n",unicos_dict.most_common(3))



# Poniendo a Prueba
barrio = "GENERAL PAZ"
lista_arboles = leer_parque('../Data/arbolado', f'{barrio}')
unicos_dict = contar_ejemplares(lista_arboles)
print(f"La cantidad de ejemplares de las especies con mas ejemplares de {barrio} son: \n",unicos_dict.most_common(5),'\n')

# Poniendo a Prueba
barrio = "ANDES, LOS"
lista_arboles = leer_parque('../Data/arbolado', f'{barrio}')
unicos_dict = contar_ejemplares(lista_arboles)
print(f"La cantidad de ejemplares de las especies con mas ejemplares de {barrio} son: \n",unicos_dict.most_common(5),'\n')

# Poniendo a Prueba
barrio = "CENTENARIO"
lista_arboles = leer_parque('../Data/arbolado', f'{barrio}')
unicos_dict = contar_ejemplares(lista_arboles)
print(f"La cantidad de ejemplares de las especies con mas ejemplares de {barrio} son: \n",unicos_dict.most_common(5),'\n')




#%% 3.21
def obtener_alturas(lista_arboles, especie):
    alturas = []
    for i in range(len(lista_arboles)):
        if especie == lista_arboles[i]['nombre_com']:
            alturas.append(int(lista_arboles[i]['altura_tot']))
    return max(alturas), sum(alturas)/len(alturas) 

# Barrrio 0
barrio = "GENERAL PAZ"
especie = 'Jacarandá'
lista_arboles = leer_parque('../Data/arbolado', f'{barrio}')
maxim, prom = obtener_alturas(lista_arboles, especie) 
print(f'Altura maxima {maxim} y el promedio {prom:.2f} del barrio {barrio} de la especie {especie} \n')


# Barrrio 1
barrio = "ANDES, LOS"
lista_arboles = leer_parque('../Data/arbolado', f'{barrio}')
especie = 'Jacarandá'
maxim, prom = obtener_alturas(lista_arboles, especie) 
print(f'Altura maxima {maxim} y el promedio {prom:.2f} del barrio {barrio} de la especie {especie} \n')


# Barrrio 2
barrio = "CENTENARIO"
lista_arboles = leer_parque('../Data/arbolado', f'{barrio}')
especie = 'Jacarandá'
maxim, prom = obtener_alturas(lista_arboles, especie) 
print(f'Altura maxima {maxim} y el promedio {prom:.2f} del barrio {barrio} de la especie {especie} \n')

#%% 3.22
def obtener_inclinaciones(lista_arboles, especie):
    inclinacion = []
    for i in range(len(lista_arboles)):
        if especie == lista_arboles[i]['nombre_com']:
            inclinacion.append(int(lista_arboles[i]['inclinacio']))
        
    return inclinacion 

lista_arboles = leer_parque('../Data/arbolado', "GENERAL PAZ")
lista_inclinacion = obtener_inclinaciones(lista_arboles, 'Jacarandá') 
print(lista_inclinacion)

#%% 3.23
def especimen_mas_inclinado(lista_arboles):
    arbol = {}
    inclinacion = 0
    for i in range(len(lista_arboles)):
        if int(lista_arboles[i]['inclinacio']) > inclinacion:
            arbol = (lista_arboles[i])
            inclinacion = int(lista_arboles[i]['inclinacio'])  
    print(arbol['nombre_com'],arbol['inclinacio'] )

    # return arbol
lista_arboles = leer_parque('../Data/arbolado', "CENTENARIO")
especimen_mas_inclinado(lista_arboles)

#%% 3.24
def funcion_especies(lista_arboles):
    arboles = []
    for i in range(len(lista_arboles)):
        arboles.append(lista_arboles[i]['nombre_com'])
    unicos = set(arboles)
    # print(f'Total de arboles son {len(arboles)} pero especies son {len(unicos)}')
    return unicos

def especie_mas_inclinada(lista_arboles):
    especies = funcion_especies(lista_arboles)
    arboles = []
    especie_ganadora = 0
    inclinacion = 0

    for especie in especies:
        listado_especies = []
        sum_inclinacion_especie = 0
        for i in range(len(lista_arboles)):
            if lista_arboles[i]['nombre_com'] == especie:
                listado_especies.append(lista_arboles[i])
                sum_inclinacion_especie += int(lista_arboles[i]['inclinacio'])                
        inclinacion_especie = sum_inclinacion_especie/ len(listado_especies)
        if inclinacion_especie > inclinacion:
            arboles = listado_especies.copy()
            especie_ganadora = listado_especies[0]['nombre_com']
            inclinacion = inclinacion_especie
    return especie_ganadora, inclinacion 


lista_arboles = leer_parque('../Data/arbolado', "ANDES, LOS")
especie_ganadora, inclinacion  = especie_mas_inclinada(lista_arboles)

print(f"La especie ganadora fue {especie_ganadora} con una inclinacion de {inclinacion}")
