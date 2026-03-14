import pandas as pd

url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"

df = pd.read_json(url)

print("columnas del archivo:")
print(df.columns)
print("")

mujeres = df[df["sexo"] == "Femenino"]
mujeres.to_json("deportistas_mujeres.json", orient="records", indent=4)
print("archivo deportistas_mujeres.json creado")


ciclismo = df[(df["deporte"] == "Ciclismo de ruta") & (df["edad"] >= 28) & (df["edad"] <= 35)]
ciclismo.to_json("deportistas_ciclismo_ruta.json", orient="records", indent=4)
print("archivo deportistas_ciclismo_ruta.json creado")


promedio = df[(df["sexo"] == "Femenino") & (df["deporte"].str.contains("baloncesto", case=False))]["edad"].mean()
print("")
print("promedio edad mujeres baloncesto:", promedio)

mayor = df[df["sexo"] == "Masculino"].sort_values("edad", ascending=False).iloc[0]
print("")
print("hombre de mayor edad:")
print(mayor)

altos = df[df["estatura"] > 1.85]
altos.to_json("deportistas_estatura_mayor_1.85.json", orient="records", indent=4)
print("")
print("archivo deportistas_estatura_mayor_1.85.json creado")