import random

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    while True:
        try:
            entero = int(input(f"{mensaje} ({minimo}-{maximo}): "))
            if minimo <= entero <= maximo:
                return entero
            else:
                print("Numero fuera de rango")

        except ValueError:
            print("Error: debes introducir un número entero válido.")



def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    while True:
        texto = input(mensaje).strip().lower()

        if permitir_vacio == False and texto == "":
            print("Error: la entrada no puede estar vacía.")
        elif opciones_validas != None and texto not in opciones_validas:
            print("Error: opción no válida")
        else:
            return texto




def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:

    resultado = 0

    if valor_forzado != None:
        resultado = valor_forzado
    elif cantidad <= 0:
        resultado = 0
    else:
        if caras < 2:
            caras = 2
        total = 0
        for i in range(cantidad):
            total = total + random.randint(1, caras)
        resultado = total
    
    return resultado
        
        



def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:

    resultado = False
    if porcentaje <= 0:
        resultado = False
    elif porcentaje >= 100:
        resultado = True
    else:
        if valor_azar == None:
            valor_azar = random.randint(1, 100)
        if valor_azar <= porcentaje:
            resultado = True
        else:
            resultado = False
    return resultado
