#ACABADA
def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    '''
    Calcula la hora amb la formula facilitada.
    '''

    return int(((hora_actual - 1 + horas_a_sumar) % 12) + 1)

#Falta acabar
def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    '''
    
    '''

    aciertos_posicion = 0
    aciertos_fuera_posicion = 0
    contador = 0

    try:
        for caracter in intento:      
            if caracter == codigo_secreto[contador]:
                aciertos_posicion += 1
                codigo_secreto = codigo_secreto.replace(caracter, "")

            elif caracter in codigo_secreto:
                aciertos_fuera_posicion += 1


    except IndexError:
        return aciertos_posicion, aciertos_fuera_posicion

    return aciertos_posicion, aciertos_fuera_posicion
'''
print(evaluar_codigo_caja_fuerte("382", "382"))
print(evaluar_codigo_caja_fuerte("333", "382"))
print(evaluar_codigo_caja_fuerte("238", "382"))
'''

#ACABADA
def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    '''
    Compara dos numeros y depende de lo cerca que este del numero secreto va dando pistas como "caliente" o "frio".
    '''
    proximidad = ""

    if intento == codigo_secreto:
        proximidad = "EXACTO"

    if codigo_secreto > intento:
        diferencia = codigo_secreto - intento
    else:
        diferencia = intento - codigo_secreto

    if diferencia <= 15 and codigo_secreto > intento:
        proximidad = "ARDIENDO_MAYOR"
    elif diferencia <= 15 and codigo_secreto < intento:
        proximidad = "ARDIENDO_MENOR"
    elif diferencia > 15 and codigo_secreto > intento:
        proximidad = "FRIO_MAYOR"
    elif diferencia > 15 and codigo_secreto < intento:
        proximidad = "FRIO_MENOR"

    return proximidad
#ACABADA
def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    '''
    Verifica si fos paraules son iguals ignorant majuscules i sense espais externs.
    '''
    intento = intento.lower().strip()
    igual = False

    if intento == solucion:
        igual = True

    return igual
#ACABADA  
def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    '''
    Comprova si la opció escollida està dins de la llista opcions seguras.
    '''
    opcion_elegida = opcion_elegida.lower()
    desactivar = False

    if opcion_elegida in opciones_seguras:
        desactivar = True

    return desactivar
