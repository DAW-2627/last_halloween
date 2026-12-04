import random

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """
    Solicitar un numero entero y capturar el ValueError si el usuario introduce letras o deja espacios vacios, seguir con el bucle
    hasta que el usuario introduzca un entero dentro del rango minimo/maximo.
    """
    verdadero = False
    while not verdadero:
        try:
            entero = int(input(mensaje))
            if entero <= maximo and entero >= minimo: 
                verdadero = True
            else:
                print(f"Introducir un numero valido permitido entre {minimo} y {maximo}") 
        except ValueError:
            print("Solo se aceptan numeros :D")
    return entero


def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    """"
    Leer una cadena de texto limpiando espacios externos y pasándola a minúsculas. si "permitir vacio es falso", repite la peticion si la 
    cadena queda vacía, si se proporciona "opciones_validas" verifica que pertezca a la lista.
    """
    verdadero = False
    while not verdadero:
        texto = (input(mensaje).strip().lower())
        if texto == "" and not permitir_vacio: 
            print("Por favor inserte el texto :D")
        elif texto != "" and opciones_validas is not None and texto not in opciones_validas:
            print(f"Estas son tus opciones: {opciones_validas}")
        else:
            verdadero = True
    return texto            


def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    """
    Simular el lanzamiento de un dado devolviendo la suma total, Si es un Valor_forzado(None) se devuelve directamente, si las caras son
    menos que 2, cambiar el dado a 2 caras y si la cantidad es menor o igual a 0, vamos a devolver un 0.
    """
    if valor_forzado is not None:
        return valor_forzado
    if cantidad <= 0:
        return 0
    caras = max(caras,2)
    
    total = 0
    for i in range(cantidad):
        total += random.randint(1,caras)
    return total


def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    """
    Determinar si un evento con probalidad (porcenate) 0 a 100 ocurre.Si porcentaje es menor <= 0 se regresa un Falso y si porcentaje es
    >=100 se regresa un True, si valor_azar no es None, se utiliza dicho entero (1 a 100), hacer un return True si valor_azar <= porcentaje
    """
    aleatorio = random.randint(1,100)
    if porcentaje <= 0:
        return False
    if porcentaje >= 100:
        return True
    if valor_azar is not None:
        aleatorio = valor_azar
    return aleatorio <= porcentaje
