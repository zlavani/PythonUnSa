# -*- coding: utf-8 -*-


def vida_en_segundos(fecha_nac):
    #transformo entrada
    from datetime import datetime
    date_object = datetime.strptime(fecha_nac, '%d/%m/%Y')

    #Dia de hoy
    import datetime
    fecha_hora = datetime.datetime.now()

    # Calculo de la diferencia
    dif = fecha_hora - date_object
    return float(dif.total_seconds())

#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 8.1\n')
    segundos = vida_en_segundos('11/08/1994')
    print(segundos)
    ejecutar("\nSe ejecuto tu programa")
    

    
    

