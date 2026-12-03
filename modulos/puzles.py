'''
calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int
En un reloj de 12 horas (marcado de 1 a 12, sin hora 0), calcula la hora tras sumar horas_a_sumar.
Fórmula de base 1: ((hora_actual - 1 + horas_a_sumar) % 12) + 1.
'''

def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    hora_nueva = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return hora_nueva

'''
evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple
Compara dos cadenas numéricas de la misma longitud y retorna (aciertos_posicion, aciertos_fuera_posicion).  
    aciertos_posicion: dígitos idénticos en la misma posición exacta.
    aciertos_fuera_posicion: dígitos que aparecen en el código secreto pero en otra posición,
    sin duplicar conteos si hay dígitos repetidos.   
    Si las longitudes difieren, devuelve (0, 0).
'''

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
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

'''
evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str
Compara dos números enteros de tres dígitos (100–999):
Coinciden: "EXACTO".
Diferencia ≤ 15 : "ARDIENDO_MAYOR" (si secreto > intento) o "ARDIENDO_MENOR" (si secreto < intento).
Diferencia > 15 : "FRIO_MAYOR" (si secreto > intento) o "FRIO_MENOR" (si secreto < intento).
'''

def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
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

'''
verificar_palabra_clave(intento: str, solucion: str) -> bool
Comprueba si el intento coincide con la palabra solución ignorando mayúsculas y espacios externos.
'''  

def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    intento_limpio = intento.lower().strip()
    solucion_limpia = solucion.lower().strip()
    
    if intento_limpio == solucion_limpia:
        verificacion = True
    else:
        verificacion = False

    return verificacion

'''
desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool
Retorna True si la opción seleccionada (en minúsculas) está dentro de opciones_seguras.
'''

def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    opcion_minuscula = opcion_elegida.lower()

    if opcion_minuscula in opciones_seguras:
        opcion_seleccionada = True
    else:
        opcion_seleccionada = False
    
    return opcion_seleccionada