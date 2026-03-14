import pandas as pd

# 1. Leer el archivo CSV
df = pd.read_csv("inventario.csv")

# 2. Mostrar producto más costoso
producto_mas_costoso = df.loc[df["precio"].idxmax()]
print("Producto más costoso:")
print(producto_mas_costoso)

# Mostrar producto con mayor cantidad
producto_mayor_cantidad = df.loc[df["cantidad"].idxmax()]
print("\nProducto con mayor cantidad:")
print(producto_mayor_cantidad)

# 3. Crear nueva columna valor_total (precio * cantidad)
df["valor_total"] = df["precio"] * df["cantidad"]

print("\nInventario con columna valor_total:")
print(df)

# 4. Guardar archivo actualizado
df.to_csv("inventario_actualizado.csv", index=False)

print("\nArchivo guardado como inventario_actualizado.csv")
