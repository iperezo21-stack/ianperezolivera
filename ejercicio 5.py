
productos = []


while True:
    nombre = input("Ingrese el nombre del producto (o 'fin' para terminar): ")
    
    if nombre.lower() == "fin":
        break
    
    precio = float(input("Ingrese el precio del producto: "))
    
    producto = {
        "nombre": nombre,
        "precio": precio
    }
    
    productos.append(producto)



def total_productos(lista):
    return len(lista)



def precio_promedio(lista):
    if len(lista) == 0:
        return 0
    suma = sum(p["precio"] for p in lista)
    return suma / len(lista)



def producto_mas_caro(lista):
    if len(lista) == 0:
        return None
    return max(lista, key=lambda p: p["precio"])



def producto_mas_barato(lista):
    if len(lista) == 0:
        return None
    return min(lista, key=lambda p: p["precio"])



print("\n--- REPORTE FINAL ---")

print("Total de productos:", total_productos(productos))
print("Precio promedio:", precio_promedio(productos))

caro = producto_mas_caro(productos)
barato = producto_mas_barato(productos)

if caro:
    print("Producto más caro:", caro["nombre"], "- Precio:", caro["precio"])

if barato:
    print("Producto más barato:", barato["nombre"], "- Precio:", barato["precio"])

print("\nLista de productos:")
for p in productos:
    print(p["nombre"], "-", p["precio"])