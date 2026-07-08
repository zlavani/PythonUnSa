# -*- coding: utf-8 -*-
"""
Created on Tue Nov 23 14:32:48 2021

@author: vazqu
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn import linear_model
from datetime import datetime

import leer_tabla



#%% Función pot() para generar las potencias de x para evaluar los diferentes grados de ajuste polinómico del modelo
def pot(x,n):
    """Permite generar las potencias de x"""
    X = x.reshape(-1,1)
    for i in range(n-1):
        X = np.concatenate((X,(x**(i+2)).reshape(-1,1)),axis=1)
    return X

#%% 
#Selección del mejor modelo teniendo en cuenta el error cuadrático medio y
# el criterio de información de Akaike

def AIC(k, ecm, num_params):
    """Calcula el AIC de una regresión lineal múltiple de "num_params" parámetros,
    ajustada sobre una muestra de "k" elementos, y que da lugar a un error
    cuadrático medio "ecm"."""
    aic = k * np.log(ecm) + 2 * num_params
    return aic


def calculo_mejor_modelo(x, y, N):
    """Calcula el grado del mejor modelo en base al criterio de información de 
    Akaike. Recibe los valores de la variable independiente "x", de la variable
    dependiente "y", y del máximo grado del modelo a evaluar "N"."""
    aices = []
    for n in range(1,N):
        X = pot(x,n)
        ajuste_lineal = linear_model.LinearRegression()
        ajuste_lineal.fit(X,y)
        errores_lineal = y - ajuste_lineal.predict(X)
        ecm = (errores_lineal**2).mean()
        aic = AIC(y.shape[0], ecm, n+1)
        aices.append(aic)
        print(f"Grado del polinomio: {n}")
        print(f"Cantidad de parámetros: {n+1}")
        print(f"ECM: {ecm}")
        print(f"AIC: {aic}")
        print("-----------------------------")
    
    grado_menor_aic = np.argmin(aices) + 1  #permite mostrar el grado del modelo que     
   
    return grado_menor_aic


#%%


columnas = ["residencia_provincia_nombre","clasificacion_resumen","fecha_diagnostico", "cuidado_intensivo","fallecido"]
datos = leer_tabla.leer_tabla_columnas('Covid19CasosConfirmadosEncabezados.csv',columnas)
datos.dropna()








#Caso Formosa
df_casos_acum_perc_formosa = leer_tabla.filtrar_datos(datos,"residencia_provincia_nombre","Formosa")




def modelo_covid(df_casos_acum_perc, tipo_caso, criterio, fecha_perc, N = 20): #agregar fecha_perc (los valores se introducen como para crear un datetime)
    """Recibe un dataframe con los casos acumulados por día (hasta cierto percentil previamente calculado)
    para una provincia dada, y modela la curva de crecimiento del número de casos 
    hasta fecha especificada "fercha_perc", de acuerdo al "tipo_caso"
    ("clasificacion_resumen", "cuidado_intensivo", "fallecido"). Indicar el grado máximo
    "N" del modelo a evaluar.
    Pos: devuelve una tupla con 6 valores correspondientes a "x", "y" y 2 grillas de x e y  
    para  los datos reales ajustados con un modelo seleccionado (grilla_x, grilla_y_ajust)
    y del número de casos para la cantidad de días especificada predichos 
    por el modelo seleccionado (grilla_x_pre, grilla_y_pre) y el orden del modelo de ajuste.
    """
    

    df_casos_acum_perc = leer_tabla.ordenar_formato_tiempo(df_casos_acum_perc,"fecha_diagnostico")
    df_casos_acum_perc = df_casos_acum_perc.set_index(pd.DatetimeIndex(df_casos_acum_perc["fecha"]))
    
    
    df_casos_acum_perc_filt = df_casos_acum_perc.copy()

    df_casos_acum_perc_filt = df_casos_acum_perc_filt[df_casos_acum_perc_filt['fecha'] <= fecha_perc]
    
    df_casos_acum_perc["days_from_start"] = (df_casos_acum_perc.index - df_casos_acum_perc.index[0]).days; df_casos_acum_perc #verificar si funciona
    df_casos_acum_perc_filt["days_from_start"] = (df_casos_acum_perc_filt.index - df_casos_acum_perc_filt.index[0]).days; df_casos_acum_perc_filt #verificar si funciona
    
    x = df_casos_acum_perc["days_from_start"]
    x = x.to_numpy()
    y = df_casos_acum_perc['fecha_diagnostico'] = df_casos_acum_perc['fecha_diagnostico'].cumsum()
    
    x_filt = df_casos_acum_perc_filt["days_from_start"] # o especificar cómo e llama esta variable x en el df de las sumas acumuladas
    x_filt = x_filt.to_numpy()
    y_filt = df_casos_acum_perc_filt['fecha_diagnostico'] = df_casos_acum_perc_filt['fecha_diagnostico'].cumsum() # aquí se refiere al numero de casos acumulados que pueden ser casos confirmados, con internación, o fallecidos
    
    grado_menor_aic = calculo_mejor_modelo(x, y, N)
    

    grilla_x = np.linspace(1,x_filt[-1],len(y_filt)) #armar la grilla de cantidad de días para poder aplicar el modelo seleccionado
    grilla_ajuste = pot(grilla_x, grado_menor_aic)
    #grilla_ajuste = pot(grilla_x, 4)
    grilla_x_total = np.linspace(1,x[-1],len(y))
    grilla_ajuste_total = pot(grilla_x_total, grado_menor_aic)
    #grilla_ajuste_total = pot(grilla_x_total, 4)
    ajuste_lineal = linear_model.LinearRegression()
    ajuste_lineal.fit(grilla_ajuste,y_filt)
    grilla_y_ajust = ajuste_lineal.predict(grilla_ajuste_total).reshape(-1,1)
    
    return (x, y, grilla_x_total, grilla_y_ajust, grado_menor_aic)


# FORMOSA
df_casos_acum_perc_formosa = leer_tabla.filtrar_datos(datos,"residencia_provincia_nombre","Formosa")
x_f,y_f, grilla_x_total_f, grilla_y_ajust_f, grado_menor_aic_f  = modelo_covid(df_casos_acum_perc_formosa,'clasificacion_resumen', 'SI', '2021-07-19')


plt.scatter(x_f, y_f) 
plt.plot(grilla_x_total_f, grilla_y_ajust_f, c = "green", label = f"Casos totales. Ajuste de orden {grado_menor_aic_f}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title(f"Modelos para la provincia Formosa ajustando por grado {grado_menor_aic_f}")
plt.show()

#TUCUMAN

df_casos_acum_perc_tucuman = leer_tabla.filtrar_datos(datos,"residencia_provincia_nombre","Tucumán")
x_t,y_t, grilla_x_total_t, grilla_y_ajust_t, grado_menor_aic_t  = modelo_covid(df_casos_acum_perc_tucuman,'clasificacion_resumen', 'SI', '2021-07-21', N=6)


plt.scatter(x_t, y_t) 
plt.plot(grilla_x_total_t, grilla_y_ajust_t, c = "green", label = f"Casos totales. Ajuste de orden {grado_menor_aic_t}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title(f"Modelos para la provincia Tucumán ajustando por grado {grado_menor_aic_t}")
plt.show()


#BUENOS AIRES

df_casos_acum_perc_bsas = leer_tabla.filtrar_datos(datos,"residencia_provincia_nombre","Buenos Aires")
x_bs,y_bs, grilla_x_total_bs, grilla_y_ajust_bs, grado_menor_aic_bs  = modelo_covid(df_casos_acum_perc_bsas,'clasificacion_resumen', 'SI', '2021-07-21', N=6)


plt.scatter(x_bs, y_bs) 
plt.plot(grilla_x_total_bs, grilla_y_ajust_bs, c = "green", label = f"Casos totales. Ajuste de orden {grado_menor_aic_bs}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title(f"Modelos para la provincia Buenos Aires ajustando por grado {grado_menor_aic_bs}")
plt.show()


#CABA

df_casos_acum_perc_caba = leer_tabla.filtrar_datos(datos,"residencia_provincia_nombre","CABA")
x_ca,y_ca, grilla_x_total_ca, grilla_y_ajust_ca, grado_menor_aic_ca  = modelo_covid(df_casos_acum_perc_caba,'clasificacion_resumen', 'SI', '2021-06-30')


plt.scatter(x_ca, y_ca) 
plt.plot(grilla_x_total_ca, grilla_y_ajust_ca, c = "green", label = f"Casos totales. Ajuste de orden {grado_menor_aic_ca}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title(f"Modelos para la provincia CABA ajustando por grado {grado_menor_aic_ca}")
plt.show()



# SANTA CRUZ

df_casos_acum_perc_sta = leer_tabla.filtrar_datos(datos,"residencia_provincia_nombre","Santa Cruz")
x_sta,y_sta, grilla_x_total_sta, grilla_y_ajust_sta, grado_menor_aic_sta  = modelo_covid(df_casos_acum_perc_sta,'clasificacion_resumen', 'SI', '2021-07-26')


plt.scatter(x_sta, y_sta) 
plt.plot(grilla_x_total_sta, grilla_y_ajust_sta, c = "green", label = f"Casos totales. Ajuste de orden {grado_menor_aic_sta}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title(f"Modelos para la provincia Santa Cruz ajustando por grado {grado_menor_aic_sta}")
plt.show()



#Tierra del fuego

df_casos_acum_perc_fue = leer_tabla.filtrar_datos(datos,"residencia_provincia_nombre","Tierra del Fuego")
x_fue,y_fue, grilla_x_total_fue, grilla_y_ajust_fue, grado_menor_aic_fue  = modelo_covid(df_casos_acum_perc_fue,'clasificacion_resumen', 'SI', '2021-07-14', N=6)


plt.scatter(x_fue, y_fue) 
plt.plot(grilla_x_total_fue, grilla_y_ajust_fue, c = "green", label = f"Casos totales. Ajuste de orden {grado_menor_aic_fue}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title(f"Modelos para la provincia Tierra del Fuego ajustando por grado {grado_menor_aic_fue}")
plt.show()
