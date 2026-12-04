def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    resultado = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return resultado

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    """Compara dos códigos y devuelve la cantidad de aciertos en posición y fuera de posición sin contar dos veces el mismo dígito."""
    acierto_posicion = 0
    acierto_fuera_posicion = 0
    numero_restante_intento = []
    numero_restante_codigo = []

    if len(intento) == len(codigo_secreto):
        indice = 0

        while indice < len(intento):
            if intento[indice] == codigo_secreto[indice]:
                acierto_posicion += 1
            else:
                numero_restante_intento.append(intento[indice])
                numero_restante_codigo.append(codigo_secreto[indice])

            indice += 1

        for numero in numero_restante_intento:
            indice_codigo = 0
            encontrado = False

            while indice_codigo < len(numero_restante_codigo) and encontrado == False:
                if numero == numero_restante_codigo[indice_codigo]:
                    acierto_fuera_posicion += 1
                    numero_restante_codigo.remove(numero)
                    encontrado = True
                else:
                    indice_codigo += 1

    return acierto_posicion, acierto_fuera_posicion

def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    """Compara el intento con el código secreto e indica qué tan cerca está y si debe ser mayor o menor."""
    resultado = ""
    diferencia = abs(codigo_secreto - intento)
    if codigo_secreto == intento:
        resultado = "EXACTO"
    elif diferencia <= 15:
        if codigo_secreto > intento:
            resultado = "ARDIENDO_MAYOR"
        else:
            resultado = "ARDIENDO_MENOR"
    else:
        if codigo_secreto > intento:
            resultado = "FRIO_MAYOR"
        else:
            resultado = "FRIO_MENOR"
    return resultado

def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    """Comprueba si el intento coincide con la solución ignorando mayúsculas y espacios externos."""
    resultado = False
    intento = intento.lower().strip()
    solucion = solucion.lower().strip()
    if intento == solucion:
        resultado = True
    return resultado

def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    """Comprueba si la opción elegida está dentro de la lista de opciones seguras ignorando las mayúsculas."""
    resultado = False
    indice = 0
    opcion_elegida = opcion_elegida.lower()
    while indice < len(opciones_seguras) and (resultado == False):
        if opcion_elegida == opciones_seguras[indice]:
            resultado = True
        else:
            indice += 1
    return resultado