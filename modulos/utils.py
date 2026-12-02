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

#ACABADA
def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    '''
    Esta funcion simula una tirada de dados.
    Si hay un valor forzado lo devuelve.
    Almenos tiene que haber 2 caras si no hay caras devuelve 0.
    Luego se tira el dado segun la cantidad de veces que se define.
    '''
    if valor_forzado != None:
        return valor_forzado
    
    if caras < 2:
        caras = 2

    if cantidad <= 0:
        return 0


    resultado = 0
    contador_dados = 0

    while contador_dados < cantidad:
        resultado += random.randint(1, caras)
        contador_dados += 1

    return resultado

#Falta acabar
def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    
    if valor_azar != None and valor_azar <= porcentaje:
        return True
    
    elif porcentaje <= 0:
        return False 

    elif porcentaje >= 100:
        return True

