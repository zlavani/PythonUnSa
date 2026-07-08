# hipoteca.py
# Archivo de ejemplo
# Ejercicio de hipoteca 
saldo = 500000.0
tasa = 0.05
pago_mensual = 2684.11
total_pagado = 0.0
mes = 0
pago_extra_inicio = (12*5)+1
# print(pago_extra_inicio)
pago_extra_fin = pago_extra_inicio - 1 + 12*4
# print(pago_extra_mes_fin)

pago_extra = 1000

while saldo > 0:
    mes+=1
    if saldo > pago_mensual:
        saldo = saldo * (1+tasa/12) - pago_mensual
        total_pagado += pago_mensual
        if mes >= pago_extra_inicio and mes <= pago_extra_fin:
            total_pagado += pago_extra
            saldo -= pago_extra
    else: 
      total_pagado +=saldo
      saldo -= saldo

    print(f"Mes: {mes}, Pagado:{round(total_pagado, 2)}, Deuda a pagar: {round(saldo,2)}")
    
print('Total pagado', round(total_pagado, 2))
print('Meses:', mes)