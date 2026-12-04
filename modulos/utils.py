""" Esto es para las utilidades seguras, tirar dado y las probabilidades que lleva el juego """

import random


def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """Aqui pide un numero entero al usuario hasta que da el valido, mensaje es el texto q se le mostrara y minimo y maximo son los limites contando con ellos tambien y retorna es el numero entero valido"""
    while True:
        try: 
            numero = int(input(f"{mensaje} [{minimo}-{maximo}]: "))
        except ValueError:
            print("Hermano, no has escrito na")
            continue
        if minimo <= numero <= maximo:
            return numero
        else:
            print(" te has saltao el limite, intenta de nuevo") 


def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    """ Pide un texto al usuario y lo devuelve limpio. Parámetros: mensaje: el texto que ve el usuario cuando se le pide algo. opciones_validas: lista de respuestas permitidas. Si no se pasa (None), vale cualquier texto. permitir_vacio: si es False, se avisa al usuario y se vuelve a preguntar cuando deja la respuesta en blanco. Si es True, se acepta una respuesta vacía. Retorna: El texto escrito por el usuario, sin espacios a los lados y en minúsculas. """
    while True:
        texto = input(mensaje).strip().lower()

        if not texto and permitir_vacio == False: 
            print("no lo dejes vacio porfa")
            continue
        if opciones_validas is not None and texto not in opciones_validas and texto: 
            print("señor esto no es una opción")
            continue
        return texto

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    """ Aqui ponemos el numero de caras, la cantidad de dados, sumar el resultado que sale de los dados y devolver el total o el valor forzado"""
    if valor_forzado is not None: 
        return valor_forzado
    if caras < 2: 
        caras = 2
    if cantidad <= 0: 
        return 0

    suma_total = 0 
    for i in range(cantidad): 
        suma_total += random.randint(1, caras)
    return suma_total

def comprobar_probabilidad(portcentaje: int, valor_azar: int = None) -> bool:
    if portcentaje <= 0:
        return False

    if portcentaje >= 100:
        return True

    if valor_azar is not None:
        if valor_azar <= portcentaje:
            return True
        else:
            return False
    else:
        numero_azar = random.randint(1, 100)
        if numero_azar <= portcentaje:
            return True
        else:
            return False

    