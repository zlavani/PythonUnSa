# -*- coding: utf-8 -*-
"""
Created on Sun Nov 21 09:40:13 2021

@author: Luciana
"""

# Objetivo: ajustar mediante un modelo los datos de los casos totales, lo caso con internación y los fallecidos
# por covid-19 en función del tiempo para cada provincia seleccionada.

# Luego empleando ese modelo grafiacar cuál hubiera sido la curva de crecimientos de cada uno de ese tipo de casos
# si no se hubiera continuado la vacunación de la población.
# %%
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn import linear_model
from datetime import datetime

import leer_tabla


# %% Función pot() para generar las potencias de x para evaluar los diferentes grados de ajuste polinómico del modelo
def pot(x, n):
    """Permite generar las potencias de x"""
    X = x.reshape(-1, 1)
    for i in range(n-1):
        X = np.concatenate((X, (x**(i+2)).reshape(-1, 1)), axis=1)
    return X

# %%
# Selección del mejor modelo teniendo en cuenta el error cuadrático medio y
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
    for n in range(1, N):
        X = pot(x, n)
        ajuste_lineal = linear_model.LinearRegression()
        ajuste_lineal.fit(X, y)
        errores_lineal = y - ajuste_lineal.predict(X)
        ecm = (errores_lineal**2).mean()
        aic = AIC(y.shape[0], ecm, n+1)
        aices.append(aic)
        print(f"Grado del polinomio: {n}")
        print(f"Cantidad de parámetros: {n+1}")
        print(f"ECM: {ecm}")
        print(f"AIC: {aic}")
        print("-----------------------------")

    # permite mostrar el grado del modelo que
    grado_menor_aic = np.argmin(aices) + 1

    return grado_menor_aic

# %% Aplicar el modelo seleccionado para predecir el comportamiento de las curvas de cada tipo de caso
# confirmado, con internación y fallecidos


def creador_fechas():
    from datetime import timedelta, date

    def daterange(date1, date2):
        for n in range(int((date2 - date1).days)+1):
            yield date1 + timedelta(n)

    fechas = []
    start_dt = date(2020, 1, 1)
    end_dt = date(2021, 10, 21)
    for dt in daterange(start_dt, end_dt):
        fechas.append(dt.strftime("%Y-%m-%d"))
        # print(dt.strftime("%Y-%m-%d"))
    return fechas


# agregar fecha_perc (los valores se introducen como para crear un datetime)
def modelo_covid_mati(df_casos_acum_perc, tipo_caso, criterio, fecha_perc, N):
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

    df_casos_acum_perc = leer_tabla.filtrar_datos(
        df_casos_acum_perc, tipo_caso, criterio)  # CAMBIO

    df_casos_acum_perc = leer_tabla.ordenar_formato_tiempo(
        df_casos_acum_perc, "fecha_diagnostico")

    df_casos_acum_perc = df_casos_acum_perc.set_index(
        pd.DatetimeIndex(df_casos_acum_perc["fecha"]))

    # df_casos_acum_perc_filt = df_casos_acum_perc[:datetime(2021,07,19)]
    df_casos_acum_perc_filt = df_casos_acum_perc.copy()
    df_casos_acum_perc_filt = df_casos_acum_perc_filt[df_casos_acum_perc_filt['fecha'] <= '2021-07-19']

    df_casos_acum_perc["days_from_start"] = (
        df_casos_acum_perc.index - df_casos_acum_perc.index[0]).days
    df_casos_acum_perc  # verificar si funciona
    df_casos_acum_perc_filt["days_from_start"] = (
        df_casos_acum_perc_filt.index - df_casos_acum_perc_filt.index[0]).days
    df_casos_acum_perc_filt  # verificar si funciona

    x = df_casos_acum_perc["days_from_start"]
    x = x.to_numpy()
    y = df_casos_acum_perc['fecha_diagnostico'] = df_casos_acum_perc['fecha_diagnostico'].cumsum()
    print(df_casos_acum_perc)
    # o especificar cómo e llama esta variable x en el df de las sumas acumuladas
    x_filt = df_casos_acum_perc_filt["days_from_start"]
    x_filt = x_filt.to_numpy()
    # aquí se refiere al numero de casos acumulados que pueden ser casos confirmados, con internación, o fallecidos
    y_filt = df_casos_acum_perc_filt['fecha_diagnostico'] = df_casos_acum_perc_filt['fecha_diagnostico'].cumsum(
    )

    grado_menor_aic = calculo_mejor_modelo(x, y, N)

    # ajuste del modelo y prediccion
    # armar la grilla de cantidad de días para poder aplicar el modelo seleccionado
    grilla_x = np.linspace(1, x_filt[-1], len(y_filt))
    #grilla_ajuste = pot(grilla_x, grado_menor_aic)
    grilla_ajuste = pot(grilla_x, grado_menor_aic)

    grilla_x_total = np.linspace(1, 600, len(y))
    #grilla_ajuste_total = pot(grilla_x_total, grado_menor_aic)
    grilla_ajuste_total = pot(grilla_x_total, grado_menor_aic)
    ajuste_lineal = linear_model.LinearRegression()
    ajuste_lineal.fit(grilla_ajuste, y_filt)
    grilla_y_ajust = ajuste_lineal.predict(grilla_ajuste_total).reshape(-1, 1)

    return (x, y, grilla_ajuste_total, grilla_y_ajust, grado_menor_aic)


# agregar fecha_perc (los valores se introducen como para crear un datetime)
def modelo_covid(df_casos_acum_perc, tipo_caso, criterio, fecha_perc, N):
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

    df_casos_acum_perc = leer_tabla.filtrar_datos(
        df_casos_acum_perc, tipo_caso, criterio)  # CAMBIO
    df_casos_acum_perc = leer_tabla.ordenar_formato_tiempo(
        df_casos_acum_perc, "fecha_diagnostico")

    df_casos_acum_perc = df_casos_acum_perc.set_index(
        pd.DatetimeIndex(df_casos_acum_perc["fecha"]))

    #df_casos_acum_perc_filt = df_casos_acum_perc_formosa[:datetime(2021,7,19)]
    #df_casos_acum_perc_filt = df_casos_acum_perc_formosa[df_casos_acum_perc_formosa['fecha'] <= '2021-07-19']
    anio, mes, dia = fecha_perc
    fecha = datetime(int(anio), int(mes), int(dia))
    print(fecha)
    df_casos_acum_perc_filt = df_casos_acum_perc.loc[:fecha].copy()

    df_casos_acum_perc_filt["days_from_start"] = (
        df_casos_acum_perc_filt.index - df_casos_acum_perc_filt.index[0]).days
    df_casos_acum_perc_filt  # verificar si funciona

    print(df_casos_acum_perc_filt)

    # o especificar cómo e llama esta variable x en el df de las sumas acumuladas
    x = df_casos_acum_perc_filt["days_from_start"]
    x = x.to_numpy()

    y = df_casos_acum_perc_filt['fecha_diagnostico'] = df_casos_acum_perc_filt['fecha_diagnostico'].cumsum(
    )
    print(y)  # aquí se refiere al numero de casos acumulados que pueden ser casos confirmados, con internación, o fallecidos

    grado_menor_aic = calculo_mejor_modelo(x, y, N)

    # ajuste del modelo
    # armar la grilla de cantidad de días para poder aplicar el modelo seleccionado
    grilla_x = np.linspace(1, len(df_casos_acum_perc_filt.axes[0]), len(y))
    # genero las x para el menor aic
    grilla_ajuste = pot(grilla_x, grado_menor_aic)

    ajuste_lineal = linear_model.LinearRegression()
    fit_model = ajuste_lineal.fit(grilla_ajuste, y)
    grilla_y_ajust = fit_model.predict(grilla_ajuste)

    # predicción
    # armar la grilla de cantidad de días para poder aplicar el modelo seleccionado
    grilla_x_pre = np.linspace(1, 600, 1000)

    grilla_ajuste_pre = pot(grilla_x_pre, grado_menor_aic)

    grilla_y_ajust_pre = fit_model.predict(grilla_ajuste_pre)

    return (x, y, grilla_x, grilla_y_ajust, grilla_x_pre, grilla_y_ajust_pre, grado_menor_aic)


# %%
# EN EL ARCHIVO DE CÓDIGO A EJECUTAR DEBERÍA AGREGARSE:

columnas = ["residencia_provincia_nombre", "clasificacion_resumen",
            "fecha_diagnostico", "cuidado_intensivo", "fallecido"]
datos = leer_tabla.leer_tabla_columnas(
    'Covid19CasosConfirmadosEncabezados.csv', columnas)
datos.dropna()

#df_formosa = leer_tabla.filtrar_datos(datos,"residencia_provincia_nombre","Formosa")
#df_formosa_fecha_formateado_ordenado = leer_tabla.ordenar_formato_tiempo(df_formosa,"fecha_diagnostico")
#df_form = df_formosa_fecha_formateado_ordenado.set_index(pd.DatetimeIndex(df_formosa_fecha_formateado_ordenado["fecha"]))


# %%

# FORMOSA
df_casos_acum_perc_formosa = leer_tabla.filtrar_datos(
    datos, "residencia_provincia_nombre", "Formosa")
x_t_form, y_t_form, x_tot_form, y_tot_form, grado_tot_form = modelo_covid_mati(df_casos_acum_perc_formosa, "clasificacion_resumen", "Confirmado", fecha_perc=(
    2021, 7, 19), N=5)  # definir para cuántos días vamos a predecir y el máx grado de ajuste a probar
x_i_form, y_i_form, x_int_form, y_int_form, grado_int_form = modelo_covid_mati(
    df_casos_acum_perc_formosa, "cuidado_intensivo", "SI", fecha_perc=(2021, 7, 19), N=5)
x_f_form, y_f_form, x_falle_form, y_falle_form, grado_falle_form = modelo_covid_mati(
    df_casos_acum_perc_formosa, "fallecido", "SI", fecha_perc=(2021, 7, 19), N=5)


# %%
# TUCUMAN
df_casos_acum_perc_tucuman = leer_tabla.filtrar_datos(
    datos, "residencia_provincia_nombre", "Tucumán")
x_t_tuc, y_t_tuc, x_tot_tuc, y_tot_tuc, x_tot_tuc_pre, y_tot_tuc_pre, grado_tot_tuc = modelo_covid(
    df_casos_acum_perc_tucuman, "clasificacion_resumen", "Confirmado", fecha_perc=(2021, 7, 21), N=9)  # definir para cuántos días vamos a predecir y el máx grado de ajuste a probar
x_i_tuc, y_i_tuc, x_int_tuc, y_int_tuc, x_int_tuc_pre, y_int_tuc_pre, grado_int_tuc = modelo_covid(
    df_casos_acum_perc_tucuman, "cuidado_intensivo", "SI", fecha_perc=(2021, 7, 21), N=9)
x_f_tuc, y_f_tuc, x_falle_tuc, y_falle_tuc, x_falle_tuc_pre, y_falle_tuc_pre, grado_falle_tuc = modelo_covid(
    df_casos_acum_perc_tucuman, "fallecido", "SI", fecha_perc=(2021, 7, 21), N=9)

# BUENOS AIRES
df_casos_acum_perc_buenosaires = leer_tabla.filtrar_datos(
    datos, "residencia_provincia_nombre", "Buenos Aires")
x_t_bsas, y_t_bsas, x_tot_bsas, y_tot_bsas, x_tot_bsas_pre, y_tot_bsas_pre, grado_tot_bsas = modelo_covid(
    df_casos_acum_perc_buenosaires, "clasificacion_resumen", "Confirmado", fecha_perc=(2021, 7, 21), N=9)  # definir para cuántos días vamos a predecir y el máx grado de ajuste a probar
x_i_bsas, y_i_bsas, x_int_bsas, y_int_bsas, x_int_bsas_pre, y_int_bsas_pre, grado_int_bsas = modelo_covid(
    df_casos_acum_perc_buenosaires, "cuidado_intensivo", "SI", fecha_perc=(2021, 7, 21), N=9)
x_f_bsas, y_f_bsas, x_falle_bsas, y_falle_bsas, x_falle_bsas_pre, y_falle_bsas_pre, grado_falle_bsas = modelo_covid(
    df_casos_acum_perc_buenosaires, "fallecido", "SI", fecha_perc=(2021, 7, 21), N=9)

# CABA
df_casos_acum_perc_caba = leer_tabla.filtrar_datos(
    datos, "residencia_provincia_nombre", "CABA")
x_t_caba, y_t_caba, x_tot_caba, y_tot_caba, x_tot_caba_pre, y_tot_caba_pre, grado_tot_caba = modelo_covid(
    df_casos_acum_perc_caba, "clasificacion_resumen", "Confirmado", fecha_perc=(2021, 6, 30), N=9)  # definir para cuántos días vamos a predecir y el máx grado de ajuste a probar
x_i_caba, y_i_caba, x_int_caba, y_int_caba, x_int_caba_pre, y_int_caba_pre, grado_int_caba = modelo_covid(
    df_casos_acum_perc_caba, "cuidado_intensivo", "SI", fecha_perc=(2021, 6, 30), N=9)
x_f_caba, y_f_caba, x_falle_caba, y_falle_caba, x_falle_caba_pre, y_falle_caba_pre, grado_falle_caba = modelo_covid(
    df_casos_acum_perc_caba, "fallecido", "SI", fecha_perc=(2021, 6, 30), N=9)

# CORDOBA
df_casos_acum_perc_cordoba = leer_tabla.filtrar_datos(
    datos, "residencia_provincia_nombre", "Córdoba")
x_t_cor, y_t_cor, x_tot_cor, y_tot_cor, x_tot_cor_pre, y_tot_cor_pre, grado_tot_cor = modelo_covid(
    df_casos_acum_perc_cordoba, "clasificacion_resumen", "Confirmado", fecha_perc=(2021, 7, 16), N=9)  # definir para cuántos días vamos a predecir y el máx grado de ajuste a probar
x_i_cor, y_i_cor, x_int_cor, y_int_cor, x_int_cor_pre, y_int_cor_pre, grado_int_cor = modelo_covid(
    df_casos_acum_perc_cordoba, "cuidado_intensivo", "SI", fecha_perc=(2021, 7, 16), N=9)
x_f_cor, y_f_cor, x_falle_cor, y_falle_cor, x_falle_cor_pre, y_falle_cor_pre, grado_falle_cor = modelo_covid(
    df_casos_acum_perc_cordoba, "fallecido", "SI", fecha_perc=(2021, 7, 16), N=9)

# SANTA CRUZ
df_casos_acum_perc_santacruz = leer_tabla.filtrar_datos(
    datos, "residencia_provincia_nombre", "Santa Cruz")
x_t_sc, y_t_sc, x_tot_sc, y_tot_sc, x_tot_sc_pre, y_tot_sc_pre, grado_tot_sc = modelo_covid(df_casos_acum_perc_santacruz, "clasificacion_resumen", "Confirmado", fecha_perc=(
    2021, 7, 26), N=9)  # definir para cuántos días vamos a predecir y el máx grado de ajuste a probar
x_i_sc, y_i_sc, x_int_sc, y_int_sc, x_int_sc_pre, y_int_sc_pre, grado_int_sc = modelo_covid(
    df_casos_acum_perc_santacruz, "cuidado_intensivo", "SI", fecha_perc=(2021, 7, 26), N=9)
x_f_sc, y_f_sc, x_falle_sc, y_falle_sc, x_falle_sc_pre, y_falle_sc_pre, grado_falle_sc = modelo_covid(
    df_casos_acum_perc_santacruz, "fallecido", "Confirmado", fecha_perc=(2021, 7, 26), N=9)

# TIERRA DEL FUEGO
df_casos_acum_perc_tierraf = leer_tabla.filtrar_datos(
    datos, "residencia_provincia_nombre", "Tierra del Fuego")
x_t_tf, y_t_tf, x_tot_tf, y_tot_tf, x_tot_tf_pre, y_tot_tf_pre, grado_tot_tf = modelo_covid(df_casos_acum_perc_tierraf, "clasificacion_resumen", "Confirmado", fecha_perc=(
    2021, 7, 14), N=9)  # definir para cuántos días vamos a predecir y el máx grado de ajuste a probar
x_i_tf, y_i_tf, x_int_tf, y_int_tf, x_int_tf_pre, y_int_tf_pre, grado_int_tf = modelo_covid(
    df_casos_acum_perc_tierraf, "cuidado_intensivo", "SI", fecha_perc=(2021, 7, 14), N=9)
x_f_tf, y_f_tf, x_falle_tf, y_falle_tf, x_falle_tf_pre, y_falle_tf_pre, grado_falle_tf = modelo_covid(
    df_casos_acum_perc_tierraf, "fallecido", "SI", fecha_perc=(2021, 7, 14), N=9)


# %%Gráficos de ajuste de los modelos por provincia

plt.figure()

plt.subplot(1, 3, 1)
# sacare del df valores de totales para formosa
plt.scatter(x_t_form, y_t_form)
plt.plot(x_tot_form, y_tot_form, c="green",
         label=f"Casos totales. Ajuste de orden {grado_tot_form}")

plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title("Modelos para la provincia Formosa")

plt.subplot(1, 3, 2)
# sacare del df valores de intensiva para formosa
plt.scatter(x_i_form, y_i_form)
plt.plot(x_int_form, y_int_form, c="yellow",
         label=f"Casos graves. Ajuste de orden {grado_int_form}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
# sacare del df valores de fallecidos para formosa
plt.scatter(x_f_form, y_f_form)
plt.plot(x_falle_form, y_falle_form, c="red",
         label=f"Casos fallecidos. Ajuste de orden {grado_falle_form}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.tight_layout()
plt.show()

# %%
plt.figure()
plt.subplot(1, 3, 1)
plt.scatter(x_t_tuc, y_t_tuc)  # sacare del df valores de totales para tucuman
plt.plot(x_tot_tuc, y_tot_tuc, c="green",
         label=f"Casos totales. Ajuste de orden {grado_tot_tuc}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title("Modelos para la provincia Tucumán")

plt.subplot(1, 3, 2)
# sacare del df valores de intensiva para tucuman
plt.scatter(x_i_tuc, y_i_tuc)
plt.plot(x_int_tuc, y_int_tuc, c="yellow",
         label=f"Casos graves. Ajuste de orden {grado_int_tuc}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
# sacare del df valores de fallecidos para tucuman
plt.scatter(x_f_tuc, y_f_tuc)
plt.plot(x_falle_tuc, y_falle_tuc, c="red",
         label=f"Casos fallecidos. Ajuste de orden {grado_falle_tuc}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.tight_layout()
plt.show()


plt.figure()
plt.subplot(1, 3, 1)
# sacare del df valores de totales para Buenos Aires
plt.scatter(x_t_bsas, y_t_bsas)
plt.plot(x_tot_bsas, y_tot_bsas, c="green",
         label=f"Casos totales. Ajuste de orden {grado_tot_bsas}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title("Modelos para la provincia Buenos Aires")

plt.subplot(1, 3, 2)
# sacare del df valores de intensiva para Buenos Aires
plt.scatter(x_i_bsas, y_i_bsas)
plt.plot(x_int_bsas, y_int_bsas, c="yellow",
         label=f"Casos graves. Ajuste de orden {grado_int_bsas}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
# sacare del df valores de fallecidos para Buenos Aires
plt.scatter(x_f_bsas, y_f_bsas)
plt.plot(x_falle_bsas, y_falle_bsas, c="red",
         label=f"Casos fallecidos. Ajuste de orden {grado_falle_bsas}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.tight_layout()
plt.show()


plt.figure()
plt.subplot(1, 3, 1)
plt.scatter(x_t_caba, y_t_caba)  # sacare del df valores de totales para CABA
plt.plot(x_tot_caba, y_tot_caba, c="green",
         label=f"Casos totales. Ajuste de orden {grado_tot_caba}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title("Modelos para la provincia CABA")

plt.subplot(1, 3, 2)
plt.scatter(x_i_caba, y_i_caba)  # sacare del df valores de intensiva para CABA
plt.plot(x_int_caba, y_int_caba, c="yellow",
         label=f"Casos graves. Ajuste de orden {grado_int_caba}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
# sacare del df valores de fallecidos para CABA
plt.scatter(x_f_caba, y_f_caba)
plt.plot(x_falle_caba, y_falle_caba, c="red",
         label=f"Casos fallecidos. Ajuste de orden {grado_falle_caba}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.tight_layout()
plt.show()


plt.figure()
plt.subplot(1, 3, 1)
plt.scatter(x_t_cor, y_t_cor)  # sacare del df valores de totales para Córdoba
plt.plot(x_tot_cor, y_tot_cor, c="green",
         label=f"Casos totales. Ajuste de orden {grado_tot_cor}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title("Modelos para la provincia Córdoba")

plt.subplot(1, 3, 2)
# sacare del df valores de intensiva para Córdoba
plt.scatter(x_i_cor, y_i_cor)
plt.plot(x_int_cor, y_int_cor, c="yellow",
         label=f"Casos graves. Ajuste de orden {grado_int_cor}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
# sacare del df valores de fallecidos para Córdoba
plt.scatter(x_f_cor, y_f_cor)
plt.plot(x_falle_cor, y_falle_cor, c="red",
         label=f"Casos fallecidos. Ajuste de orden {grado_falle_cor}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.tight_layout()
plt.show()

plt.figure()
plt.subplot(1, 3, 1)
plt.scatter(x_t_sc, y_t_sc)  # sacare del df valores de totales para Santa Cruz
plt.plot(x_tot_sc, y_tot_sc, c="green",
         label=f"Casos totales. Ajuste de orden {grado_tot_sc}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title("Modelos para la provincia Santa Cruz")

plt.subplot(1, 3, 2)
# sacare del df valores de intensiva para Santa Cruz
plt.scatter(x_i_sc, y_i_sc)
plt.plot(x_int_sc, y_int_sc, c="yellow",
         label=f"Casos graves. Ajuste de orden {grado_int_sc}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
# sacare del df valores de fallecidos para Santa Cruz
plt.scatter(x_f_sc, y_f_sc)
plt.plot(x_falle_sc, y_falle_sc, c="red",
         label=f"Casos fallecidos. Ajuste de orden {grado_falle_sc}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.tight_layout()
plt.show()

plt.figure()
plt.subplot(1, 3, 3)
# sacare del df valores de totales para Tierra del Fuego
plt.scatter(x_t_tf, y_t_tf)
plt.plot(x_tot_tf, y_tot_tf, c="green",
         label=f"Casos totales. Ajuste de orden {grado_tot_tf}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.title("Modelos para la provincia Tierra del Fuego")

plt.subplot(1, 3, 3)
# sacare del df valores de intensiva para Tierra del Fuego
plt.scatter(x_i_tf, y_i_tf)
plt.plot(x_int_tf, y_int_tf, c="yellow",
         label=f"Casos graves. Ajuste de orden {grado_int_tf}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
# sacare del df valores de fallecidos para Tierra del Fuego
plt.scatter(x_f_tf, y_f_tf)
plt.plot(x_falle_tf, y_falle_tf, c="red",
         label=f"Casos fallecidos. Ajuste de orden {grado_falle_tf}")
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.tight_layout()
plt.show()


# %% # Gráficos de predicciones en el tiempo especificado y de datos reales por provincia

plt.figure()
plt.subplot(1, 3, 1)
plt.title("Casos totales predichos vs casos reales para Formosa")
plt.plot(x_tot_form_pre, y_tot_form_pre, c="green",
         label="Casos totales predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 2)
plt.title("Casos graves predichos vs casos reales para Formosa")
plt.plot(x_int_form_pre, y_int_form_pre,
         c="yellow", label="Casos graves predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
plt.title("Casos fallecidos predichos vs casos reales para Formosa")
plt.plot(x_falle_form_pre, y_falle_form_pre,
         c="red", label="Casos fallecidos predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.show()

# %%

plt.figure()
plt.subplot(1, 3, 1)
plt.title("Casos totales predichos vs casos reales para Tucumán")
plt.plot(x_tot_tuc_pre, y_tot_tuc_pre, c="green",
         label="Casos totales predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 2)
plt.title("Casos graves predichos vs casos reales para Tucumán")
plt.plot(x_int_tuc_pre, y_int_tuc_pre, c="yellow",
         label="Casos graves predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
plt.title("Casos fallecidos predichos vs casos reales para Tucumán")
plt.plot(x_falle_tuc_pre, y_falle_tuc_pre, c="red",
         label="Casos fallecidos predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.show


plt.figure()
plt.subplot(1, 3, 1)
plt.title("Casos totales predichos vs casos reales para Buenos Aires")
plt.plot(x_tot_bsas_pre, y_tot_bsas_pre, c="green",
         label="Casos totales predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 2)
plt.title("Casos graves predichos vs casos reales para Buenos Aires")
plt.plot(x_int_bsas_pre, y_int_bsas_pre,
         c="yellow", label="Casos graves predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
plt.title("Casos fallecidos predichos vs casos reales para Buenos Aires")
plt.plot(x_falle_bsas_pre, y_falle_bsas_pre,
         c="red", label="Casos fallecidos predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.show


plt.figure()
plt.subplot(1, 3, 1)
plt.title("Casos totales predichos vs casos reales para CABA")
plt.plot(x_tot_caba_pre, y_tot_caba_pre, c="green",
         label="Casos totales predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 2)
plt.title("Casos graves predichos vs casos reales para CABA")
plt.plot(x_int_caba_pre, y_int_caba_pre,
         c="yellow", label="Casos graves predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
plt.title("Casos fallecidos predichos vs casos reales para CABA")
plt.plot(x_falle_caba_pre, y_falle_caba_pre,
         c="red", label="Casos fallecidos predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.show


plt.figure()
plt.subplot(1, 3, 1)
plt.title("Casos totales predichos vs casos reales para Córdoba")
plt.plot(x_tot_cor_pre, y_tot_cor_pre, c="green",
         label="Casos totales predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 2)
plt.title("Casos graves predichos vs casos reales para Córdoba")
plt.plot(x_int_cor_pre, y_int_cor_pre, c="yellow",
         label="Casos graves predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
plt.title("Casos fallecidos predichos vs casos reales para Córdoba")
plt.plot(x_falle_cor_pre, y_falle_cor_pre, c="red",
         label="Casos fallecidos predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.show


plt.figure()
plt.subplot(1, 3, 1)
plt.title("Casos totales predichos vs casos reales para Santa Cruz")
plt.plot(x_tot_sc_pre, y_tot_sc_pre, c="green",
         label="Casos totales predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 2)
plt.title("Casos graves predichos vs casos reales para Santa Cruz")
plt.plot(x_int_sc_pre, y_int_sc_pre, c="yellow",
         label="Casos graves predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
plt.title("Casos fallecidos predichos vs casos reales para Santa Cruz")
plt.plot(x_falle_sc_pre, y_falle_sc_pre, c="red",
         label="Casos fallecidos predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.show


plt.figure()
plt.subplot(1, 3, 1)
plt.title("Casos totales predichos vs casos reales para Tierra del Fuego")
plt.plot(x_tot_tf_pre, y_tot_tf_pre, c="green",
         label="Casos totales predichos")
plt.plot()  # aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 2)
plt.title("Casos graves predichos vs casos reales para Tierra del Fuego")
plt.plot(x_int_tf_pre, y_int_tf_pre, c="yellow",
         label="Casos graves predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')

plt.subplot(1, 3, 3)
plt.title("Casos fallecidos predichos vs casos reales para Tierra del Fuego")
plt.plot(x_falle_tf_pre, y_falle_tf_pre, c="red",
         label="Casos fallecidos predichos")
# plt.plot() #aquí agregar los gráficos de los casos acumulados totales
plt.xlabel('Cantidad de días')
plt.ylabel('Cantidad de casos')
plt.show
