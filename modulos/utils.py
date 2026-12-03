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

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    '''
    Tiene que leer una cadena y ir limpiando espacios externos y pasandolo a minusculas.
    Si "permitir_vacio" es False, se repite la peticion si la cadena quedo vacia.
    Si en "opciones_validas" se proporciona otra opcion, se tiene que verificar que pertenezca a la lista.
    '''
    valido = False
    while not valido:
        texto = input(mensaje).strip().lower()
        if texto == "" and not permitir_vacio:
            print("ERROR: No peudes dejarlo vacio.")
        elif texto != "" and opciones_validas is not None and texto not in opciones_validas:
            print(f"ERROR: Opciones validas: {opciones_validas}")
        else:
            valido = True
    return texto

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    '''
    Tiene que simular como el lanzamiento de unos dados y tiene que devolver la suma total.
    Si "valor_forzado" no es None, tiene que devolver directamente el valor.
    Si "caras < 2" asegura al menos las 2 caras. Si "cantidad <= 0", pues devuelve 0.
    '''
    if valor_forzado is not None:
        total = valor_forzado
    elif cantidad <= 0:
        total = 0
    else:
        caras = max(caras, 2)
        total = 0
        for cara in range(cantidad):
            total += random.randint(1, caras)
    return total

def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    '''
    Tiene que determinar si un evento con probabilidad "porcentaje" de 0 al 100 ocurre.
    Si el porcentaje <= 0 se vuelve False, si es porcentaje >= 100 se vuelve True.
    Si "valor_azar" no es None, se utiliza el numero entero (entre el 1 y 100) en lugar de llamar a lo de random.randint(1,100).
    Devuelve True si "valor_azar" <= "porcentaje"
    '''
    if porcentaje <= 0:
        resultado = False
    elif porcentaje >= 100:
        resultado = True
    else:
        if valor_azar is None:
            valor_azar = random.randint(1, 100)
        resultado = valor_azar <= porcentaje
    return resultado
