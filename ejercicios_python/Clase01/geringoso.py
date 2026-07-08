
# Archivo de ejemplo
# Ejercicio.

palabra = 'geringoso'
palabra = 'apa'
palabra = 'boligoma'
geringoso = ''

for i in palabra:
    geringoso += i
    if i == 'a':
        geringoso += 'pa'
    elif i == 'e':
        geringoso += 'pe'
    elif i == 'i':
        geringoso += 'pi'
    elif i == 'o':
        geringoso += 'po'
    elif i == 'u':
        geringoso += 'pu'

print(geringoso)