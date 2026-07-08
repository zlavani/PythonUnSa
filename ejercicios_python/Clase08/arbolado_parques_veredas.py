# -*- coding: utf-8 -*-
"""
Created on Sun Oct  3 15:27:44 2021

@author: loren
"""
#%%
import pandas as pd
import os
import seaborn as sns


#%% 8.10
# Cargo el Df
directorio = '../Data'
archivo = 'arbolado-en-espacios-verdes.csv'
fname = os.path.join(directorio,archivo)
df_veredas = pd.read_csv(fname)

# Selecciono Columnas y Especie
cols = ['altura_tot', 'diametro']
df_tipasv = df_veredas[df_veredas['nombre_cie'] == 'Tipuana Tipu'][cols].copy()

# Renombro columnas y agrego origen
df_tipasv = df_tipasv.rename(columns={"altura_tot": "Altura", "diametro": "Diametro"})
df_tipasv["Ambiente"] = 'Veredas'





# Cargo el Df
directorio = '../Data'
archivo = 'arbolado-publico.csv'
fname = os.path.join(directorio,archivo)
df_parque = pd.read_csv(fname)

# Selecciono Columnas y Especie
cols = ['altura_arbol', 'diametro_altura_pecho']
df_tipasp = df_parque[df_parque['nombre_cientifico'] == 'Tipuana tipu'][cols].copy()

# Renombro columnas y agrego origen 
df_tipasp = df_tipasp.rename(columns={"altura_arbol": "Altura", "diametro_altura_pecho": "Diametro"})
df_tipasp["Ambiente"] = 'Parque'



# Mergeo los DF
df_tipas = pd.concat([df_tipasv, df_tipasp])

# Grafico
df_tipas.boxplot('Diametro', by = 'Ambiente')
df_tipas.boxplot('Altura', by = 'Ambiente')











