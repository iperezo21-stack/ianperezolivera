def analizar_numeros(*args, **kwargs):
    mostrar_pares = kwargs.get("mostrar_pares", True)
    mostrar_impares = kwargs.get("mostrar_impares", True)

    pares = []
    impares = []

    for num in args:
        if num % 2 == 0:
            pares.append(num)
        else:
            impares.append(num)

    if mostrar_pares:
        print("Números pares:", pares, "(Total:", len(pares), ")")

    if mostrar_impares:
        print("Números impares:", impares, "(Total:", len(impares), ")")



entrada = input("Ingrese varios números enteros separados por espacio: ")


numeros = [int(x) for x in entrada.split()]


op_pares = input("¿Mostrar números pares? (s/n): ").lower() == "s"
op_impares = input("¿Mostrar números impares? (s/n): ").lower() == "s"


analizar_numeros(*numeros, mostrar_pares=op_pares, mostrar_impares=op_impares)