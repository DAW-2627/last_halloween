#ACABADA
def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    '''
    Calcula la hora amb la formula facilitada.
    '''

    return int(((hora_actual - 1 + horas_a_sumar) % 12) + 1)

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:

    posicion = 1
    aciertos_posicion = 0
    aciertos_fuera_posicion = 0

    while posicion < len(intento):
        if intento[posicion] == codigo_secreto[posicion]:
            aciertos_posicion += 1

        elif intento[posicion] in codigo_secreto:
            aciertos_fuera_posicion += 1

        posicion += 1

    return aciertos_posicion, aciertos_fuera_posicion