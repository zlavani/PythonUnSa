# -*- coding: utf-8 -*-
"""
Created on Mon Aug 23 17:16:30 2021

@author: loren
"""


#solucion_de_errores.py
#Ejercicios de errores en el código

#%%
##Ejercicio 3.1. Función tiene_a()
#### Comentario: El error era de que solo testeaba la primer letra de la cadena de caracteres con el IF 
#    y sino devolvia False y estaba ubicado en el while.
###  Se puede corregir con un booleano que sea False y que cuando encuentre una 'a' lo cambie por True. 
#    Ademas no evaluaba si era 'A' o 'a'
####    A continuación va el código corregido

def tiene_a(expresion):
    n = len(expresion)
    print(n)
    i = 0
    a = False
    while i<n:
        if expresion[i] == 'a' or  expresion[i] == 'A':
            a = True
        i += 1
    return a        

# tiene_a('UNSAM 2020')
# tiene_a('abracadabra')
# tiene_a('La novela 1984 de George Orwell')


#%%
# Ejercicio 3.2. Función tiene_a), nuevamente
#### Comentario: El error era de sintaxis porque le faltaba los dos puntos al momentos de definir la funcion,
# en el while y en el IF. Ademas al comparar solo estaba asignando con un solo =, y retornaba FALSO y 
# no FALSE que para python es un comando desconocido.

def tiene_a_2(expresion):
    n = len(expresion)
    i = 0
    while i<n:
        if expresion[i] == 'a':
            return True
        i += 1
    return False

# tiene_a_2('UNSAM 2020')
# tiene_a_2('La novela 1984 de George Orwell')

#%%
# Ejercicio 3.3. Función tiene_uno()
##### Comentario: El error era de diferencia de variables, porque no puede aplicar el metodo len a una cadena de caracteres. Por lo que se puede solucionar generando el numero como una cadena de strings


def tiene_uno(expresion):
    expresion = f'{expresion}'
    n = len(expresion)
    i = 0
    tiene = False
    while (i<n) and not tiene:
        if expresion[i] == '1':
            tiene = True
        i += 1
    return tiene


# tiene_uno('UNSAM 2020')
# tiene_uno('La novela 1984 de George Orwell')
# tiene_uno(1984)
    

#%%
# Ejercicio 3.4. Alcances
##### Comentario: El error estaba en que estaba asignando dentro de la funcion al c, por lo que invocar a la funcion
    # no arrojara ningun resultado viable, a continuacion el codigo: 

def suma(a,b):
    return a + b

a = 2
b = 3
c = suma(a,b)
print(f"La suma da {a} + {b} = {c}")



#%% 3.5
# Ejercicio 3.5. Función tiene_uno()
##### Comentario: El error era que solo generaba un registro y el mismo era el inicial, 
#    pero al cambiarlo de lugar se genera un registro para cada lineaimport csv
import csv
from pprint import pprint

def leer_camion(nombre_archivo):
    camion=[]
    # registro={}
    with open(nombre_archivo,"rt") as f:
        filas = csv.reader(f)
        encabezado = next(filas)
        # print(encabezado)
        for fila in filas:
            registro = {}
            print(fila)
            print(fila[0])            
            registro[encabezado[0]] = fila[0]
            registro[encabezado[1]] = int(fila[1])
            registro[encabezado[2]] = float(fila[2])
            camion.append(registro)
    return camion

camion = leer_camion('../Data/camion.csv')
pprint(camion)