# -*- coding: utf-8 -*-
"""
Created on Sat Oct 23 15:44:19 2021

@author: loren
"""


#%% Ejercicio 10.3: Un iterador adecuado CONSIGNA 1
# Versión modificada para Ejercicio 10.14

class Camion:
    def __init__(self,lotes):
        self.lotes = lotes

    def __iter__(self):
        return self.lotes.__iter__()

    def __contains__(self,nombre):
        return any(lote.nombre == nombre for lote in self.lotes)

    def __len__(self):
        return len(self.lotes)

    def __getitem__(self,item):
        return self.lotes[item]

    def __str__(self):
        t = [f'Camion con {len(self.lotes)} lotes:' ]
        for obj in self.lotes:
            t.append(f"Lote de {obj.cajones} cajones de '{obj.nombre}', pagados a ${obj.precio} cada uno.")
        return '\n'.join(t)

    def __repr__(self):
        return f'Camion({self.lotes})'

    def precio_total(self):
        return sum(l.costo() for l in self.lotes)

    def contar_cajones(self):
        from collections import Counter
        cantidad_total = Counter()
        for l in self.lotes:
            cantidad_total[l.nombre] += l.cajones
        return cantidad_total

#%%    
import informe_final
# from informe_final import leer_camion.
# informe_final.leer_camion('../Data/camion.csv')
camion = informe_final.leer_camion('../Data/camion.csv')
print('Naranja' in camion)
print(len(camion))
print(camion)
print(camion[0:2])
print(camion.precio_total())
if 'Naranja' in camion:
        print('A la naranja barata !!')

#%%

        
#%% Consigna 2
# class Camion:
#     '''
#     definición de clase camión 
#     cambié la comprensión de listas por generadores
#     '''

#     def __init__(self, lotes):
#         self.lotes = lotes #es una lista
        
        
#     def __iter__(self):
#         return self.lotes.__iter__()
    
#     def __contains__(self, nombre):
#         return any(lote.nombre == nombre for lote in self.lotes)
    
#     def __len__(self): 
#           return len(self.lotes) #la len de lista. porque self.lotes es una lista
     
#     def __getitem__(self, item): 
#         return self.lotes[item]
        

#     def precio_total(self):
#         return sum(l.costo() for l in self.lotes)

#     def contar_cajones(self):
#         from collections import Counter
#         cantidad_total = Counter()
#         for l in self.lotes:
#             print(type(l))
#             cantidad_total[l.nombre] += l.cajones
#         return cantidad_total
    
#     def __repr__(self): 
#         return f'Camion({self.lotes})'
    
#     def __str__(self): 
#         print(f'Camion con {len(self.lotes)} lotes:'  )
#         for i in self.lotes:
#             print(i)
#         return f' '
        