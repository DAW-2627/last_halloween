'''
calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int
En un reloj de 12 horas (marcado de 1 a 12, sin hora 0), calcula la hora tras sumar horas_a_sumar.
Fórmula de base 1: ((hora_actual - 1 + horas_a_sumar) % 12) + 1.
'''

def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    hora_nueva = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return hora_nueva