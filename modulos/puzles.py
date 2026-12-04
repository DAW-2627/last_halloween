#ACABADA
def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    '''
    Calcula la hora amb la formula facilitada.
    '''

    return int(((hora_actual - 1 + horas_a_sumar) % 12) + 1)
#ACABADA
def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    '''
    Esta funcion compara 2 strings y retorna los aciertos de posicion y los aciertos en otra posicion.
    Si la longitud es diferente no lo valida.
    '''

    aciertos_posicion = 0
    aciertos_fuera_posicion = 0
    contador = 0

    if len(intento) != len(codigo_secreto):
        aciertos_fuera_posicion = 0
        aciertos_posicion = 0

    elif intento == codigo_secreto:
        aciertos_posicion = len(codigo_secreto)

    else:

        try:
            while contador < len(intento):      
                if intento[contador] == codigo_secreto[contador]:
                    aciertos_posicion += 1
                    codigo_secreto = codigo_secreto.replace(codigo_secreto[contador], "")


                elif intento[contador] in codigo_secreto:
                    aciertos_fuera_posicion += 1

                contador +=1
            
        except IndexError:
            None

    return aciertos_posicion, aciertos_fuera_posicion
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
