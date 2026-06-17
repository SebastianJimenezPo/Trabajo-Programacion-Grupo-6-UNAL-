import pandas as pd

df = pd.read_csv("peliculas.csv")

df_peliculas = df[["titulo", "genero", "calificacion", "anio"]].copy()

df_peliculas["clasica"] = df_peliculas["anio"] < 1995

def clasificar_apreciacion(calificacion):
    if calificacion > 8.5:
        return "Excelente"
    elif calificacion >= 7.0:
        return "Buena"
    elif calificacion >= 5.0:
        return "Regular"
    elif calificacion >= 3.0:
        return "Mala"
    else:
        return "Pésima"

df_peliculas["Apreciacion"] = df_peliculas["calificacion"].apply(clasificar_apreciacion)

df_peliculas.to_csv("output/peliculas_transformadas.csv", index=False)

analisis = df_peliculas.groupby("genero").agg(
    promedio_calificacion=("calificacion", "mean"),
    cantidad_peliculas=("titulo", "count")
)
#necesito openyxl para exportar xlsx

analisis.to_excel("analisis_peliculas.xlsx")

print(df_peliculas)
print(analisis)