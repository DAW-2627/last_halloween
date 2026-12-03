# Aritmetica y Deduccion
def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    '''
    Tiene que calcular la hora de un reloj de 12 horas (marcado de 1 a 12, sin hra 0) tras sumar "horas_a_sumar".
    Formula de la base 1 : ((hora_actual - 1 + horas_a_sumar) % 12) + 1.
    '''
    calculo = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return calculo

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    '''
    Tiene que comparar dos cadenas numericas de la misma longitud y devuelve (aciertos_posicion, aciertos_fuera_posicion).
    aciertos_posicion: tendra digitos identicos en la misma posicione xacta.
    aciertos_fuera_posicion: tendran los digitos que aparecen en el codigo secreto pero en otra posicion, SIN DUPLICAR LOS CONTEOS si hay digitos repetidos.
    Si las longitudes son diferentes, devolvera (0, 0).
    '''
    if len(intento) != len(codigo_secreto):
        resultado = (0, 0)
    else:
        aciertos_posicion = 0
        aciertos_fuera_posicion = 0

        # Tiene que contar los aciertos exactos posicion por posicion.
        for acierto in range(len(intento)):
            if intento[acierto] == codigo_secreto[acierto]:
                aciertos_posicion += 1

        # Tiene que contar los que ya fueron exactos para que no se cuenten dos veces. Set quita los repetidos.
        for digito in set(intento):
            if digito in codigo_secreto:
                aciertos_fuera_posicion += min(intento.count(digito), codigo_secreto.count(digito))
        aciertos_fuera_posicion -= aciertos_posicion
        resultado = (aciertos_posicion, aciertos_fuera_posicion)

    return resultado

def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    '''
    Tiene que comparar dos numeros enteros de tres digitos (100-999):
        Si coinciden: "EXACTO".
        Si se diferencian <= 15: (si secreto > intento) "ARDIENDO_MAYOR" o (si secreto < intento) "ARDIENDO_MENOR".
        Si se diferencian > 15: (si secreto > intento) "FRIO_MAYOR" o (si secreto < intento) "FRIO_MENOR".
    '''
    if codigo_secreto == intento:
        distancia = "EXACTO"
    else:

    # Calcula la distancia sin importar si es positiva o negativa.
        distancia = abs(codigo_secreto - intento)

        if distancia <= 15:
            if codigo_secreto > intento:
                distancia = "ARDIENDO_MAYOR"
            else:
                distancia = "ARDIENDO_MENOR"
        else:
            if codigo_secreto > intento:
                distancia = "FRIO_MAYOR"
            else:
                distancia = "FRIO_MENOR"
    return distancia

def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    '''
    Tiene que comprobar si el intento coincide con la palabra solucion ignorandoo las mayusculas y los espacios externos.
    '''
    palabra_clave = intento.strip().lower() == solucion.strip().lower()

    return palabra_clave

def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    '''
    Tiene que devolver True si la opcion seleccionada (en minisculas) esta dentro de opciones_seguras.
    '''
    opcion_limpia = opcion_elegida.strip().lower()
    if opcion_limpia in opciones_seguras:
        opcion_oficial = True
    else:
        opcion_oficial = False
    return opcion_oficial