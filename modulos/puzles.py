def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    """
    Esta funcion sirve para calcular la hora del reloj, pero con los matices de que son las horas del 1 al 12
    (no hay 0).
    """
    return ((hora_actual - 1 + horas_a_sumar) % 12) + 1




def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    """
    Esta funcion sirve para comprobar si un string introducido por el jugador y
    el string del codigo secreto coinciden. Devuelve una tupla donde se dice si
    se ha acertado en la misma posicion exacta o si se han acertado digitos en
    otra posicion.
    """
    
    resultado = (0, 0)
    
    if len(intento) != len(codigo_secreto):
        resultado = (0, 0)
    else:
        lista_intento = list(intento)
        lista_secreto = list(codigo_secreto)
            
        aciertos_posicion = 0
        aciertos_fuera_posicion = 0
        
        for i in range(len(lista_intento)):
            if lista_intento[i] == lista_secreto[i]:
                aciertos_posicion = aciertos_posicion + 1
                lista_intento[i] = None
                lista_secreto[i] = None
        for digito in lista_intento:
            if digito != None and digito in lista_secreto:
                aciertos_fuera_posicion = aciertos_fuera_posicion + 1
                indice = lista_secreto.index(digito)
                lista_secreto[indice] = None
        
        resultado = (aciertos_posicion, aciertos_fuera_posicion)
    return resultado





def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    """
    Esta funcion simplemente compara dos enteros y calcula cuanta distancia numerica
    hay entre ellos, devolviendo un string segun su cercanía o lejanía.
    """
    
    diferencia = abs(codigo_secreto - intento)
    resultado = ""

    if codigo_secreto == intento:
        resultado = "EXACTO"
    elif diferencia <= 15:
        if codigo_secreto > intento:
            resultado = "ARDIENDO_MAYOR"
        elif codigo_secreto < intento:
            resultado = "ARDIENDO_MENOR"
    elif diferencia > 15:
        if codigo_secreto > intento:
            resultado = "FRIO_MAYOR"
        elif codigo_secreto < intento:
            resultado = "FRIO_MENOR"
    return resultado




def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    """
    Esta funcion comprueba si un string introducido por el jugador coincide
    con el string de la solucion, limpiandolos antes en minusculas y quitando 
    posibles espacios.
    """
    
    intento_limpio = intento.strip().lower()
    solucion_limpia = solucion.strip().lower()
    resultado = False

    if intento_limpio == solucion_limpia:
        resultado = True
    else:
        resultado = False
    return resultado





def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    """
    Esta funcion comprueba si la opcion elegida por el jugador esta lentro de la lista
    de opciones seguras. Devuelve un booleano para confirmar si esta o no.
    """
    
    opcion_elegida_limpia = opcion_elegida.strip().lower()
    resultado = False

    if opcion_elegida_limpia in opciones_seguras:
        resultado = True
    else:
        resultado = False
    return resultado