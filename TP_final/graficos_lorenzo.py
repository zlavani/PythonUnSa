# %%
# #analisis_datos
import plotly.express as px
from numpy.core.fromnumeric import size
from pandas.core import series
import seaborn as sns
import pandas as pd
import matplotlib.ticker as ticker
from scipy.signal import savgol_filter
from matplotlib.ticker import MaxNLocator
import numpy as np
import leer_tabla
import matplotlib.pyplot as plt
from datetime import timedelta, date

# %%
# Abrir la tabla, indicando en columnas cuales vamos a usar
columnas = ["sexo", "edad", "residencia_provincia_nombre",
            "clasificacion_resumen", "fecha_diagnostico", "fallecido"]
datos = leer_tabla.leer_tabla_columnas(
    'Covid19CasosConfirmadosEncabezados.csv', columnas)
datos = datos[datos['edad'] < 100]
datos = datos[datos['edad'] > 1]
datos.dropna()


# %% #todo LOLO DICT Y creador De FECHAS
def creador_dic_poblacion():
    pob = pd.read_csv('poblacion.csv', encoding='latin-1')
    return dict(zip(pob.Provin, pob.Cantidad))


pob_dict = creador_dic_poblacion()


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


fechas = creador_fechas()

# %%
# Resumen de la tabla:
descripcion = leer_tabla.leer_tabla_columnas(
    'Covid19CasosConfirmadosEncabezados.csv', columnas=None)
print(descripcion.columns)
# %%
# Graficos
# Distribucion de la edad
colors = ['lightgreen']
plt.hist(datos["edad"], color=colors)
plt.grid(axis='y', alpha=0.75)
plt.xlabel('Age (Years)', fontsize=15)
plt.ylabel('Frequency', fontsize=15)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.ylabel('Frequency', fontsize=15)
plt.title('Age Distribution Histogram', fontsize=15)
plt.show()

# %%
# Distribucion de la edad por sexo
colors = ['pink', 'lightblue']
plt.hist([leer_tabla.filtrar_datos(datos, 'sexo', 'F')["edad"], leer_tabla.filtrar_datos(
    datos, 'sexo', 'M')["edad"]], color=colors, label=['F', 'M'])
plt.grid(axis='y', alpha=0.75)
plt.xlabel('Age (Years)', fontsize=15)
plt.ylabel('Frequency', fontsize=15)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.ylabel('Frequency', fontsize=15)
plt.title('Age by sex Distribution Histogram', fontsize=15)
plt.legend(prop={'size': 10})

plt.show()

# %%
# Filtrar datos por provincia
provincia = leer_tabla.contar_datos(datos, "residencia_provincia_nombre")
fig, ax = plt.subplots()
ax.plot(provincia['fecha'],
        provincia['residencia_provincia_nombre'], color="black")
plt.xticks(rotation=90)
ax.set_xlabel("Provincia", fontdict={'fontsize': 14, 'fontweight': 'bold'})
ax.set_ylabel("Cantidad de casos registrados", fontdict={
              'fontsize': 14, 'fontweight': 'bold'})

plt.show()

# %% #todo Cantidad de casos registrados por provincia BAR
provincia = provincia[provincia['fecha'] != 'SIN ESPECIFICAR']

fig, ax = plt.subplots()
sns.barplot(x='fecha',
            y='residencia_provincia_nombre',
            data=provincia)
plt.xticks(rotation=90)
ax.set_xlabel("Provincia", fontdict={'fontsize': 14, 'fontweight': 'bold'})
ax.set_ylabel("Cantidad de casos registrados", fontdict={
              'fontsize': 14, 'fontweight': 'bold'})

plt.show()
# fig, ax = plt.subplots()
# ax.bar(provincia['fecha'],
# provincia['residencia_provincia_nombre'], color="black")

# plt.show()


# %%
# Filtrar datos por fecha
df_fecha_formateado_ordenado = leer_tabla.ordenar_formato_tiempo(
    datos, "fecha_diagnostico")
fig, ax = plt.subplots()
ax.plot(df_fecha_formateado_ordenado['fecha'],
        df_fecha_formateado_ordenado['fecha_diagnostico'])

# print((df_fecha_formateado_ordenado['fecha']))


ax.xaxis.set_major_locator(MaxNLocator(nbins=45))

for tick in ax.xaxis.get_major_ticks():
    tick.label.set_fontsize(5)
    tick.label.set_fontsize('x-small')
# plt.set_xlabel(,fontsize=18,fontweight="bold")


plt.xticks(rotation=90)
ax.set_xlabel('Fecha', fontdict={'fontsize': 14, 'fontweight': 'bold'})
ax.set_ylabel("Cantidad de casos registrados", fontdict={
              'fontsize': 14, 'fontweight': 'bold'})
plt.show()

# Plot the histogram thanks to the distplot function
# sns.distplot( a=df["sepal_length"], hist=True, kde=False, rug=False )


# %% #todo LOLO Totales

# Filtrar datos por fecha
df_fecha_formateado_ordenado = leer_tabla.ordenar_formato_tiempo(
    datos, "fecha_diagnostico")
fig, ax = plt.subplots()

ax.xaxis.set_major_locator(MaxNLocator(nbins=45))
for tick in ax.xaxis.get_major_ticks():
    tick.label.set_fontsize(5)
    tick.label.set_fontsize('x-small')

plt.xticks(rotation=90)
ax.set_xlabel('Fecha', fontdict={'fontsize': 14, 'fontweight': 'bold'})
ax.set_ylabel("Cantidad de casos registrados", fontdict={
              'fontsize': 14, 'fontweight': 'bold'})

ax.bar(df_fecha_formateado_ordenado['fecha'],
       df_fecha_formateado_ordenado['fecha_diagnostico'], width=1, color='royalblue')

# window size 51, polynomial order 3
yhat = savgol_filter(df_fecha_formateado_ordenado['fecha_diagnostico'], 51, 3)
plt.plot(df_fecha_formateado_ordenado['fecha'], yhat, color='red')

plt.show()


# %% #todo CANTIDAD DE CASOS TOTALES ACUMULADOS


def casos_totales_argentina():
    # Se prepara e DF
    df_fecha_formateado_ordenado = leer_tabla.ordenar_formato_tiempo(
        datos, "fecha_diagnostico")
    df_fecha_formateado_ordenado['fecha_diagnostico_acum'] = df_fecha_formateado_ordenado['fecha_diagnostico'].cumsum(
    )

    # Figura
    fig, ax = plt.subplots()
    plt.xticks(rotation=90)
    ax.plot(df_fecha_formateado_ordenado['fecha'],
            df_fecha_formateado_ordenado['fecha_diagnostico_acum'])
    ax.xaxis.set_major_locator(MaxNLocator(nbins=45))
    ax.set_xlabel('Fecha', fontdict={'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylabel(f'Cantidad de casos acumulados', fontdict={
        'fontsize': 14, 'fontweight': 'bold'})
    plt.show()


casos_totales_argentina()

# %% #todo CANTIDAD DE CASOS POR PROVINCIA EN UN GRAFICO


def cantidad_casos_prov_2(provincia, color_histo=None, color_ajuste=None):
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia_fecha_formateado_ordenado = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")
    df_provincia_fecha_formateado_ordenado = df_provincia_fecha_formateado_ordenado[
        df_provincia_fecha_formateado_ordenado['fecha'] > '2020-01-01']
    plt.xticks(rotation=90)
    plt.bar(df_provincia_fecha_formateado_ordenado['fecha'],
            df_provincia_fecha_formateado_ordenado['fecha_diagnostico'],
            width=1, color=color_histo, label=provincia)


def cantidad_varias_prov(lista):
    # Creamos figura
    fig, ax = plt.subplots(figsize=(8, 6))

    # Se agrega graf de cada provincia
    for prov in lista:
        cantidad_casos_prov_2(prov)
    # ax.margins(x=0.02)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=45))
    for tick in ax.xaxis.get_major_ticks():
        tick.label.set_fontsize(5)
        tick.label.set_fontsize('x-small')
    ax.set_xlabel('Fecha', fontdict={'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylabel(f"Cantidad de casos registrados \n en provincia",
                  fontdict={'fontsize': 14, 'fontweight': 'bold'})
    plt.legend()
    plt.show()


prov = ['Buenos Aires', 'CABA', 'Córdoba',
        'Tierra del Fuego', 'Formosa', 'Tucumán', 'Santa Cruz']
cantidad_varias_prov(prov)


# %% #todo CANTIDAD DE CASOS POR PROVINCIA

def cantidad_casos_prov(provincia, color_histo=None, color_ajuste=None):
    # Filtramos el DF
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia_fecha_formateado_ordenado = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")

    # Graficamos
    fig, ax = plt.subplots()
    plt.xticks(rotation=90)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=45))
    for tick in ax.xaxis.get_major_ticks():
        tick.label.set_fontsize(5)
        tick.label.set_fontsize('x-small')
    ax.set_xlabel('Fecha', fontdict={'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylabel(f"Cantidad de casos registrados \n en {provincia}",
                  fontdict={'fontsize': 14, 'fontweight': 'bold'})

    plt.bar(df_provincia_fecha_formateado_ordenado['fecha'],
            df_provincia_fecha_formateado_ordenado['fecha_diagnostico'],
            width=1, color=color_histo, label=provincia)

    # Ajuste para Segunda curva en el mismo grafico
    # window size 51, polynomial order 3
    yhat = savgol_filter(
        df_provincia_fecha_formateado_ordenado['fecha_diagnostico'], 51, 3)
    plt.plot(
        df_provincia_fecha_formateado_ordenado['fecha'], yhat, color=color_ajuste)
    plt.show()


# Se prepara la fig y se selecciona la provincia y sus colores
cantidad_casos_prov('Buenos Aires', 'lightgreen', 'r')


# %% #todo CASOS ACUMULADO EN UNA PROVINCIA


def rel_fecha_prov_acum(provincia, color='blue'):
    provincia = provincia
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia_fecha_formateado_ordenado = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")
    df_provincia_fecha_formateado_ordenado['fecha_diagnostico'] = df_provincia_fecha_formateado_ordenado['fecha_diagnostico'].cumsum(
    )
    fig, ax = plt.subplots(figsize=(8, 6))
    plt.xticks(rotation=90)

    ax.plot(df_provincia_fecha_formateado_ordenado['fecha'],
            df_provincia_fecha_formateado_ordenado['fecha_diagnostico'], color=color)
    from matplotlib.ticker import MaxNLocator
    ax.xaxis.set_major_locator(MaxNLocator(nbins=45))

    ax.set_xlabel('Fecha', fontdict={'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylabel(f'Cantidad de casos registrados {provincia}', fontdict={
                  'fontsize': 14, 'fontweight': 'bold'})
    plt.legend()
    plt.show()


rel_fecha_prov_acum('Buenos Aires', 'red')
# rel_fecha_prov_acum('Jujuy')
# Lo del color lo puse por si en algún momento queremos separarlos de alguna forma. Pero de última desaparece sin drama.
# Tranquilamente esto lo podemos generar en las otras tablas (la de fallecidos, la de vacunas, etc...)

# %% #todo CANTIDAD DE CASOS ACUMULADO VARIAS PROVINCIAS
# Una función que dada una provincia (y optativamente un color) nos de el gráfico de los casos acumulados)


def rel_fecha_prov_acum_1(provincia, colorprov):
    # filtra los datos y plotea
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia_fecha_formateado_ordenado = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")

    df_provincia_fecha_formateado_ordenado['fecha_diagnostico_acumulado'] = df_provincia_fecha_formateado_ordenado['fecha_diagnostico'].cumsum(
    )

    plt.plot(df_provincia_fecha_formateado_ordenado['fecha'],
             df_provincia_fecha_formateado_ordenado['fecha_diagnostico_acumulado'],
             label=provincia, color=colorprov)


def acumulados_varias_prov(lista, listacolor):
    # Corre para las provincias de la lista y plotea en un grafico
    fig, ax = plt.subplots(figsize=(8, 6))

    for i, prov in enumerate(lista):
        # print(prov, i)
        rel_fecha_prov_acum_1(prov, listacolor[i])
    ax.xaxis.set_major_locator(MaxNLocator(nbins=30))
    # for tick in ax.xaxis.get_major_ticks():
    #     tick.label.set_fontsize(5)
    #     tick.label.set_fontsize('x-small')
    ax.set_xlabel('Fecha', fontdict={
        'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylim(1)
    # ax.margins(x=0)
    ax.set_ylabel('Cantidad de casos acumulados \n en distintas provincias', fontdict={
        'fontsize': 14, 'fontweight': 'bold'})
    plt.xticks(rotation=90)
    plt.legend()
    plt.show()


prov = ['Buenos Aires', 'CABA', 'Córdoba',
        'Tierra del Fuego', 'Formosa', 'Tucumán', 'Santa Cruz']
colores = ['b',     'g',    'c',
           'r',            'm',    'y',        'orange']
acumulados_varias_prov(prov, colores)

# %% # %% #todo CANTIDAD DE CASOS ACUMULADO VARIAS PROVINCIAS V2

def rel_fecha_prov_acum_2(provincia):
    # filtra los datos y plotea
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia_fecha_formateado_ordenado = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")

    df_provincia_fecha_formateado_ordenado['fecha_diagnostico_acumulado'] = df_provincia_fecha_formateado_ordenado['fecha_diagnostico'].cumsum(
    )
    return df_provincia_fecha_formateado_ordenado


def calculo(lista):
    frames = []
    for prov in lista:
        df_prov = rel_fecha_prov_acum_2(prov)
        df_prov['prov'] = prov
        frames.append(df_prov)
    df_final = pd.concat(frames, sort=False)
    return df_final

prov = ['Buenos Aires', 'CABA', 'Córdoba',
        'Tierra del Fuego', 'Formosa', 'Tucumán', 'Santa Cruz']
dff = calculo(prov)
dff = dff[dff['fecha'] > '2020-01-01']
# %% #? Version PYExpress MOSTRAR
datafig = px.scatter(dff,
                     x='fecha',
                     y='fecha_diagnostico_acumulado',
                     color='prov',
                     labels={'fecha': 'Fecha', 'fecha_diagnostico_acumulado': 'Cantidad de Casos Acumulado', 'prov': 'Provincias'})
datafig.show()

# %% #? Version PLT
fig, ax = plt.subplots(figsize=(8, 6))
sns.lineplot(x="fecha",
             y="fecha_diagnostico_acumulado",
             hue="prov",
             data=dff, palette="deep")

ax.xaxis.set_major_locator(MaxNLocator(nbins=50))
for tick in ax.xaxis.get_major_ticks():
    tick.label.set_fontsize(5)
    tick.label.set_fontsize('x-small')
ax.set_xlabel('Casos Acumulados por Provincia', fontdict={
    'fontsize': 14, 'fontweight': 'bold'})
ax.set_ylabel('Cantidad de casos registrados', fontdict={
    'fontsize': 14, 'fontweight': 'bold'})
ax.margins(x=0)
ax.set_ylim(1)

plt.xticks(rotation=90)
plt.legend()
plt.show()


# %% #todo CANTIDAD DE CASOS 100000Hab


def cant_casos_100habitantes(provincia):
    """"Prepara el DF y agrega columnas para casos cada 100000 pers"""
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia_orden = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")
    df_provincia_orden = df_provincia_orden.set_index('fecha')
    fechas = creador_fechas()
    df_provincia_orden = df_provincia_orden.reindex(fechas, fill_value=0)
    df_provincia_orden.reset_index(level=0, inplace=True)
    # print(df_provincia_orden.shape[0])

    df_provincia_orden['casos_previos'] = df_provincia_orden['fecha_diagnostico']

    df_provincia_orden['casos_previos'] = df_provincia_orden.casos_previos.rolling(
        14).mean()

    df_provincia_orden['casos_100'] = df_provincia_orden['casos_previos'].apply(
        lambda x: ((x/float(pob_dict[provincia]))*100000))
    df_provincia_orden["casos_100"] = df_provincia_orden["casos_100"].replace(
        np.nan, 0)
    df_provincia_orden = df_provincia_orden[
        df_provincia_orden['fecha'] > '2020-01-01']

    return df_provincia_orden


prov = ['Buenos Aires', 'CABA',
        'Córdoba', 'Tierra del Fuego',
        'Formosa', 'Tucumán',
        'Santa Cruz', 'Chubut']
colores = ['blue', 'g', 'c', 'r', 'm', 'y', 'orange', 'black']
nrow = 4
ncol = 2
fig, axes = plt.subplots(nrow, ncol, sharex='col',
                         sharey=True, figsize=(8, 10))
count = 0

for r in axes:
    # print(r)
    for i in r:
        df_list = cant_casos_100habitantes(prov[count])
        df_list = df_list.sort_values(by=["fecha"])
        i.margins(x=0)
        # i.plot o sns.lineplot (ax=i)
        i.plot(df_list['fecha'],
               df_list['casos_100'], color=colores[count])
        # i.set_xlim(df_list.fecha[0], df_list.fecha[-1])
        # i.grid(True)
        # i.autoscale(False)
        # line, = ax.plot(x, np.zeros(len(x)))
        # line.remove()
        # i.relim()
        # i.autoscale(True)
        from matplotlib.ticker import MaxNLocator
        plt.xticks(rotation=90)
        i.set_title(f'\n {prov[count]}')
        # fig.autofmt_xdate()
        i.xaxis.set_major_locator(MaxNLocator(nbins=35))

        for tick in i.xaxis.get_major_ticks():
            # plt.xticks(rotation=90)
            tick.label.set_rotation(90)
            tick.label.set_fontsize(5)
            tick.label.set_fontsize('x-small')
        count += 1

        # i.set_xlabel('Fecha')
        # i.set_ylabel(f'Casos cada')
# plt.setp(axes[-1, :], fig.xaxis.set_major_locator(MaxNLocator(nbins=45)))
# plt.set_shared_xlabel(axes, 'shared y label (a. u.)')
plt.setp(axes[-1, :], xlabel='Fecha')
plt.setp(axes[:, 0], ylabel='Casos Cada \n 100.000 Hab')
plt.suptitle("Cantidad de Casos por Provincia cada 100.000 Hab")
plt.show()

# %%
df_chu = cant_casos_100habitantes('Chubut')
df_chu["casos_100"] = df_chu["casos_100"].replace(np.nan, 0)
df_bs = cant_casos_100habitantes('Buenos Aires')
# %% #todo CANTIDAD DE CASOS ACUMULADOS 100000Hab


def cant_casos_100habitantes(provincia):
    """"Prepara el DF y agrega columnas para casos cada 100000 pers"""
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia_orden = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")
    df_provincia_orden = df_provincia_orden.set_index('fecha')
    fechas = creador_fechas()
    df_provincia_orden = df_provincia_orden.reindex(fechas, fill_value=0)
    df_provincia_orden.reset_index(level=0, inplace=True)
    print(df_provincia_orden.shape[0])

    df_provincia_orden['casos_previos'] = df_provincia_orden['fecha_diagnostico']

    df_provincia_orden['casos_previos'] = df_provincia_orden.casos_previos.rolling(
        14).mean()

    df_provincia_orden['casos_100'] = df_provincia_orden['casos_previos'].apply(
        lambda x: ((x/float(pob_dict[provincia]))*100000))
    df_provincia_orden["casos_100"] = df_provincia_orden["casos_100"].replace(
        np.nan, 0)
    df_provincia_orden = df_provincia_orden[
        df_provincia_orden['fecha'] > '2020-01-01']
    df_provincia_orden['casos_100_acumulado'] = df_provincia_orden['casos_100'].cumsum(
    )
    return df_provincia_orden


prov = ['Buenos Aires', 'CABA',
        'Córdoba', 'Tierra del Fuego',
        'Formosa', 'Tucumán',
        'Santa Cruz', 'Chubut']
colores = ['blue', 'g', 'c', 'r', 'm', 'y', 'orange', 'black']
nrow = 4
ncol = 2
fig, axes = plt.subplots(nrow, ncol, sharex='col',
                         sharey=True, figsize=(8, 10))
count = 0

for r in axes:
    # print(r)
    for i in r:
        df_list = cant_casos_100habitantes(prov[count])
        df_list = df_list.sort_values(by=["fecha"])
        i.margins(x=0)
        # i.plot o sns.lineplot (ax=i)
        i.plot(df_list['fecha'],
               df_list['casos_100_acumulado'], color=colores[count])
        # i.set_xlim(df_list.fecha[0], df_list.fecha[-1])
        # i.grid(True)
        # i.autoscale(False)
        # line, = ax.plot(x, np.zeros(len(x)))
        # line.remove()
        # i.relim()
        # i.autoscale(True)
        from matplotlib.ticker import MaxNLocator
        plt.xticks(rotation=90)
        i.set_title(f'\n {prov[count]}')
        # fig.autofmt_xdate()
        i.xaxis.set_major_locator(MaxNLocator(nbins=35))

        for tick in i.xaxis.get_major_ticks():
            # plt.xticks(rotation=90)
            tick.label.set_rotation(90)
            tick.label.set_fontsize(5)
            tick.label.set_fontsize('x-small')
        count += 1

        # i.set_xlabel('Fecha')
        # i.set_ylabel(f'Casos cada')

plt.setp(axes[-1, :], xlabel='Fecha')
plt.setp(axes[:, 0], ylabel='Casos Cada \n 100.000 Hab')
plt.suptitle("Cantidad de Casos acumulado \n por Provincia cada 100.000 Hab")
plt.show()


# %% #todo Casos 100000 pero en un grafico

def cant_casos_100habitantes(provincia, color_histo=None):
    """"Prepara el DF y agrega columnas para casos cada 100000 pers"""
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia_fecha_formateado__ordenado = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")
    df_provincia_fecha_formateado__ordenado[
        'casos_previos'] = df_provincia_fecha_formateado__ordenado['fecha_diagnostico']
    df_provincia_fecha_formateado__ordenado['casos_previos'] = df_provincia_fecha_formateado__ordenado.casos_previos.rolling(
        14).mean()

    df_provincia_fecha_formateado__ordenado['casos_100'] = df_provincia_fecha_formateado__ordenado['casos_previos'].apply(
        lambda x: ((x/float(pob_dict[provincia]))*100000))
    df_provincia_fecha_formateado__ordenado["casos_100"] = df_provincia_fecha_formateado__ordenado["casos_100"].replace(
        np.nan, 0)
    df_provincia_fecha_formateado__ordenado = df_provincia_fecha_formateado__ordenado[
        df_provincia_fecha_formateado__ordenado['fecha'] > '2020-01-01']
    plt.xticks(rotation=90)
    plt.bar(df_provincia_fecha_formateado__ordenado['fecha'],
            df_provincia_fecha_formateado__ordenado['casos_100'],
            width=1, color=color_histo, label=provincia)


def cantidad_varias_prov(lista):
    # Creamos figura
    fig, ax = plt.subplots(figsize=(8, 6))

    # Se agrega graf de cada provincia
    for i, prov in enumerate(lista):
        if i == 0:
            df = cant_casos_100habitantes(prov)
        else:
            df = cant_casos_100habitantes(prov, colores[i])
    ax.xaxis.set_major_locator(MaxNLocator(nbins=45))
    for tick in ax.xaxis.get_major_ticks():
        tick.label.set_fontsize(5)
        tick.label.set_fontsize('x-small')
    ax.set_xlabel('Fecha', fontdict={'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylabel(f"Cantidad de casos cada 100.000 habitantes \n en cada provincia",
                  fontdict={'fontsize': 14, 'fontweight': 'bold'})
    plt.legend()
    plt.show()


prov = ['Buenos Aires', 'CABA',
        'Córdoba', 'Tierra del Fuego',
        'Formosa', 'Tucumán',
        'Santa Cruz', 'Chubut']
colores = ['lightblue',     'g',    'c',
           'r',            'm',    'y',        'orange', 'grey']

cantidad_varias_prov(prov)


# %% #todo Cantidad de caso PYexpress MOSTRAR


def df_prov_cant_casos(provincia):
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia_fecha_formateado_ordenado = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")
    return df_provincia_fecha_formateado_ordenado


def cantidad_casos_prov_lista(lista):
    # Elegir cual provincia visualizarm
    frames = []
    for prov in lista:
        dfname = prov
        df_prov = df_prov_cant_casos(prov)
        df_prov['prov'] = prov
        # print(df_prov)
        frames.append(df_prov)
    # print(frames)
    df_final = pd.concat(frames, sort=False)
    return df_final


# prov = ['Tucumán', 'Santa Cruz']


prov = ['Buenos Aires', 'CABA', 'Córdoba',
        'Tierra del Fuego', 'Formosa', 'Tucumán', 'Santa Cruz']
dff = cantidad_casos_prov_lista(prov)
dff = dff[dff['fecha'] > '2020-01-01']

datafig = px.scatter(dff,
                     x='fecha',
                     y='fecha_diagnostico',
                     color='prov',
                     size='fecha_diagnostico',

                     labels={'fecha': 'Fecha', 'fecha_diagnostico': 'Cantidad de Casos'})

datafig.show()

################################################################

# * FALLECIDOS
# %% #todo FALLECIDOS TOT ARGEN
# Filtrar datos por fecha
df_provincia_fallecio = leer_tabla.filtrar_datos(
    datos, "fallecido", "SI")
df_provincia_fallecio_ordenado = leer_tabla.ordenar_formato_tiempo(
    df_provincia_fallecio, "fecha_diagnostico")
fig, ax = plt.subplots()
plt.xticks(rotation=90)
ax.xaxis.set_major_locator(MaxNLocator(nbins=45))

for tick in ax.xaxis.get_major_ticks():
    tick.label.set_fontsize(5)
    tick.label.set_fontsize('x-small')

ax.bar(df_provincia_fallecio_ordenado['fecha'],
       df_provincia_fallecio_ordenado['fecha_diagnostico'],
       color='tomato', width=1)

# window size 51, polynomial order 3
yhat = savgol_filter(
    df_provincia_fallecio_ordenado['fecha_diagnostico'], 51, 3)
plt.plot(df_provincia_fallecio_ordenado['fecha'],
         yhat, color='blue')


ax.set_xlabel('Fecha', fontdict={'fontsize': 10, 'fontweight': 'bold'})
ax.set_ylabel("Cantidad de fallecidos registrados", fontdict={
              'fontsize': 10, 'fontweight': 'bold'})
plt.title(f"Cantidad de fallecidos por COVID-19 en Argentina", fontsize=10)
plt.show()

# %% #todo FALLECIDOS TOT por provincia


def cantidad_fall_prov_2(provincia, color_histo=None, color_ajuste=None):
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)

    # Filtrar datos de fallecidos en una provincia por fecha
    df_provincia_fallecio = leer_tabla.filtrar_datos(
        df_provincia, "fallecido", "SI")
    df_provincia_fallecio_ordenado = leer_tabla.ordenar_formato_tiempo(
        df_provincia_fallecio, "fecha_diagnostico")
    df_provincia_fallecio_ordenado = df_provincia_fallecio_ordenado[
        df_provincia_fallecio_ordenado['fecha'] > '2020-01-01']
    plt.xticks(rotation=90)
    plt.bar(df_provincia_fallecio_ordenado['fecha'],
            df_provincia_fallecio_ordenado['fecha_diagnostico'],
            width=1, color=color_histo, label=provincia)


def fall_varias_prov(lista):
    # Creamos figura
    fig, ax = plt.subplots(figsize=(8, 6))

    # Se agrega graf de cada provincia
    for prov in lista:
        cantidad_fall_prov_2(prov)
    # ax.margins(x=0.02)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=45))
    for tick in ax.xaxis.get_major_ticks():
        tick.label.set_fontsize(5)
        tick.label.set_fontsize('x-small')
    ax.set_xlabel('Fecha', fontdict={'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylabel(f"Cantidad de fallecidos registrados \n por provincias",
                  fontdict={'fontsize': 14, 'fontweight': 'bold'})
    plt.legend()
    plt.show()


prov = ['Buenos Aires', 'CABA', 'Córdoba',
        'Tierra del Fuego', 'Formosa', 'Tucumán', 'Santa Cruz']
fall_varias_prov(prov)

# %% # todo FALLECIDOS ACUMULADOS


def fall_prov_acum(provincia, colorprov):
    # filtra los datos y plotea
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia = leer_tabla.filtrar_datos(
        df_provincia, "fallecido", "SI")
    df_provincia_ordenado = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")
    df_provincia_ordenado = df_provincia_ordenado[
        df_provincia_ordenado['fecha'] > '2020-03-12']
    df_provincia_ordenado['fecha_diagnostico_acumulado'] = df_provincia_ordenado['fecha_diagnostico'].cumsum()

    # print(df_provincia_ordenado[])
    plt.plot(df_provincia_ordenado['fecha'],
             df_provincia_ordenado['fecha_diagnostico_acumulado'],
             label=provincia, color=colorprov)


def fall_acumulados_varias_prov(lista, listacolor):
    # Corre para las provincias de la lista y plotea en un grafico
    fig, ax = plt.subplots(figsize=(8, 6))
    for i, prov in enumerate(lista):
        print(prov, i)
        fall_prov_acum(prov, listacolor[i])
    ax.xaxis.set_major_locator(MaxNLocator(nbins=34))
    # for tick in ax.xaxis.get_major_ticks():
    #     tick.label.set_fontsize(5)
    #     tick.label.set_fontsize('x-small')
    ax.set_ylim(0)
    ax.margins(x=0)
    ax.set_xlabel('Fecha', fontdict={
        'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylabel('Cantidad de fallecidos acumulados \n por provincias', fontdict={
        'fontsize': 14, 'fontweight': 'bold'})
    plt.xticks(rotation=90)
    plt.legend()
    plt.show()


prov = ['Buenos Aires', 'CABA', 'Córdoba', 'Tierra del Fuego', 'Formosa', 'Tucumán',
        'Santa Cruz']
colores = ['b',     'g',    'c',
           'r',            'm',    'y',        'orange']
fall_acumulados_varias_prov(prov, colores)
# %%
df_provincia = leer_tabla.filtrar_datos(
    datos, "residencia_provincia_nombre", 'CABA')
df_provincia = leer_tabla.filtrar_datos(
    df_provincia, "fallecido", "SI")
df_provincia_ordenado = leer_tabla.ordenar_formato_tiempo(
    df_provincia, "fecha_diagnostico")
df_provincia_ordenado = df_provincia_ordenado[
    df_provincia_ordenado['fecha'] > '2020-01-01']
df_provincia_ordenado['fecha_diagnostico_acumulado'] = df_provincia_ordenado['fecha_diagnostico'].cumsum()

# %% #todo CANTIDAD DE fallecidos 100000Hab


def cant_casos_100habitantes(provincia):
    """"Prepara el DF y agrega columnas para casos cada 100000 pers"""
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia = leer_tabla.filtrar_datos(df_provincia, "fallecido", "SI")
    df_provincia_orden = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")
    df_provincia_orden = df_provincia_orden.set_index('fecha')
    fechas = creador_fechas()
    df_provincia_orden = df_provincia_orden.reindex(fechas, fill_value=0)
    df_provincia_orden.reset_index(level=0, inplace=True)
    print(df_provincia_orden.shape[0])

    df_provincia_orden['casos_previos'] = df_provincia_orden['fecha_diagnostico']

    df_provincia_orden['casos_previos'] = df_provincia_orden.casos_previos.rolling(
        14).mean()

    df_provincia_orden['casos_100'] = df_provincia_orden['casos_previos'].apply(
        lambda x: ((x/float(pob_dict[provincia]))*100000))
    df_provincia_orden["casos_100"] = df_provincia_orden["casos_100"].replace(
        np.nan, 0)
    df_provincia_orden = df_provincia_orden[
        df_provincia_orden['fecha'] > '2020-01-01']

    return df_provincia_orden


prov = ['Buenos Aires', 'CABA',
        'Córdoba', 'Tierra del Fuego',
        'Formosa', 'Tucumán',
        'Santa Cruz', 'Chubut']
colores = ['blue', 'g', 'c', 'r', 'm', 'y', 'orange', 'black']
nrow = 4
ncol = 2
fig, axes = plt.subplots(nrow, ncol, sharex='col',
                         sharey=True, figsize=(8, 10))
count = 0

for r in axes:
    # print(r)
    for i in r:
        df_list = cant_casos_100habitantes(prov[count])
        df_list = df_list.sort_values(by=["fecha"])
        i.margins(x=0)
        # i.plot o sns.lineplot (ax=i)
        i.plot(df_list['fecha'],
               df_list['casos_100'], color=colores[count])
        from matplotlib.ticker import MaxNLocator
        plt.xticks(rotation=90)
        i.set_title(f'\n {prov[count]}')
        # fig.autofmt_xdate()
        i.xaxis.set_major_locator(MaxNLocator(nbins=20))

        for tick in i.xaxis.get_major_ticks():
            # plt.xticks(rotation=90)
            tick.label.set_rotation(90)
            tick.label.set_fontsize(5)
            tick.label.set_fontsize('x-small')
        count += 1

plt.setp(axes[-1, :], xlabel='Fecha')
plt.setp(axes[:, 0], ylabel='Fallecidos Cada \n 100.000 Hab')
plt.suptitle("Cantidad de Fallecidos por Provincia cada 100.000 Hab")
plt.show()

# %% #todo CANTIDAD DE CASOS Fallecidos ACUMU 100000Hab


def cant_casos_100habitantes(provincia):
    """"Prepara el DF y agrega columnas para casos cada 100000 pers"""
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)
    df_provincia = leer_tabla.filtrar_datos(df_provincia, "fallecido", "SI")
    df_provincia_orden = leer_tabla.ordenar_formato_tiempo(
        df_provincia, "fecha_diagnostico")
    df_provincia_orden = df_provincia_orden.set_index('fecha')
    fechas = creador_fechas()
    df_provincia_orden = df_provincia_orden.reindex(fechas, fill_value=0)
    df_provincia_orden.reset_index(level=0, inplace=True)
    print(df_provincia_orden.shape[0])

    df_provincia_orden['casos_previos'] = df_provincia_orden['fecha_diagnostico']

    df_provincia_orden['casos_previos'] = df_provincia_orden.casos_previos.rolling(
        14).mean()

    df_provincia_orden['casos_100'] = df_provincia_orden['casos_previos'].apply(
        lambda x: ((x/float(pob_dict[provincia]))*100000))
    df_provincia_orden["casos_100"] = df_provincia_orden["casos_100"].replace(
        np.nan, 0)
    df_provincia_orden = df_provincia_orden[
        df_provincia_orden['fecha'] > '2020-01-01']
    df_provincia_orden['casos_100_acumulado'] = df_provincia_orden['casos_100'].cumsum(
    )
    return df_provincia_orden


prov = ['Buenos Aires', 'CABA',
        'Córdoba', 'Tierra del Fuego',
        'Formosa', 'Tucumán',
        'Santa Cruz', 'Chubut']
colores = ['blue', 'g', 'c', 'r', 'm', 'y', 'orange', 'black']
nrow = 4
ncol = 2
fig, axes = plt.subplots(nrow, ncol, sharex='col',
                         sharey=True, figsize=(8, 10))
count = 0

for r in axes:
    # print(r)
    for i in r:
        df_list = cant_casos_100habitantes(prov[count])
        df_list = df_list.sort_values(by=["fecha"])
        i.margins(x=0)
        # i.plot o sns.lineplot (ax=i)
        i.plot(df_list['fecha'],
               df_list['casos_100_acumulado'], color=colores[count])
        # i.set_xlim(df_list.fecha[0], df_list.fecha[-1])
        # i.grid(True)
        # i.autoscale(False)
        # line, = ax.plot(x, np.zeros(len(x)))
        # line.remove()
        # i.relim()
        # i.autoscale(True)
        from matplotlib.ticker import MaxNLocator
        plt.xticks(rotation=90)
        i.set_title(f'\n {prov[count]}')
        # fig.autofmt_xdate()
        i.xaxis.set_major_locator(MaxNLocator(nbins=20))

        for tick in i.xaxis.get_major_ticks():
            # plt.xticks(rotation=90)
            tick.label.set_rotation(90)
            tick.label.set_fontsize(5)
            tick.label.set_fontsize('x-small')
        count += 1

        # i.set_xlabel('Fecha')
        # i.set_ylabel(f'Casos cada')

plt.setp(axes[-1, :], xlabel='Fecha')
plt.setp(axes[:, 0], ylabel='Fallecidos Acumulados Cada \n 100.000 Hab')
plt.suptitle(
    "Cantidad de fallecidos acumulado \n por Provincia cada 100.000 Hab")
plt.show()


# %% #todo Fallcidos

def df_fallecidos(provincia):
    df_provincia = leer_tabla.filtrar_datos(
        datos, "residencia_provincia_nombre", provincia)

    # Filtrar datos de fallecidos en una provincia por fecha
    df_provincia_fallecio = leer_tabla.filtrar_datos(
        df_provincia, "fallecido", "SI")
    df_provincia_fallecio_ordenado = leer_tabla.ordenar_formato_tiempo(
        df_provincia_fallecio, "fecha_diagnostico")
    fig, ax = plt.subplots()
    plt.xticks(rotation=90)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=45))

    for tick in ax.xaxis.get_major_ticks():
        tick.label.set_fontsize(5)
        tick.label.set_fontsize('x-small')

    ax.bar(df_provincia_fallecio_ordenado['fecha'],
           df_provincia_fallecio_ordenado['fecha_diagnostico'],
           color='tomato', width=1)

    # window size 51, polynomial order 3
    yhat = savgol_filter(
        df_provincia_fallecio_ordenado['fecha_diagnostico'], 51, 3)
    plt.plot(df_provincia_fallecio_ordenado['fecha'],
             yhat, color='firebrick')

    ax.set_xlabel(provincia, fontdict={'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylabel("Cantidad de casos", fontdict={
        'fontsize': 14, 'fontweight': 'bold'})
    plt.title(
        f"Cantidad de casos fallecidos por COVID-19 en {provincia}", fontsize=15)
    plt.show()


prov = ['Buenos Aires', 'CABA', 'Córdoba',
        'Tierra del Fuego', 'Formosa', 'Tucumán', 'Santa Cruz']
df_fallecidos('Buenos Aires')


###############################################################################################
# %% Datos de vacunacion
columnas = ['sexo', 'grupo_etario', 'jurisdiccion_residencia',
            'orden_dosis', 'fecha_aplicacion']
datos_vacunacion_subset = leer_tabla.leer_tabla_columnas(
    'datos_nomivac_covid19.csv', columnas)
#datos_vacunacion_subset = datos_vacunacion.iloc[1:100, :]
datos_vacunacion_subset = leer_tabla.filtrar_datos(
    datos_vacunacion_subset, 'jurisdiccion_residencia', 'Buenos Aires')
datos.dropna()

# %%
datos_vacunacion_subset_1 = leer_tabla.filtrar_datos(
    datos_vacunacion_subset, 'orden_dosis', 1)
datos_vacunacion_subset_2 = leer_tabla.filtrar_datos(
    datos_vacunacion_subset, 'orden_dosis', 2)
df_fecha_formateado_ordenado_1 = leer_tabla.ordenar_formato_tiempo(
    datos_vacunacion_subset_1, 'fecha_aplicacion')
df_fecha_formateado_ordenado_2 = leer_tabla.ordenar_formato_tiempo(
    datos_vacunacion_subset_2, 'fecha_aplicacion')
# %%
fig, ax = plt.subplots()
ax.plot(df_fecha_formateado_ordenado_1['fecha'], df_fecha_formateado_ordenado_1['fecha_aplicacion'],
        color='lightgreen', label=['1ra dosis', '2da dosis'])
ax.plot(df_fecha_formateado_ordenado_2['fecha'], df_fecha_formateado_ordenado_2['fecha_aplicacion'], color='green', label=[
        '1ra dosis', '2da dosis'])
ax.set_xlabel('Fecha', fontdict={'fontsize': 14, 'fontweight': 'bold'})
ax.set_ylabel("Cantidad de casos vacunados por dosis",
              fontdict={'fontsize': 14, 'fontweight': 'bold'})
plt.xticks(rotation=90)
plt.show()

# %%
df_provincia_fecha_formateado_ordenado['fecha_diagnostico'] = (df_provincia_fecha_formateado_ordenado['fecha_diagnostico'] -
                                                               df_provincia_fecha_formateado_ordenado['fecha_diagnostico'].mean())/df_provincia_fecha_formateado_ordenado['fecha_diagnostico'].std()
df_provincia_fallecio_ordenado['fecha_diagnostico'] = (df_provincia_fallecio_ordenado['fecha_diagnostico'] -
                                                       df_provincia_fallecio_ordenado['fecha_diagnostico'].mean())/df_provincia_fallecio_ordenado['fecha_diagnostico'].std()
df_fecha_formateado_ordenado_1['fecha_aplicacion'] = (df_fecha_formateado_ordenado_1['fecha_aplicacion'] -
                                                      df_fecha_formateado_ordenado_1['fecha_aplicacion'].mean())/df_fecha_formateado_ordenado_1['fecha_aplicacion'].std()
df_fecha_formateado_ordenado_2['fecha_aplicacion'] = (df_fecha_formateado_ordenado_2['fecha_aplicacion'] -
                                                      df_fecha_formateado_ordenado_2['fecha_aplicacion'].mean())/df_fecha_formateado_ordenado_2['fecha_aplicacion'].std()


# %%
fig, ax = plt.subplots()
plt.xticks(rotation=90)
ax.plot(df_provincia_fecha_formateado_ordenado['fecha'],
        df_provincia_fecha_formateado_ordenado['fecha_diagnostico'], color='red')
ax.plot(df_provincia_fallecio_ordenado['fecha'],
        df_provincia_fallecio_ordenado['fecha_diagnostico'], color='gray')
ax.plot(df_fecha_formateado_ordenado_1['fecha'],
        df_fecha_formateado_ordenado_1['fecha_aplicacion'], color='lightgreen')
ax.plot(df_fecha_formateado_ordenado_2['fecha'],
        df_fecha_formateado_ordenado_2['fecha_aplicacion'], color='green')
ax.set_xlabel(provincia, fontdict={'fontsize': 14, 'fontweight': 'bold'})
ax.set_ylabel("Cantidad de casos registrados", fontdict={
              'fontsize': 14, 'fontweight': 'bold'})
plt.show()
