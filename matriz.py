"""
Solución al Problema 5 - Fase 5: Evaluación Final POA
Curso: Fundamentos de Programación (UNAD)
"""


def calcular_y_clasificar_jornada(horas_diarias: list[float]) -> tuple[float, str]:
    """
    Calcula el total de horas semanales a partir de una lista de horas diarias
    y clasifica la jornada laboral según el umbral de 40 horas.
    """
    total_horas = sum(horas_diarias)
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total_horas, clasificacion


def generar_reporte_jornadas(matriz_equipo: list[list]) -> None:
    """
    Recorre la matriz de recursos y muestra el nombre, total de horas semanales
    y clasificación de la jornada laboral de cada persona.
    """
    print("\n=== REPORTE DE JORNADA LABORAL SEMANAL ===")
    for fila in matriz_equipo:
        nombre_recurso = fila[0]
        horas_semana = fila[1:]  # [Lunes, Martes, Miércoles, Jueves, Viernes]
        total_horas, clasificacion = calcular_y_clasificar_jornada(horas_semana)
        print(
            f"Recurso: {nombre_recurso:<18} | "
            f"Total horas: {total_horas:>5.1f} | "
            f"Jornada: {clasificacion}"
        )


def main() -> None:
    # Formato por fila: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_recursos = [
        ["Ana Torres", 8, 8, 8, 8, 8],          # Total: 40.0 -> Horario estándar
        ["Carlos Gómez", 9, 8.5, 9, 8, 8.5],   # Total: 43.0 -> Sobretiempo
        ["Laura Martínez", 7, 8, 7.5, 8, 6.5], # Total: 37.0 -> Horario estándar
        ["Diego Rojas", 10, 9, 8, 8, 7],       # Total: 42.0 -> Sobretiempo
    ]

    generar_reporte_jornadas(matriz_recursos)


if __name__ == "__main__":
    main()