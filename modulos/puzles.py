# Aritmetica y Deduccion
def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    '''
    Tiene que calcular la hora de un reloj de 12 horas (marcado de 1 a 12, sin hra 0) tras sumar "horas_a_sumar".
    Formula de la base 1 : ((hora_actual - 1 + horas_a_sumar) % 12) + 1.
    '''
    return ((hora_actual - 1 + horas_a_sumar) % 12) + 1