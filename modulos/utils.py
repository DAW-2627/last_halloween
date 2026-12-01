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
    return



def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    return



def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    return

