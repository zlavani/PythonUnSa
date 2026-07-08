def archivos_png(ubicacion):
    lista = []
    import os
    for root, dirs, files in os.walk(ubicacion):
       for name in files:
           if name.endswith(".png"):
               # print(os.path.join(name))
               lista.append(os.path.join(name))
    lista.sort() 
    return lista
              

#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 8.4\n')
    
    ubicacion = '../Data/Clase06'
    print(f'Los archivos .png de {ubicacion} son:')
    q = archivos_png(ubicacion)
    print(q)
    ejecutar("\nSe ejecuto tu programa")
    

    