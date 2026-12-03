def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    hora_nueva = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return hora_nueva

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
##Si no tienen la misma longitud se devuelve una posicion 0 y 0 aciertos 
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
    respuesta = ""
    ##Restamos al codigo el intento y añadimos un abs() que nos devuelve el valor positivo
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
    solucion.strip().lower()
    intento.strip().lower()

    if intento == solucion:
        resultado = "Las palabras coinciden"
    else:
        resultado = "Las palabras no coinciden "
    return resultado

def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    opcion_elegida = opcion_elegida.strip().lower()
    opcion_segura = False

    if opcion_elegida in opciones_seguras:
        opcion_segura = True
    
    return opcion_segura