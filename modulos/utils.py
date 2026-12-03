"""Modulo utils.py"""

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """
    mientras que el usuario no agregue un numero dentro del rango le volvera a pedir un numero, hasta que se agregue un numero dentro del rango.
    En caso de que se agregue un caracter dira que hay un error de formato.   
    """ 
    valido = True
    while valido == True:
        try:
            numero = int(input(f"{mensaje} entre {minimo} y {maximo}: "))
            if numero < minimo or numero > maximo:
                print(f"Esta mal, ya que el numero debe estar entre {minimo} y {maximo}.")
            else:
                valido = False
        except ValueError:
            print("Error de formato. Introduce un numero")
    return numero

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    """
    lee una cadena, elimina espacios delante y detrás y la convierte a minúsculas
    si el texto está vacío o no coincide con las opciones válidas 
    vuelve a pedirlo mediante un bucle hasta recibir una entrada correcta.
    """
    valido = False
    while valido == False:
        texto = input(mensaje)
        texto = texto.strip().lower()
        valido = True

        if permitir_vacio == False and texto == "":
            print("La cadena no puede estar vacia")
            valido = False
        elif opciones_validas is not None and texto not in opciones_validas:
            print("Tu opción no es valida. Las opciones validas son:", opciones_validas)
            valido = False

    return texto

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    """
    tira los dados y devuelve la suma de la tirada, si tiene un valor forzado devuelve el valor forzado
    si la cantidad es menor o igual a 0 devuelve 0, si las caras son menores a 2 ajusta el dado a 2 caras.
    """
    import random
    devuelve = 0

    if caras < 2:
        caras = 2

    if valor_forzado is not None:
        devuelve = valor_forzado
    elif cantidad <= 0:
        devuelve = 0
    else:
        for i in range(cantidad):
            numero = random.randint(1, caras)
            devuelve = devuelve + numero

    return devuelve

def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:    
    """
    Comprueba si un evento ocurre según un porcentaje de exito entre 0 y 100,
    devolvera verdadero si el valor aleatorio o forzado es menor o igual al porcentaje,
    creando que devuelva falso en 0 o menos y verdadero en 100 o mas
    """
    import random
    if porcentaje <= 0:
        respuesta = False
    elif porcentaje >= 100:
        respuesta = True
    
    if valor_azar is not None:
        if valor_azar <= porcentaje:
            respuesta = True
        else:
            respuesta = False       

    return respuesta    