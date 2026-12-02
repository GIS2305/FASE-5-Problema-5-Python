"""           GISELLE ANDREA VELASCO BAÑOL
                INGENIERIA DE SISTEMAS
             CODIGO FUENTE: AUTORIA PROPIA

Problema 5: Una matriz registra las horas trabajadas por un equipo
durante la semana con el siguiente formato:
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
Se requiere calcular el total de horas semanales por persona y clasificar
"""

# Constante: umbral de horas semanales
UMBRAL_HORAS = 40


def calcular_total_y_clasificar(recurso):
    
    nombre = recurso[0]
    total = 0

    # Se recorren solo las horas (posición 1 en adelante, se omite el nombre)
    for i in range(1, len(recurso)):
        total = total + recurso[i]

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total, clasificacion


def main():
    # Matriz: 4 recursos x [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz = [
        ["Ana Gómez",     8, 9, 10, 8, 9],    # 44 horas
        ["Carlos Pérez",  8, 8, 8, 8, 8],     # 40 horas
        ["Laura Ramírez", 7, 8, 6, 8, 7],     # 36 horas
        ["Miguel Torres", 10, 9, 11, 9, 8],   # 47 horas
    ]

    print("=" * 62)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS")
    print("=" * 62)
    print(f"{'Recurso':<18}{'Total horas':<14}{'Clasificación'}")
    print("-" * 62)

    # Se recorre la matriz fila por fila (cada fila es un recurso)
    for fila in matriz:
        nombre, total, clasificacion = calcular_total_y_clasificar(fila)
        print(f"{nombre:<18}{total:<14}{clasificacion}")

    print("=" * 62)


main()