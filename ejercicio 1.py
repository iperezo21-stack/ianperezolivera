
n = int(input("Ingrese un número entero positivo: "))

tabla_mas_larga = 0
numero_tabla_mas_larga = 0


for i in range(1, n + 1):
    print("\nTabla del", i)
    contador = 0
    
    for j in range(1, 11):
        resultado = i * j
        print(i, "x", j, "=", resultado)
        contador += 1
    
 
    if contador > tabla_mas_larga:
        tabla_mas_larga = contador
        numero_tabla_mas_larga = i


print("\nLa tabla más larga fue la del número", numero_tabla_mas_larga,
      "con", tabla_mas_larga, "operaciones.")