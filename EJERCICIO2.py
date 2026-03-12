
def calcular_impuesto(valor, impuesto=19):
    total = valor + (valor * impuesto / 100)
    return total

total_general = 0


for i in range(1, 4):
    precio = float(input("Ingrese el precio del producto " + str(i) + ": "))
    precio_con_impuesto = calcular_impuesto(precio)
    
    print("Precio con impuesto:", precio_con_impuesto)
    
    total_general += precio_con_impuesto

print("Total a pagar con impuestos:", total_general)