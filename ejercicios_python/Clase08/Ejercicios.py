# -*- coding: utf-8 -*-
"""
Created on Sun Oct  3 15:27:44 2021

@author: loren
"""
#%% 8.9
import numpy as np
import pandas as pd

horas = 8
idx = pd.date_range('20200923 14:00', periods = horas*60, freq = 'min')
nombres = ['Pedro', 'Santiago', 'Juan', 'Andrés','Bartolomé','Tiago','Isca','Tadeo','Mateo','Felipe','Simón','Tomás']

#%%
df_walks = pd.DataFrame(np.random.randint(-1,2,[horas*60,12]).cumsum(axis=0), index = idx, columns = nombres)
df_walks.plot()

#%%
w = 45
df_walk_suav = df_walks.rolling(w, min_periods = 1).mean() # datos suavizados
nsuav = ['S_' + n for n in nombres]
df_walk_suav.columns = nsuav # cambio el nombre de las columnas
                             # para los datos suavizados
df_walk_suav.plot()

#%%
import pandas as pd
fname = '../Data/arbolado-publico.csv'
df = pd.read_csv(fname)


cols_sel = ['nombre_cientifico', 'ancho_acera', 'diametro_altura_pecho', 'altura_arbol']

# cols = ['altura_tot', 'diametro', 'inclinacio']
df_lineal = df[cols_sel]

cant_ejemplares = df_lineal['nombre_cientifico'].value_counts()
print(cant_ejemplares.head(10))


especies_seleccionadas = ['Tilia x moltkei', 'Jacaranda mimosifolia', 'Tipuana tipu']
df_lineal_seleccion = df_lineal[df_lineal['nombre_cientifico'].isin(especies_seleccionadas)]

#%%
import seaborn as sns
df_lineal_seleccion.boxplot('diametro_altura_pecho', by = 'nombre_cientifico')
sns.pairplot(data = df_lineal_seleccion[cols_sel], hue = 'nombre_cientifico')


#%% 8.10

import pandas as pd

df = pd.read_csv('../Data/OBS_SHN_SF-BA.csv')
print(df.head())

df = pd.read_csv('../Data/OBS_SHN_SF-BA.csv', index_col=['Time'], parse_dates=True)
print(df.head())
print(df['12-25-2014':].plot())

print(df['10-15-2014':'12-15-2014'].plot())
#%%
dh = df['12-25-2014':].copy()
delta_t = -1 # tiempo que tarda la marea entre ambos puertos
delta_h = 21.5 # diferencia de los ceros de escala entre ambos puertos
pd.DataFrame([dh['H_SF'].shift(delta_t) - delta_h, dh['H_BA']]).T.plot()




