def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int: 

    hora = ((hora_actual - 1 + horas_a_sumar) % 12) + 1

    return hora 

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    pass


def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:

    if codigo_secreto < intento: 
        diferencia = intento - codigo_secreto 
    else: 
        diferencia = codigo_secreto - intento 

    if intento == codigo_secreto: 
        return "EXACTO"

    if codigo_secreto > intento and (diferencia) <= 15:
        return "ARDIENDO_MAYOR"
    elif codigo_secreto < intento and (diferencia) <= 15:
        return "ARDIENDO_MENOR"

    
    if codigo_secreto > intento and (diferencia) > 15:
        return "FRIO_MAYOR"
    elif codigo_secreto < intento and (diferencia) > 15: 
        return "FRIO_MENOR"

def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    intento = intento.strip().lower()
    if intento == solucion: 
        return True 
    else:
        return False 

def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    opcion = opcion_elegida.strip().lower()
    if opcion in opciones_seguras:
        return True 
    else:
        return False


