# -*- coding: utf-8 -*-
"""
Created on Mon Oct 18 11:57:59 2021

@author: loren
"""

def vigilar(archivo):
    f = open(archivo)
    # f.seek(0, os.SEEK_END)
    while True:
        line = f.readline()
        if line != '':
            yield line
        else:
            break

def filematch(lines, substr):
    for line in lines:
        if substr in line:
            yield line
#%% 
lines = vigilar('../Data/mercadolog.csv')
naranjas = filematch(lines, 'Naranja')
for line in naranjas:
    print(line)
    
#%%
from vigilante import vigilar
import csv
lines = vigilar('../Data/mercadolog.csv')
rows = csv.reader(lines)
for row in rows:
    print(row)
