def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    """Sumo las horas que me piden a la hora actual en un reloj de 12 horas, 
    de forma que si me paso de las 12 vuelvo a empezar por la 1. Le devuelvo la hora resultante como número"""
    hora_nueva = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return hora_nueva

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    """Comparo el intento con el código secreto y cuento dos cosas: los dígitos que están en la posición correcta y los que existen en el código pero en otra posición.
    Si las longitudes no coinciden, no cuento nada. Devuelvo una tupla con los aciertos en posición y los aciertos fuera de posición. """ 
    aciertos_posicion = 0
    aciertos_fuera = 0
    
    if len(intento) == len(codigo_secreto):
        for digito in range(len(intento)):
            #Si estan en la misma posición
            if intento[digito] == codigo_secreto[digito]:
                aciertos_posicion += 1 
            
        digitos_restantes = []
        for digito in range(len(codigo_secreto)):
            if intento[digito] != codigo_secreto[digito]:
                digitos_restantes.append(codigo_secreto[digito])
        
        for digito in range(len(intento)):
            if intento[digito] != codigo_secreto[digito]:
                if intento[digito] in digitos_restantes:
                    aciertos_fuera += 1
                    digitos_restantes.remove(intento[digito])

    return (aciertos_posicion, aciertos_fuera)
        

def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    """Miro cuánta distancia hay entre el número que he introducido y el secreto. Si son iguales devuelvo "EXACTO";
    si la diferencia es de 15 o menos, aviso de que está ardiendo y digo si el secreto es mayor o menor; si la diferencia es mayor,
     aviso de frío con la misma pista. Devuelvo el texto con esa pista."""
    
    respuesta = ""
    diferencia = abs(codigo_secreto - intento) 
    
    if codigo_secreto == intento : ## Si los numeros son identicos se devuelve una respuesta:
        respuesta = "EXACTO"
         
    elif diferencia <= 15 : ## Si la diferencia de la resta es menor o igual a 15 :
        if codigo_secreto > intento: ##comprobamos si despues de  el secreto es mayor que el intento le damos una pista de que el co0digo es mayor que el numero introducido:
            respuesta = "ARDIENDO_MAYOR"
        else:
            respuesta = "ARDIENDO_MENOR" ## Si no lo és:
    elif diferencia > 15: ## Si la difererncia es mayor a 15 
        if codigo_secreto > intento: ## comprobamossi el codigo sigue siendo mayor que el intento 
            respuesta = "FRIO_MAYOR"
        else:
            respuesta = "FRIO_MENOR"

    return respuesta

def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    """Comparo la palabra introducida con la solución y devuelvo un mensaje diciendo si coinciden o no."""
    solucion.strip().lower()
    intento.strip().lower()

    if intento == solucion:
        resultado = "Las palabras coinciden"
    else:
        resultado = "Las palabras no coinciden "
    return resultado

def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    """ Compruebo si la opción elegida está entre las seguras y devuelvo True si lo está,
    o False si no."""
    opcion_elegida = opcion_elegida.strip().lower()
    opcion_segura = False

    if opcion_elegida in opciones_seguras:
        opcion_segura = True
    
    return opcion_segura