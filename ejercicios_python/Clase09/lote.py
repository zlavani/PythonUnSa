# -*- coding: utf-8 -*-
class Lote:
    def __init__(self, nombre, cajones, precio):
        # Todo dato guardado en `self` es propio de esa instancia
        self.nombre = nombre
        self.cajones = cajones
        self.precio = precio
    def __repr__(self):
        return f'\nDe la {self.nombre} hay {self.cajones} cajones y tienen un precio de {self.precio}'
    def costo(self):
        return self.cajones * self.precio

    def vender(self,venta):
        self.cajones-= venta

     

#%% 9.9
        
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 9.8\n')        
    import sys
    sys.path.insert(0, '../Clase07')
    import fileparse
    
    
    with open('../Data/camion.csv') as lineas:
        camion_dicts = fileparse.parse_csv_67(lineas, select = ['nombre', 'cajones', 'precio'], types = [str, int, float])
    
    camion = [Lote(d['nombre'], d['cajones'], d['precio']) for d in camion_dicts]
    print(camion)   
    
    ejecutar("\nSe ejecuto tu programa")        
        

