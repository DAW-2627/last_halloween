'''
leer_entero(mensaje: str, minimo: int, maximo: int) -> int
Solicita un número entero mostrando el rango permitido. Captura ValueError mediante try-except si la entrada contiene caracteres no numéricos o 
espacios vacíos. Insiste en bucle hasta que el usuario introduzca un entero dentro de [minimo, maximo].
'''

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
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

'''
leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str
Lee una cadena limpiando espacios externos (.strip()) y pasándola a minúsculas (.lower())
Si permitir_vacio es False, repite la petición si la cadena queda vacía.
Si se proporciona opciones_validas (ej: ["norte", "sur"]), verifica que pertenezca a la lista.
'''

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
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

'''
tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int
Simula el lanzamiento de dados devolviendo la suma total.
    Si valor_forzado no es None, devuelve directamente dicho valor (facilita pruebas deterministas).
    Si caras < 2, asegura al menos 2 caras. Si cantidad <= 0, devuelve 0.
'''

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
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

'''
comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool
Determina si un evento con probabilidad porcentaje (0 a 100) ocurre.
    Si porcentaje <= 0 retorna False; si porcentaje >= 100 retorna True.
    Si valor_azar no es None, se utiliza dicho entero (entre 1 y 100) en lugar de llamar a random.randint(1, 100). Retorna True si valor_azar <= porcentaje.
'''

def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:    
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