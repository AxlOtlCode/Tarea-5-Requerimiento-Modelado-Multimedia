# ==============================================================================
# Curso: Fundamentos de Programación (213022)
# Actividad: Fase 5 - Evaluación Final POA
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
# ==============================================================================


def clasificar_compromiso(duracion: int, clics: int) -> str:
    """Calcula el nivel de compromiso de una sesión según su duración y número de clics.

    Parámetros:
        duracion (int): Duración de la sesión en segundos.
        clics (int): Cantidad de clics realizados en la sesión.

    Retorna:
        str: Clasificación del compromiso ("Alto", "Bajo" o "Medio").
    """
    # Lógica de negocio 1: Clasificar como "Alto" si Duración > 180 y Clics > 8
    if duracion > 180 and clics > 8:
        return "Alto"
    # Lógica de negocio 2: Clasificar como "Bajo" si Duración < 60 o Clics < 3
    elif duracion < 60 or clics < 3:
        return "Bajo"
    # Lógica de negocio 3: Clasificar como "Medio" en cualquier otro caso
    else:
        return "Medio"


def generar_informe(matriz_sesiones: list) -> None:
    """Recorre la matriz de sesiones, invoca la función de clasificación

    e imprime el informe final en pantalla.
    """
    print("=" * 48)
    print("   INFORME DE COMPROMISO DE SESIONES DIGITALES")
    print("=" * 48)
    print(f"{'ID Cliente':<15} | {'Duración (s)':<13} | {'Clasificación'}")
    print("-" * 48)

    # Estructura repetitiva para procesar cada fila de la matriz
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Llamado a la función modular
        nivel_compromiso = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<15} | {duracion:<13} | {nivel_compromiso}")

    print("=" * 48)


def main():
    # Matriz inicial con al menos 5 sesiones: [ID del Cliente, Duración (s), Clics]
    # Se incluyen casos de prueba que cubren las tres clasificaciones posibles
    sesiones_clientes = [
        ["CLI-101", 240, 12],  # Cumple Alto (>180s y >8 clics)
        ["CLI-102", 45, 5],  # Cumple Bajo (<60s)
        ["CLI-103", 150, 6],  # Cumple Medio (entre 60-180s y 3-8 clics)
        ["CLI-104", 200, 2],  # Cumple Bajo (<3 clics, aunque duración > 180)
        ["CLI-105", 180, 8],  # Cumple Medio (valores límite exactos: no son >)
        ["CLI-106", 310, 15],  # Cumple Alto (>180s y >8 clics)
    ]

    # Ejecutar el reporte
    generar_informe(sesiones_clientes)

    # Mantiene la consola abierta hasta presionar Enter
    input("\nPresiona Enter para salir...")


# Punto de entrada del programa
if __name__ == "__main__":
    main()