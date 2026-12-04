import random

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """
    Esta función hace una accion basica de leer un numero entero. Se usa en la narrativa, y la gracia
    es que el primer parametro es el que da el mensaje al usuario, y el minimo y el maximo son las
    opciones a escoger.
    """
    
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
    "Similar a la anterior, esta funcion se usa para leer el texto introducido por el usuario."
    while True:
        texto = input(mensaje).strip().lower()

        if permitir_vacio == False and texto == "":
            print("Error: la entrada no puede estar vacía.")
        elif opciones_validas != None and texto not in opciones_validas:
            print("Error: opción no válida")
        else:
            return texto




def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    """
    Esta funcion se usa para simular el azar de varios dados, dejando a elegir el nnumero de caras y
    la cantidad de dados. Ademas se hace la suma de caras al final.
    """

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
    """
    Esta funcion se usa para comprobar probabilidades, tanto con un valor fijo, como con azar real.
    """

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
