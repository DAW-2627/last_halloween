def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    resultado = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return resultado