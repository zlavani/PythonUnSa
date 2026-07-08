# -*- coding: utf-8 -*-
"""
Created on Sat Oct 23 18:59:01 2021

@author: loren
"""


#%%
import numpy as np
import matplotlib.pyplot as plt

superficie = np.array([150.0, 120.0, 170.0, 80.0])
alquiler = np.array([35.0, 29.6, 37.4, 21.0])

# N = 50
minx = min(superficie)
maxx = max(superficie)
# x = np.random.uniform(minx, maxx, N)
# r = np.random.normal(0, 25, N) # residuos simulados
# y = 1.3*x + r

g = plt.scatter(x = superficie, y = alquiler)
plt.title('Gráfico de precio de alquiler versus la superficie')
plt.xlabel('Superficie')
plt.ylabel('Precio Alquiler')
plt.show()

def ajuste_lineal_simple(x,y):
    a = sum(((x - x.mean())*(y-y.mean()))) / sum(((x-x.mean())**2))
    b = y.mean() - a*x.mean()
    return a, b

a, b = ajuste_lineal_simple(superficie, alquiler)

grilla_x = np.linspace(start = minx, stop = maxx, num = 1000)
grilla_y = grilla_x*a + b

g = plt.scatter(x = superficie, y = alquiler)
plt.plot(grilla_x, grilla_y, c = 'green')
plt.title('Gráfico de precio de alquiler versus la superficie')
plt.xlabel('Superficie')
plt.ylabel('Precio Alquiler')
errores = alquiler - (a*superficie + b)
ecm = (errores**2).mean()
print(errores)
print("ECM:", (errores**2).mean())
plt.text( min(superficie),max(alquiler), f'ECM:{ecm:.2f}', fontsize = 14)
plt.show()

