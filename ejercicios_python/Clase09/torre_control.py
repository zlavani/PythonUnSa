# -*- coding: utf-8 -*-
    
class TorreDeControl:
    '''Representa a una cola, con operaciones de encolar y desencolar.
    El primero en ser encolado es tambien el primero en ser desencolado.
    '''

    def __init__(self):
        '''Crea una cola vacia.'''
        self.arribos = []
        self.partidas = []

    def nuevo_arribo(self, x):
        '''Encola a arribos.'''
        self.arribos.append(x)
    
    def nueva_partida(self, x):
        '''Encola a partidas.'''
        self.partidas.append(x)

    def asignar_pista(self):
        '''Elimina el primer elemento de la cola y devuelve su valor. 
            Si la cola esta vacia, da aviso.'''
        if self.esta_vacia():
            print('No hay vuelos en espera.')

        if len(self.arribos) > 0:
            print(f'El vuelo {self.arribos[0]} aterrizó con éxito.')
            res = self.arribos.pop(0)
            return res
        elif len(self.partidas) > 0:
            print(f'El vuelo {self.partidas[0]} despegó con éxito.')
            res = self.partidas.pop(0)
            return res

    def esta_vacia(self):
        '''Devuelve 
        True si la cola esta vacia,False si no.'''
        return len(self.arribos) == 0 and len(self.partidas) == 0

    def ver_estado(self):
        res = "Vuelos esperando para aterrizar: <"
        res += ", ".join(self.arribos)
        res += ">\n"
        res += "Vuelos esperando para despegar: <"
        res += ", ".join(self.partidas)
        res += ">"
        print(res)
#%%
        
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 9.11\n')        
    torre = TorreDeControl()
    torre.nuevo_arribo('AR156')
    torre.nueva_partida('KLM1267')
    torre.nuevo_arribo('AR32')
    torre.ver_estado()
    torre.asignar_pista()
    torre.asignar_pista()
    torre.asignar_pista()
    torre.asignar_pista()
    ejecutar("\nSe ejecuto tu programa")     

# Vuelos esperando para aterrizar: AR156, AR32
# Vuelos esperando para despegar: KLM1267
# El vuelo AR156 aterrizó con éxito.
# El vuelo AR32 aterrizó con éxito.
# El vuelo KLM1267 despegó con éxito.
# No hay vuelos en espera.

