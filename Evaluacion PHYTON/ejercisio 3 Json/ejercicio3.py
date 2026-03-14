import pandas as pd
import os

# --- 1. CONFIGURACIÓN DE RUTAS ---
# Detecta la carpeta donde está este script para evitar errores de archivo
carpeta = os.path.dirname(__file__)
ruta_original = os.path.join(carpeta, 'elecciones.json')
ruta_resultado = os.path.join(carpeta, 'mayoria_mujeres_departamento.json')

# --- 2. CREACIÓN DE DATOS NUEVOS (10 Departamentos) ---
# He variado las cifras para que algunos cumplan la condición y otros no
datos_nuevos = [
    {"Departamento": "Amazonas", "Cantidad_Votantes_Hombres": 1500, "Cantidad_Votantes_Mujeres": 1800},
    {"Departamento": "Boyacá", "Cantidad_Votantes_Hombres": 5200, "Cantidad_Votantes_Mujeres": 5100},
    {"Departamento": "Chocó", "Cantidad_Votantes_Hombres": 3400, "Cantidad_Votantes_Mujeres": 4200},
    {"Departamento": "Guajira", "Cantidad_Votantes_Hombres": 6100, "Cantidad_Votantes_Mujeres": 5900},
    {"Departamento": "Meta", "Cantidad_Votantes_Hombres": 7800, "Cantidad_Votantes_Mujeres": 8500},
    {"Departamento": "Putumayo", "Cantidad_Votantes_Hombres": 2100, "Cantidad_Votantes_Mujeres": 2300},
    {"Departamento": "Santander", "Cantidad_Votantes_Hombres": 12500, "Cantidad_Votantes_Mujeres": 12100},
    {"Departamento": "Tolima", "Cantidad_Votantes_Hombres": 9400, "Cantidad_Votantes_Mujeres": 9800},
    {"Departamento": "Vaupés", "Cantidad_Votantes_Hombres": 800, "Cantidad_Votantes_Mujeres": 950},
    {"Departamento": "Vichada", "Cantidad_Votantes_Hombres": 1100, "Cantidad_Votantes_Mujeres": 1050}
]

# Convertir a DataFrame y guardar como el JSON inicial
df = pd.DataFrame(datos_nuevos)
df.to_json(ruta_original, orient='records', indent=4, force_ascii=False)
print(f"--- Archivo '{os.path.basename(ruta_original)}' creado con datos nuevos ---")

# --- 3. PROCESAMIENTO CON PANDAS ---

# Filtrar: Solo donde Mujeres > Hombres
df_mujeres = df[df['Cantidad_Votantes_Mujeres'] > df['Cantidad_Votantes_Hombres']].copy()

# Cálculo de Total y Porcentajes
df_mujeres['Total_Votantes'] = df_mujeres['Cantidad_Votantes_Hombres'] + df_mujeres['Cantidad_Votantes_Mujeres']
df_mujeres['Porcentaje_Hombres'] = (df_mujeres['Cantidad_Votantes_Hombres'] / df_mujeres['Total_Votantes']).round(2)
df_mujeres['Porcentaje_Mujeres'] = (df_mujeres['Cantidad_Votantes_Mujeres'] / df_mujeres['Total_Votantes']).round(2)

# --- 4. EXPORTAR RESULTADOS ---
# Guardamos el nuevo archivo con los cálculos requeridos
df_mujeres.to_json(ruta_resultado, orient='records', indent=4, force_ascii=False)

# Mostrar resumen en consola
print("\nDepartamentos donde votaron más mujeres:")
print(df_mujeres[['Departamento', 'Total_Votantes', 'Porcentaje_Mujeres']])

print(f"\n✅ Proceso terminado. Revisa el archivo: {os.path.basename(ruta_resultado)}")
