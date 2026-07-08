#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Data analysis:
    Covid19CasosConfirmadosEncabezados.csv
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#import numpy as np

# Load data
covid_data = pd.read_csv('Covid19CasosConfirmadosEncabezados.csv')
covid_data.head()

# Pequeño subset para ver la organización de los datos
subset = covid_data.iloc[1:100, :]

# Filtrado de filas con edades erróneas
covid_data = covid_data[covid_data["edad"] >= 0]
covid_data = covid_data[covid_data["edad"] <= 130]

#Histograma de edad
plt.hist(covid_data["edad"],  bins=40)
plt.show()

#KDE de edad
sns.kdeplot(data=covid_data, x="edad")
plt.show()

#KDE de edad separando fallecidos y no fallecidos
# Normalizado para cada PDF por separado
sns.kdeplot(
    data=covid_data, x="edad", hue="fallecido",
    fill=True, common_norm=False, palette="crest",
    alpha=.5, linewidth=1
    )
plt.show()

# KDE contagiados por sexo
sns.kdeplot(
    data=covid_data, x="edad", hue="sexo",
    fill=True, palette="crest",
    alpha=.5, linewidth=1
    )
plt.show()

#KDE fallecidos por sexo
# para ver que la de mujeres está ligeramente más desplazada hacia valores mayores
sns.kdeplot(
    data = covid_data[covid_data["fallecido"] == "SI"], x="edad", hue="sexo",
    fill=True, common_norm=False, palette="crest",
    alpha=.5, linewidth=1
    )
plt.show()

#KDE fallecidos por sexo normalizados tal que la suma de las áres bajo las PDF sea 1
# da idea de valores absolutos
sns.kdeplot(
    data = covid_data[covid_data["fallecido"] == "SI"], x="edad", hue="sexo",
    fill=True, palette="crest",
    alpha=.5, linewidth=1
    )
plt.show()
