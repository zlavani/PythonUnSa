# -*- coding: utf-8 -*-
"""
Created on Tue Oct 12 15:33:50 2021

@author: loren
"""


#%% 9.10

class Rectangulo:
    def __init__(self, punto1, punto2):
        # Todo dato guardado en `self` es propio de esa instancia
        self.punto1 = punto1
        self.punto2 = punto2
        
    def base(self):
        return self.cajones * self.precio

    def altura(self):
        self.cajones-= venta
        
    def area (self):
        self.cajones-= venta
    
    def __repr__(self):
        pass
    def __str__(self):
        pass    
    
class Punto():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'({self.x}, {self.y})'

    # Used with `repr()`
    def __repr__(self):
        return f'Punto({self.x}, {self.y})'   
    
