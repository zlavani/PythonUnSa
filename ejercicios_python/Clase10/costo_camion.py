
import informe_final

def costo_camion(filename):
    '''
    Computa el precio total (cantidad * precio) de un archivo camion
    '''
    camion = informe_final.leer_camion(filename)
    return camion.precio_total()

#%%
costo = costo_camion('../Data/camion.csv')
print('Costo total:', costo)