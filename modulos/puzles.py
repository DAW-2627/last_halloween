"""
calcular_hora_reloj:
En un reloj de 12 horas (marcado de 1 a 12, sin hora 0), calcula la hora tras sumar horas_a_sumar.
Fórmula de base 1: ((hora_actual - 1 + horas_a_sumar) % 12) + 1.
"""


def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    calculo = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    resultado = int(calculo)

    return resultado


"""
evaluar_codigo_caja_fuerte:
Compara dos cadenas numéricas de la misma longitud y retorna (aciertos_posicion, aciertos_fuera_posicion).

    aciertos_posicion: dígitos idénticos en la misma posición exacta.
    aciertos_fuera_posicion: dígitos que aparecen en el código secreto pero en otra posición, sin duplicar conteos si hay dígitos repetidos.
    Si las longitudes difieren, devuelve (0, 0).
"""


def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    aciertos_posicion = 0
    aciertos_fuera_posicion = 0
    aciertos = (aciertos_posicion, aciertos_fuera_posicion)
    indice = 0

    for letra in intento:
        if intento[indice] == codigo_secreto[indice]:
            aciertos_posicion += 1
            indice += 1
    
    indice = 0
    indice2 = 0

    for letra in intento:
        if codigo_secreto[indice] == intento[indice]:
            aciertos_fuera_posicion = aciertos_fuera_posicion
        elif codigo_secreto[indice] == intento[indice2] and codigo_secreto[indice] != intento[indice]:
            aciertos_fuera_posicion += 1
            indice2 += 1
        else:
            indice += 1

    aciertos = (aciertos_posicion, aciertos_fuera_posicion)

    return aciertos


"""
evaluar_proximidad_ritual:
Compara dos números enteros de tres dígitos (100–999):

    Coinciden: "EXACTO".
    Diferencia ≤ 15 : "ARDIENDO_MAYOR" (si secreto > intento) o "ARDIENDO_MENOR" (si secreto < intento).
    Diferencia > 15 : "FRIO_MAYOR" (si secreto > intento) o "FRIO_MENOR" (si secreto < intento).
"""


def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    coincidencia = ""
    diferencia = 0

    if codigo_secreto < intento:
        diferencia = intento - codigo_secreto

    if intento < codigo_secreto:
        diferencia = codigo_secreto - intento

    if codigo_secreto == intento:
        coincidencia = "EXACTO"

    if diferencia <= 15 and codigo_secreto > intento:
        coincidencia = "ARDIENDO_MAYOR"

    if diferencia <= 15 and codigo_secreto < intento:
        coincidencia = "ARDIENDO_MENOR"

    if diferencia > 15 and codigo_secreto > intento:
        coincidencia = "FRIO_MAYOR"

    if diferencia > 15 and codigo_secreto < intento:
        coincidencia = "FRIO_MENOR"

    return coincidencia


"""
verificar_palabra_clave:
Comprueba si el intento coincide con la palabra solución ignorando mayúsculas y espacios externos.
"""


def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    coincide = False
    intento = intento.lower()
    intento = intento.strip()

    if intento == solucion:
        coincide = True

    return coincide


"""
desactivar_mecanismo:
Retorna True si la opción seleccionada (en minúsculas) está dentro de opciones_seguras.
"""


def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    opcion_elegida = opcion_elegida.lower()
    esta_dentro_opciones_seguras = False

    for item in opciones_seguras:
        if opcion_elegida == item:
            esta_dentro_opciones_seguras = True

    return esta_dentro_opciones_seguras
