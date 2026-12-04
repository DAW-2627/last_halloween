"""Modulo puzles.py"""

def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    """
    Funcion que calcula la hora en formato de 12 horas, sumado de la hora actual.
    """
    hora_nueva = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return hora_nueva

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    """
    Funcion que compara dos cadenas numericas, a traves de su longitud, su posicion exacta o en otra posicion.
    Devuelve los aciertos por posicion y fuera de posicion, si la distancia es diferente devolvera 0 y no compara.
    """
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

def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    """
    Funcion que compara la proximidad del codigo secreto y el intento.
    Devolvera un mensaje diciendo si te estas aproximando al codigo secreto, o si lo encontraste.
    """
    if codigo_secreto < intento:
        diferencia = intento - codigo_secreto
    else:
        diferencia = codigo_secreto - intento

    if diferencia == 0:
        mensaje = "EXACTO"
    elif diferencia <= 15:
        if codigo_secreto > intento:
            mensaje = "ARDIENDO_MAYOR"
        else:
            mensaje = "ARDIENDO_MENOR"
    elif diferencia > 15:
        if codigo_secreto > intento:
            mensaje = "FRIO_MAYOR"
        else:
            mensaje = "FRIO_MENOR" 
    return mensaje      

def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    """
    Funcion que comprueba si el intento coincide con la palabra clave, 
    ignorando mayúsculas y espacios externos. Devuelve un booleano.
    """
    intento_limpio = intento.lower().strip()
    solucion_limpia = solucion.lower().strip()
    
    if intento_limpio == solucion_limpia:
        verificacion = True
    else:
        verificacion = False

    return verificacion

def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    """
    Funcion que comprueba que la opcion elegida se encuentra en las opciones
    seguras ignorando mayúsculas y espacios externos. Devuelve un booleno
    """
    opcion_minuscula = opcion_elegida.lower()

    if opcion_minuscula in opciones_seguras:
        opcion_seleccionada = True
    else:
        opcion_seleccionada = False
    
    return opcion_seleccionada