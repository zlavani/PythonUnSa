# -*- coding: utf-8 -*-
class Lote:
    def __init__(self, nombre, cajones, precio):
        # Todo dato guardado en `self` es propio de esa instancia
        self.nombre = nombre
        self.cajones = cajones
        self.precio = precio
    # def __repr__(self): # repr es representacion del objeto y str es lindo para el usuario
    #     return f'\nDe la {self.nombre} hay {self.cajones} cajones y tienen un precio de {self.precio}'
    def costo(self):
        return self.cajones * self.precio

    def vender(self,venta):
        self.cajones-= venta

    def __repr__(self) :
        return f'{self.cajones},{self.nombre},{self.precio}))'
    def __str__(self):
        return f'{self.cajones},{self.nombre}))'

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
    
#%%
milote = Lote('Naranja',100 ,32.2)
# print((milote))
print(milote.cajones)    
    

#%%
milote2 = Lote('Pera',100 ,12.5)
# print((milote2))
# milote2.cajones -=10  
print(milote2.cajones)  

#%% 
print(os.getcwd())


