import csv


#esta funcion calcula los puntos de un solo equipo
def CalcularPuntos(equipo):

    # Cada partido ganado da 3 puntos
    puntosPorGanados = equipo["ganados"] * 3
    # Cada empate da 1 punto
    puntosPorEmpatados = equipo["empatados"] * 1
    # Lasderrotas no dan puntos
    puntosPorPerdidos = equipo["perdidos"] * 0
    puntosTotales = puntosPorGanados + puntosPorEmpatados + puntosPorPerdidos

    return puntosTotales


# Esta funcion busca el equipo que tenga mas puntos
def liderTabla(equipos):
    mayorCantidadDePuntos = -1
    equipoLider = {}
    for equipoActual in equipos:

        puntosDelEquipoActual = equipoActual["puntos"]
        if puntosDelEquipoActual > mayorCantidadDePuntos:
            mayorCantidadDePuntos = puntosDelEquipoActual
            equipoLider = equipoActual

    return equipoLider


# Lista en la que se guardaran todos los equipos
equipos = []


# leer el archivo  csv
with open("input/equiposChampions.csv", "r") as archivo:

    lector = csv.DictReader(archivo)

    for fila in lector:
        equipo = {
            "nombre": fila["equipo"],
            "ganados": int(fila["ganados"]),
            "empatados": int(fila["empatados"]),
            "perdidos": int(fila["perdidos"]),
            "goles_favor": int(fila["goles_favor"]),
            "goles_contra": int(fila["goles_contra"])
        } 
        puntosCalculados = CalcularPuntos(equipo)
        equipo["puntos"] = puntosCalculados

        golesMarcados = equipo["goles_favor"]
        golesRecibidos = equipo["goles_contra"]
        diferenciaDeGoles = golesMarcados - golesRecibidos
        equipo["diferencia_goles"] = diferenciaDeGoles
        equipos.append(equipo)


lider = liderTabla(equipos)


# Mostrar el lider por consola
print("------------------------------------------------")
print("LIDER DE LA TABLA")
print("------------------------------------------------")
print("Equipo:", lider["nombre"])
print("Partidos ganados:", lider["ganados"])
print("Partidos empatados:", lider["empatados"])
print("Partidos perdidos:", lider["perdidos"])
print("Puntos:", lider["puntos"])
print("Diferencia de goles:", lider["diferencia_goles"])
print("------------------------------------------------")
# Crear el archivo de salida
with open("output/championsSalida1.csv", "w") as archivoSalida:

    archivoSalida.write(
        "equipo,ganados,empatados,perdidos,goles_favor,goles_contra,puntos,diferencia_goles\n"
    )

    #Escribir cada equipo en una linea del archivo
    for equipo in equipos:
        linea = (
            equipo["nombre"] + ","
            + str(equipo["ganados"]) + ","
            + str(equipo["empatados"]) + ","
            + str(equipo["perdidos"]) + ","
            + str(equipo["goles_favor"]) + ","
            + str(equipo["goles_contra"]) + ","
            + str(equipo["puntos"]) + ","
            + str(equipo["diferencia_goles"]) + "\n"
        )

        archivoSalida.write(linea)


print("El archivo de salida fue generado correctamente.")