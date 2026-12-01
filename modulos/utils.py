 # E/S segura, excepciones, azar determinista y dados
import random

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    '''
    Esta funcion tiene que solicitar un numero entero mostrando el rango permitido.
    Si hay un "ValueError" hay que capturarlo con un try/except si la entrada del usuario contiene caracteres no numericos o espacios vacios.
    Se debe de insistir en un bucle hasta que el usuario introduzca un numero entero dentro de [minimo, maxim].
    '''
    valido = False
    while not valido:
        entrada = input(f"{mensaje} [{minimo}-{maximo}]:")
        try:
            valor = int(entrada.strip())
            if minimo <= valor <= maximo:
                valido = True
            else:
                print(f"ERROR: El numero debe esatr entre {minimo} y {maximo}.")
        except ValueError:
            print(f"ERROR: Debes introducir un numero entero.")
    return valor