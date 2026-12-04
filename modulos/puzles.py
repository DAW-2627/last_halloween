
def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    '''
    Esta funciomn usa la hora actual y un nuero de entero de horas a sumar para obtener una hora nueva
    '''
    nueva_hora = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return nueva_hora

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    long_intento = len(intento.lower().replace(" ",""))
    long_codigo_secreto = len(codigo_secreto.lower().replace(" ",""))
    if long_intento != long_codigo_secreto:
        return (0, 0)
    else:
        aciertos_posicion = 0 
        