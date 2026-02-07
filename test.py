# Calcular el total de puntos por jugador.
# Obtener un conjunto con los mapas jugados.
# Calcular el promedio de puntos por jugador.
# Determinar en qué mapa se obtuvieron más puntos en total.
partidas = [
("Alex", "Bosque", 120),
("Luis", "Desierto", 90),
("Alex", "Bosque", 150),
("Ana", "Ciudad", 200),
("Luis", "Bosque", 110)
]

puntos_jugador = {}
mapas = set()
conteo_partidas = {}
puntos_mapa = {}

for jugador, mapa, puntos in partidas:

    puntos_jugador[jugador] = puntos_jugador.get(jugador, 0) + puntos

    mapas.add(mapa)

    conteo_partidas[jugador] = conteo_partidas.get(jugador, 0) + 1

    puntos_mapa[mapa] = puntos_mapa.get(mapa, 0) + puntos

promedio = {}
for jugador in puntos_jugador:
    promedio[jugador] = puntos_jugador[jugador] / conteo_partidas[jugador]

mejor_mapa = max(puntos_mapa, key=puntos_mapa.get)

print(f"RESULTADOS")

print(f"Total de puntos por jugador:")
for j, p in puntos_jugador.items():
    print(j, "=", p)

print(f"Mapas jugados:")
print(mapas)

print(f"Promedio de puntos por jugador:")
for j, pr in promedio.items():
    print(j, "=", pr)

print(f"Mapa con más puntos totales:")
print(mejor_mapa)
