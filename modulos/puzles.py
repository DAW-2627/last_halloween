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

    if intento == codigo_secreto:
        return "EXACTO"

    if codigo_secreto > intento:
        diferencia = codigo_secreto - intento
    else:
        diferencia = intento - codigo_secreto

    if diferencia <= 15 and codigo_secreto > intento:
        return "ARDIENDO_MAYOR"
    elif diferencia <= 15 and codigo_secreto < intento:
        return "ARDIENDO_MENOR"
    elif diferencia > 15 and codigo_secreto > intento:
        return "FRIO_MAYOR"
    elif diferencia > 15 and codigo_secreto < intento:
        return "FRIO_MENOR"

def verificar_palabra_clave(intento: str, solucion: str) -> bool:

    intento = intento.lower().strip()

    if intento == solucion:
        return True
    else:
        return False
    
