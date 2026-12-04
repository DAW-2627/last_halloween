import random

#ACABADA
def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    '''
    Pregunta por un numero entre un máximo y un mínimo
    Si pone un valor no numérico captura el error y vuelve al bucle
    '''
    eleccion = ""
    while eleccion == "":
        try:
            eleccion = int(input(mensaje))
            if eleccion > maximo or eleccion < minimo:
                eleccion = ""
                print(f"Introdice un numero válido entre {minimo} y {maximo}")

        except ValueError:
            print(f"Introdice un numero válido entre {minimo} y {maximo}")

    return eleccion
#ACABADA
def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    '''
    Lee un string que lo pasa a minusculas y limpia espacios de los laterales.
    Si se permite vacio se puede dejar en blanco.
    Si se definen opciones validas, el texto tiene que pertenecer a la lista.    
    '''
    texto = str(input(mensaje).strip().lower())

    while permitir_vacio == False and texto == "":
        texto = str(input(mensaje).strip().lower())

    if opciones_validas != None:
        while texto not in opciones_validas:
            texto = str(input(mensaje).strip().lower())

    return texto
#ACABADA
def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    '''
    Esta funcion simula una tirada de dados.
    Si hay un valor forzado lo devuelve.
    Almenos tiene que haber 2 caras si no hay caras devuelve 0.
    Luego se tira el dado segun la cantidad de veces que se define.
    '''
    resultado = 0
    contador_dados = 0

    if valor_forzado != None:
        resultado = valor_forzado
    
    if caras < 2:
        caras = 2

    if cantidad <= 0:
        resultado = 0


    while contador_dados < cantidad and valor_forzado == None:
        resultado += random.randint(1, caras)
        contador_dados += 1

    return resultado
#ACABADA
def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    '''
    Determina si un evento con probablilidad porcentaje ocurre.
    Si el valor al azar no es none se usa ese valor.
    Si el valor aleatorio es menor o igual al porcentaje el evento ocurre
    '''
    resultado = False
    valor = 0

    if porcentaje <= 0:
        resultado = False

    elif porcentaje >= 100:
        resultado = True

    if valor_azar!= None:
        valor = valor_azar

    else:
        valor = random.randint(1, 100)

    if valor <= porcentaje:
        resultado = True
    
    return resultado