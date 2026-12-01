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
    
    if valor_forzado != None:
        return valor_forzado
    if caras < 2:
        caras = 2
    if cantidad <= 0:
        return 0
    
    total = 0
    for i in range(cantidad):
        total = total + random.randint(1, caras)

    return total
        
        



def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    if porcentaje <= 0:
        return False
    if porcentaje >= 100:
        return True
    if valor_azar == None:
        valor_azar = random.randint(1, 100)
                
    if valor_azar <= porcentaje:
        return True
    else:
        return False
