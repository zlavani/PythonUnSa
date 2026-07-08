# -*- coding: utf-8 -*-

#%% 10.2

class Camion:

    def __init__(self, lotes):
        self.lotes = lotes

    def __iter__(self):
        return self.lotes.__iter__()

    def __contains__(self, nombre):
        return any(lote.nombre == nombre for lote in self.lotes)

    def __len__(self):        
        return sum(1 for l in self.lotes)
    
    def __getitem__(self, number):        
        if isinstance(number, slice):
            return Camion(self.lotes[number])
        else:
            return self.lotes[number]
        
    def __str__(self):
        res = (f" Camion con {len(self.lotes)} lotes:\n")
        # res = ""
        if len(self.lotes) != 0: 
            for l in self.lotes:
                res+= f"Lote de {l.cajones} cajones de {l.nombre}, pagados a ${l.precio} cada uno.\n"
        else: 
            res+= ''+str(self.lotes)
        return res    

    def __repr__(self) :
        # return f'{type(self).__name__}(Lote({self.lotes.cajones},{self.lotes.nombre},{self.lotes.precio}))'
        res=''
        if len(self.lotes) > 1: 
            for l in self.lotes:
                res+= f"Lote({l.cajones},{l.nombre},{l.precio})"
        # elif len(self.lotes) == 1: 
        else:
            # res+= ''+str(self.lotes)
            res+= f"Lote({l.cajones},{l.nombre},{l.precio})"
        return res    

    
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
# print('Naranja' in camion)
# print(len(camion))
print(repr(camion[1:25]))
# print(camion.precio_total())

