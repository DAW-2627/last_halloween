"""Funciones aritméticas y de deducción para los acertijos de la mansión.

Nombre: Ali El Ghannay
"""

from collections import Counter


def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    """Calcula una hora en un reloj de 12 horas sin devolver la hora cero.

    Args:
        hora_actual: Hora inicial del reloj.
        horas_a_sumar: Número de horas que se avanza.

    Returns:
        Hora resultante entre 1 y 12.
    """
    return ((hora_actual - 1 + horas_a_sumar) % 12) + 1


def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    """Cuenta dígitos correctos en posición y en posiciones distintas.

    Args:
        intento: Código que propone el jugador.
        codigo_secreto: Código correcto de la caja.

    Returns:
        Tupla (aciertos en posición, aciertos fuera de posición).
    """
    intento = str(intento)
    codigo_secreto = str(codigo_secreto)
    if len(intento) != len(codigo_secreto):
        return (0, 0)

    en_posicion = sum(
        digito_intento == digito_secreto
        for digito_intento, digito_secreto in zip(intento, codigo_secreto)
    )
    restantes = Counter(
        digito_secreto
        for digito_intento, digito_secreto in zip(intento, codigo_secreto)
        if digito_intento != digito_secreto
    )
    fuera_posicion = 0
    for digito_intento, digito_secreto in zip(intento, codigo_secreto):
        if digito_intento != digito_secreto and restantes[digito_intento] > 0:
            fuera_posicion += 1
            restantes[digito_intento] -= 1
    return (en_posicion, fuera_posicion)


def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    """Devuelve una pista de dirección y proximidad para el número ritual.

    Args:
        codigo_secreto: Número objetivo de tres dígitos.
        intento: Número de tres dígitos propuesto.

    Returns:
        EXACTO, ARDIENDO_MAYOR, ARDIENDO_MENOR, FRIO_MAYOR o FRIO_MENOR.
    """
    if codigo_secreto == intento:
        return "EXACTO"
    cerca = abs(codigo_secreto - intento) <= 15
    if codigo_secreto > intento:
        return "ARDIENDO_MAYOR" if cerca else "FRIO_MAYOR"
    return "ARDIENDO_MENOR" if cerca else "FRIO_MENOR"


def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    """Compara dos palabras ignorando mayúsculas y espacios externos.

    Args:
        intento: Texto introducido por el jugador.
        solucion: Palabra clave correcta.

    Returns:
        True si los textos normalizados coinciden.
    """
    return str(intento).strip().lower() == str(solucion).strip().lower()


def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    """Comprueba si la opción normalizada es una de las opciones seguras.

    Args:
        opcion_elegida: Opción que selecciona el jugador.
        opciones_seguras: Lista de respuestas aceptadas.

    Returns:
        True si la opción figura en la lista segura.
    """
    elegida = str(opcion_elegida).strip().lower()
    seguras = [str(opcion).strip().lower() for opcion in opciones_seguras]
    return elegida in seguras
