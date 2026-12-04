"""Utilidades de entrada, salida, azar y validación del juego.

Nombre: Ali El Ghannay
"""

import random


def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """Pide un entero dentro de un rango y repite hasta obtenerlo.

    Args:
        mensaje: Pregunta que se muestra antes de cada lectura.
        minimo: Límite inferior permitido, incluido.
        maximo: Límite superior permitido, incluido.

    Returns:
        El entero introducido por el usuario dentro del rango.

    Raises:
        ValueError: Si minimo es mayor que maximo.
    """
    if minimo > maximo:
        raise ValueError("El valor mínimo no puede superar al máximo.")

    while True:
        try:
            valor = int(input(f"{mensaje} ({minimo}-{maximo}): ").strip())
        except ValueError:
            print("Introduce un número entero válido.")
            continue

        if minimo <= valor <= maximo:
            return valor
        print(f"El número debe estar entre {minimo} y {maximo}.")


def leer_texto(
    mensaje: str,
    opciones_validas: list = None,
    permitir_vacio: bool = False,
) -> str:
    """Lee y normaliza texto, con validación opcional de opciones.

    Args:
        mensaje: Pregunta que se muestra antes de cada lectura.
        opciones_validas: Lista opcional de respuestas permitidas.
        permitir_vacio: Indica si se acepta una respuesta vacía.

    Returns:
        El texto sin espacios externos y convertido a minúsculas.
    """
    opciones = None
    if opciones_validas is not None:
        opciones = [str(opcion).strip().lower() for opcion in opciones_validas]

    while True:
        respuesta = input(mensaje).strip().lower()
        if not respuesta and not permitir_vacio:
            print("La respuesta no puede estar vacía.")
            continue
        if opciones is not None and respuesta not in opciones:
            print(f"Elige una de estas opciones: {', '.join(opciones)}.")
            continue
        return respuesta


def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    """Suma una tirada de dados o devuelve un resultado determinista.

    Args:
        caras: Número de caras por dado; se eleva a 2 como mínimo.
        cantidad: Número de dados que se lanzan.
        valor_forzado: Resultado que se devuelve sin usar azar, si se indica.

    Returns:
        La suma de los dados, el valor forzado o cero si cantidad no es positiva.
    """
    if valor_forzado is not None:
        return valor_forzado
    if cantidad <= 0:
        return 0
    caras = max(2, caras)
    return sum(random.randint(1, caras) for _ in range(cantidad))


def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    """Decide si ocurre un evento según un porcentaje de 0 a 100.

    Args:
        porcentaje: Probabilidad de éxito expresada como porcentaje.
        valor_azar: Valor determinista de 1 a 100 para facilitar pruebas.

    Returns:
        True si el evento ocurre y False en caso contrario.
    """
    if porcentaje <= 0:
        return False
    if porcentaje >= 100:
        return True
    tirada = valor_azar if valor_azar is not None else random.randint(1, 100)
    return tirada <= porcentaje
