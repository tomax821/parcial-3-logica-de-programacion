# Mundial #


equipos = {
    "Argentina": 0,
    "Brasil": 0,
    "España": 0,
    "Francia": 0
}

cantidad = int(input("¿Cuántos partidos desea registrar?: "))

for i in range(cantidad):

    print("\nPartido", i+1)

    equipo1 = input("Ingrese el primer equipo: ")
    goles1 = int(input("Goles del primer equipo: "))

    equipo2 = input("Ingrese el segundo equipo: ")
    goles2 = int(input("Goles del segundo equipo: "))

    if goles1 > goles2:
        equipos[equipo1] += 3
        print(equipo1, "ganó el partido")

    elif goles2 > goles1:
        equipos[equipo2] += 3
        print(equipo2, "ganó el partido")

    else:
        equipos[equipo1] += 1
        equipos[equipo2] += 1
        print("El partido terminó en empate")

print("\nTABLA DE POSICIONES")

for equipo, puntos in equipos.items():
    print(equipo, "-", puntos, "puntos")