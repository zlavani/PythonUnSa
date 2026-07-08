import numpy as np
import matplotlib.pyplot as plt

def randomwalk(largo):
    pasos=np.random.randint (-1,2,largo)    
    return pasos.cumsum()

def grafico_randomwalk():
    fig = plt.figure()
    fig= plt.figure(figsize=(20,8))
    # fig(figsize=(8, 6), dpi=80)
    plt.subplot(2, 1, 1) # define la figura de arriba
    N = 100000
    dist = 0
    mayor = []
    menor = []
    distancia_menor = 400
    for i in range (12):
        caminata = randomwalk(N)
        if abs(min(caminata)) > dist or abs(max(caminata)) > dist:
            mayores_val = [abs(min(caminata)),abs(max(caminata))]
            dist = max(mayores_val)
            mayor = caminata
    
        elif abs(min(caminata)) < distancia_menor or abs(max(caminata)) < distancia_menor:
            menores_val = [abs(min(caminata)),abs(max(caminata))]
            distancia_menor = min(menores_val)
            menor = caminata
        plt.plot(caminata)
    plt.title('12 caminatas al azar')    
    plt.xlabel("Distancia al origen")
    plt.ylabel("Tiempo")
    
    plt.subplot(2, 2, 3) # define la primera de abajo, que sería la tercera si fuera una grilla regular de 2x2
    plt.plot(mayor)
    plt.title('La caminata que mas se aleja')   
    plt.xticks([]), plt.yticks([])
    
    plt.subplot(2, 2, 4) # define la segunda de abajo, que sería la cuarta figura si fuera una grilla regular de 2x2
    plt.plot(menor)
    plt.title('La caminata que menos se aleja')   
    
    plt.xticks([]), plt.yticks([])
    
    plt.show()
#%% 
def ejecutar(mensaje):
    print(mensaje)

if __name__ == "__main__":
    grafico_randomwalk()
    ejecutar("\nSe ejecuto tu programa")
    
