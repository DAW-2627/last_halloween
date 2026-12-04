from collections import Counter

def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    hora = (hora_actual + horas_a_sumar) % 12
    if hora == 0:
        hora = 12
    return hora

def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    resultado = (0, 0)
    intento = intento.lower()
    codigo_secreto = codigo_secreto.lower()
    if (set(intento) & set(codigo_secreto))=="":
        resultado = (0, 0)
    else:
        maximo=len(codigo_secreto)
        limite=0
        while limite<maximo:
            if intento==codigo_secreto and len(codigo_secreto)==3:
                resultado=(3, 0)
                limite=maximo
            elif intento!=codigo_secreto and sorted(intento)==sorted(codigo_secreto) and len(codigo_secreto)==3:
                if intento[0]==codigo_secreto[0] and intento[1]==codigo_secreto[1]:
                    resultado=(2, 1)
                elif intento[0]==codigo_secreto[0] and intento[2]==codigo_secreto[2]:
                    resultado=(2, 1)
                elif intento[1]==codigo_secreto[1] and intento[2]==codigo_secreto[2]:
                    resultado=(2, 1)
                elif intento[0]==codigo_secreto[0] or intento[1]==codigo_secreto[1] or intento[2]==codigo_secreto[2]:
                    resultado=(1, 2)
                else:
                    resultado=(0, 3)
                    limite=maximo
            else:
                if intento[limite]==codigo_secreto[0]:
                    resultado=(resultado[0]+1, resultado[1])
                elif intento[limite] in codigo_secreto:
                    resultado=(resultado[0], resultado[1]+1)
                codigo_secreto=codigo_secreto[1:]
            limite+=1
    return resultado

def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    diferencia=0
    resultado=""
    diferencia=codigo_secreto-intento
    if intento==codigo_secreto:
        resultado="EXACTO"
    elif codigo_secreto>intento:
        if diferencia<=15:
            resultado="ARDIENDO_MAYOR"
        else:
            resultado="FRIO_MAYOR"
    else:
        if diferencia>=-15:
            resultado="ARDIENDO_MENOR"
        else:
            resultado="FRIO_MENOR"
    return resultado

def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    return intento.lower().strip() == solucion.lower().strip()

def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    resultado = False
    if opcion_elegida.lower().strip() in opciones_seguras:
        resultado = True
    return resultado