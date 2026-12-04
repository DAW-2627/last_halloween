def calcular_hora_reloj(hora_actual:int,horas_a_sumar:int) ->int:
    '''
    Calcular la hora en un reloj de 12 horas despes de sumar unas horas
    '''
    resultado=((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return resultado
def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    '''
    Comparar si el intento del jugador cuanside con el numero secrito y si no miramos 
    cuantaos digitos aparecen en el codigo secreto en la misma posicion esxavta o fuera 
    '''
    aciertos_posicion=0
    aciertos_fuera_posicion=0
    secrito=list(codigo_secreto)
    if len (intento) != len(codigo_secreto):
        aciertos_posicion = 0
        aciertos_fuera_posicion = 0

    else :
        for i in range(len(intento)):
            if intento[i]==codigo_secreto[i]:
                aciertos_posicion +=1
                secrito[i] = None
        for i in range(len(intento)):
            if intento[i]!=codigo_secreto[i] and  intento[i] in secrito:
                aciertos_fuera_posicion+=1
                secrito.remove(intento[i])
    return aciertos_posicion,aciertos_fuera_posicion
def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    '''
    Comparar 2 numero interos de tres digitos y combrobar se la diferencia entre 
    los 2 sera mas o menos de 15 y apartir de alli se dice si es cerca o no
    '''
    if intento==codigo_secreto:
        resultado="EXACTO"
    else:
        # calcular la deferncia que tiene que ser positiva da equal quien es mayor que otro"valor absuluto"
        if abs(codigo_secreto-intento) <=15:
            if codigo_secreto<intento:
                resultado="ARDIENDO_MENOR"
            else:
                resultado="ARDIENDO_MAYOR"
        if abs(codigo_secreto-intento) >15:
            if codigo_secreto<intento:
                resultado="FRIO_MENOR"
            else:
                resultado="FRIO_MAYOR"
    return resultado
def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    '''
    Compreuba si el intento coincide son la pabalabra solucion ,ignurarndo mayúsculas y espacios externos
    '''
    intento=intento.upper().split()
    solucion=solucion.upper().split()
    if intento==solucion:
        return True
def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    '''
    compreuba si opcion seleccionada esta dentro de lista de opciones_seguras ignorando las mayusculas
    '''
    opcion_elegida=opcion_elegida.lower()
    if opcion_elegida in opciones_seguras:
        return True

