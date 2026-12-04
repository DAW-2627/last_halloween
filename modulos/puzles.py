
def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    '''
    Esta funciomn usa la hora actual y un nuero de entero de horas a sumar para obtener una hora nueva
    '''
    nueva_hora = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return nueva_hora

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
  intento_limpio = intento.lower().replace(" ", "")
  secreto_limpio = codigo_secreto.lower().replace(" ", "")

  long_intento = len(intento_limpio)
  long_codigo_secreto = len(secreto_limpio)

  if long_intento != long_codigo_secreto:
    return (0, 0)
  else:
    aciertos_posicion = 0
    aciertos_fuera_posicion = 0

    usado_intento = [False] * long_intento
    usado_secreto = [False] * long_codigo_secreto

    for i in range(long_intento):
      if intento_limpio[i] == secreto_limpio[i]:
        aciertos_posicion += 1
        usado_intento[i] = True
        usado_secreto[i] = True

    for i in range(long_intento):
      for j in range(long_codigo_secreto):
        if (
            not usado_intento[i]
            and not usado_secreto[j]
            and intento_limpio[i] == secreto_limpio[j]
        ):
          aciertos_fuera_posicion += 1
          usado_intento[i] = True
          usado_secreto[j] = True

    return (aciertos_posicion, aciertos_fuera_posicion)

def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    resultado = ""
    diferencia = 0
    diferencia = codigo_secreto - intento
    if codigo_secreto == intento:
        resultado = "EXACTO"
    elif codigo_secreto > intento:
        if diferencia<=15:
            resultado="ARDIENDO_MAYOR"
        elif diferencia > 15:
            resultado = "FRIO_MAYOR"
    else:
        if diferencia >= -15:
            resultado = "ARDIENDO_MENOR"
        else:
            resultado = "FRIO_MENOR"
    return resultado

def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    intento_clean= intento.lower().strip()
    if intento_clean != solucion:
        return False
    else:
        return True

def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    opcion_elegida = opcion_elegida.lower()
    if opcion_elegida not in opciones_seguras:
        return False
    else:
        return True
