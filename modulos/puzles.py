'''
calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int
En un reloj de 12 horas (marcado de 1 a 12, sin hora 0), calcula la hora tras sumar horas_a_sumar.
Fórmula de base 1: ((hora_actual - 1 + horas_a_sumar) % 12) + 1.
'''

def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    hora_nueva = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return hora_nueva

'''
evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple
Compara dos cadenas numéricas de la misma longitud y retorna (aciertos_posicion, aciertos_fuera_posicion).  
    aciertos_posicion: dígitos idénticos en la misma posición exacta.
    aciertos_fuera_posicion: dígitos que aparecen en el código secreto pero en otra posición,
    sin duplicar conteos si hay dígitos repetidos.   
    Si las longitudes difieren, devuelve (0, 0).
'''

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    aciertos_posicion = 0
    aciertos_fuera_posicion = 0

    if len(intento) == len(codigo_secreto):
        disponibles = list(codigo_secreto)
        posicion = 0

        while posicion < len(intento):
            digito = intento[posicion]

            if digito == codigo_secreto[posicion]:
                aciertos_posicion = aciertos_posicion + 1
                if digito in disponibles:
                    disponibles.remove(digito)
                else:
                    aciertos_fuera_posicion = aciertos_fuera_posicion - 1

            elif digito in disponibles:
                aciertos_fuera_posicion = aciertos_fuera_posicion + 1
                disponibles.remove(digito)

            posicion = posicion + 1

    return aciertos_posicion, aciertos_fuera_posicion
