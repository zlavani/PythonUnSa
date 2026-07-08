# -*- coding: utf-8 -*-
"""
Created on Tue Oct 12 15:34:24 2021

@author: loren
"""


#%% 9.11
        
class Canguro:
    def __init__(self,nombre,contenido=None):
        # Todo dato guardado en `self` es propio de esa instancia
        if contenido is None:
            contenido = []
        self.nombre = nombre
        self.contenido_marsupio = contenido
        
    def meter_en_marsupio(self,marsup):
        self.contenido_marsupio.append(marsup)

    def __str__(self):
        res = f'El canguro {self.nombre} tiene en su marsupio:\n '
        if len(self.contenido_marsupio) != 0: 
            for i in self.contenido_marsupio:
                res+= f'{object.__str__(i)}\n'
        return res
                
#%%
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 9.11\n')        
    madre_canguro = Canguro('Madre')
    cangurito = Canguro('gurito')
    madre_canguro.meter_en_marsupio('billetera')
    madre_canguro.meter_en_marsupio('llaves del auto')
    madre_canguro.meter_en_marsupio(cangurito)
    print(madre_canguro)
    
    ejecutar("\nSe ejecuto tu programa")     