#parsear_tabla
import pandas as pd
from datetime import date

def leer_tabla_columnas(nombre_archivo,columnas= None):
    '''
    Lee una tabla de datos en csv y devuelve un dataframe 
    que contiene las columnas indicadas como parametro en formato lista
    '''
    if columnas is None:
        return pd.read_csv(nombre_archivo)            
    data_raw = pd.read_csv(nombre_archivo)
    data_filtered = data_raw[columnas]
    return (data_filtered)


def formato_tiempo(df,columna_df):
    '''
    Recibe una columna de un dataframe 
    que contenga fechas en formato str 
    y la convierte en formato fecha
    '''
    for i in range(len(columna_df)):
        try:
            date_raw = columna_df[i]
            date_raw = date_raw.split('-')
            año = int(date_raw[0])
            mes = int(date_raw[1])
            dia = int(date_raw[2])
            date_formated = date(año, mes, dia)
            df[columna_df][i] = date_formated
        except:
            pass
    return (df)

def resumen_numero_tabla(df):
    '''
    Recibe un dataframe y devuelve un resumen estadisitico 
    de los valores numerico de la tabla
    '''
    columnas = df.columns
    for i in range(len(columnas)):
        try:
            nombre_columna = columnas[i]
            resumen = df[columnas[i]].describe()
            print(nombre_columna,resumen)
        except:
            pass

def filtrar_datos(df,columna,criterio):
    '''
    Recibe un dataframe y un criterio de filtrado, 
    devolviendo el df solo con los parametros que coinciden con el filtro
    '''
    columnas = df.columns
    for i in range(len(columnas)):
        is_criterio = df[columna] == criterio
        df_filtered = df[is_criterio]
    return (df_filtered)

def contar_datos(df,columna):
    '''
    Recibe un dataframe y un criterio de filtrado, 
    devolviendo una tabla con el conteo de cada parametro
    '''
    n_datos = df[columna].value_counts()
    n_datos = n_datos.reset_index()
    n_datos.rename(columns = {'index': 'fecha'}, inplace = True)
    return(n_datos)


def resumen_contar_datos(df,columna):
    '''
    Recibe un dataframe y un criterio de filtrado, 
    devolviendo una tabla con el conteo de cada parametro
    '''
    columnas = df.columns
    for i in range(len(columnas)):
        n_datos = df[columnas[i]].value_counts()
        print(n_datos)

def casos_por_fecha(df,provincia):
    casos_confirmados = filtrar_datos(df,'clasificacion_resumen','Confirmado')
    casos_confirmados = filtrar_datos(df,'residencia_provincia_nombre',provincia)
    for i in range(len(casos_confirmados)):
        fecha_datos = casos_confirmados["fecha_diagnostico"].value_counts()
        return (fecha_datos)

def ordenar_formato_tiempo(df,columna_df):
    '''
    Recibe una columna de un dataframe 
    que contenga fechas en formato str 
    y la convierte en formato fecha
    '''
    df_fecha_formateado = formato_tiempo(df,columna_df)
    df_fecha_formateado = contar_datos(df_fecha_formateado,columna_df)
    df_fecha_formateado_ordenado = df_fecha_formateado.sort_values(by=["fecha"])
    return(df_fecha_formateado_ordenado)