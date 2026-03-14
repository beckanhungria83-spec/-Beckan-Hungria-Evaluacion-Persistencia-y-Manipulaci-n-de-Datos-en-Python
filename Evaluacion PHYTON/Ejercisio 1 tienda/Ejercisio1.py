import csv
with open("inventario.csv", "w", newline="") as archivo:
    escritor = csv.writer(archivo)
    
    # Encabezados
    escritor.writerow(["codigo", "nombre", "precio", "cantidad"])
    
    # Productos
    escritor.writerow(["P01", "Teclado", 50000, 10])
    escritor.writerow(["P02", "Mouse", 30000, 15])
    escritor.writerow(["P03", "Monitor", 650000, 5])
    escritor.writerow(["P04", "Memoria USB", 25000, 20])
    escritor.writerow(["P05", "Audifonos", 80000, 8])

# 3 y 4. Leer el archivo y calcular el valor total del inventario
valor_total = 0

with open("inventario.csv", "r") as archivo:
    lector = csv.reader(archivo)
    
    next(lector)  # Saltar encabezado
    
    print("Lista de productos:")
    
    for fila in lector:
        codigo, nombre, precio, cantidad = fila
        precio = int(precio)
        cantidad = int(cantidad)
        
        print(codigo, nombre, precio, cantidad)
        
        valor_total += precio * cantidad

print("\nValor total del inventario:", valor_total)