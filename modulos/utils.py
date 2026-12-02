import random

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    '''
    Pregunta por un numero entre un máximo y un mínimo
    '''
    eleccion = ""
    while eleccion == "":
        try:
            eleccion = int(input(mensaje))
            if eleccion > maximo or eleccion < minimo:
                eleccion = ""
                print(f"Introdice un numero válido entre {minimo} y {maximo}")

        except ValueError:
            print(f"Introdice un numero válido entre {minimo} y {maximo}")

    return eleccion

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:

    texto = str(input(mensaje).strip().lower())

    while permitir_vacio == False and texto == "":
        texto = str(input(mensaje).strip().lower())

    if opciones_validas != None:
        while texto not in opciones_validas:
            texto = str(input(mensaje).strip().lower())

    return texto

#Falta acabar
def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    ...

#Falta acabar
def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    
    if valor_azar != None and valor_azar <= porcentaje:
        return True
    
    elif porcentaje <= 0:
        return False 

    elif porcentaje >= 100:
        return True

