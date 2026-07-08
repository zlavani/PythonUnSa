# -*- coding: utf-8 -*-
"""
Created on Sat Oct 23 16:37:34 2021

@author: loren
"""


def pascal(n, k=0):
    
    def pascal_aux(n):
        if n == 0:
            return [1]
        else:
            pasc= [1] 
            linea_previa = pascal_aux(n-1)
      
            # print(linea_previa)
            for i in range(len(linea_previa)-1):
                pasc.append(linea_previa[i]+linea_previa[i+1])
            pasc+=[1]
        return pasc
    
    res = pascal_aux(n)
    res= res[k]
    return res

#%%

def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    print('\nEjercicio 11.9 \n')  
    
    print(pascal(3,2))   
    
    ejecutar("\nSe ejecuto tu programa")
#%%
