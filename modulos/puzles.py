def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    """
    Calcula la hora del reloj.
    """

    hora = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return hora 


def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:

    aciertos_posicion = 0
    aciertos_fuera_posicion = 0
    intento_sobrante = ""
    codigo_sobrante = ""

    
    comprobacion = min(len(intento), len(codigo_secreto))

    for numero in range(comprobacion):
        if intento[numero] == codigo_secreto[numero]:
            aciertos_posicion += 1
             
        else: 
            intento_sobrante += intento[numero]
            codigo_sobrante += codigo_secreto[numero]

        for numero in intento_sobrante:
            if numero in codigo_sobrante:
                aciertos_fuera_posicion += 1 
                codigo_sobrante = codigo_sobrante.replace(numero, "", 1)

    return aciertos_posicion, aciertos_fuera_posicion





def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    """
    Compara dos numeros y retorna un mensaje dependiendo de lo cerca que estén ambos numeros entre si. 
    """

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
    """
    Compara la igualdad entre dos strings.
    """

    intento = intento.strip().lower()
    if intento == solucion: 
        return True 
    else:
        return False 


def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    """
    Comprueba si el string de opcion seleccionada se encuentra en la lista.
    """

    opcion = opcion_elegida.strip().lower()
    if opcion in opciones_seguras:
        return True 
    else:
        return False


