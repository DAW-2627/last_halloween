import random

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    '''
    La funcion pide y lee un numero entero que tiene que estar dentro de los parametros indicados 
    en caso de no estar dentro de esos parametros dara error o si no es un valor entero
    '''

    while True:
        try:
            entero = int(input(mensaje))
            if entero >= minimo and entero <= maximo:
                return entero
            else:
                print(
                f"El valor no está dentro de los parámetros solicitados, "
                f"que son entre {minimo} y {maximo}.")
        except ValueError:
            print("Debe introducir un número entero.")
    return entero 

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    '''
    Esta funcion pide un mensaje y limpia el mensaje quitando los espacio a los costados
    haciendo minusculas sus caracteres, luego se comprueba si la entrada esta en la lista
    , en caso de no estarlo se devuelve un error
    '''
    valido = False

    while not valido:
        entrada = input(mensaje).strip().lower()
        if entrada == "" and not permitir_vacio:
            print("Por favor introduzca un mensaje")
        elif entrada != "" and opciones_validas is not None and entrada not in opciones_validas:
            print("La opcion introducida no es valida", "las opciones validas son:", opciones_validas)
        else:
            valido = True
    return entrada

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    '''
    Esta funcion simula el lanzamiento de dados y suma su resultados
    '''
    valor_lanzamiento = sum(random.randint(1, caras) for _ in range(cantidad))
    if valor_forzado is not None :
        valor_lanzamiento = valor_forzado 
    elif cantidad <= 0:
        valor_lanzamiento = 0 
    if caras < 2:
        caras = 2 
    
    return valor_lanzamiento

def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    '''
    Esta funcion comprueba si un valor aleatorio esta dentro de un porcentaje
    '''
    if porcentaje <= 0:
        return False 
    if porcentaje >= 100:
        return True 
    if valor_azar is not None:
        valor_azar = random.randint (1, 100) 

    return valor_azar <= porcentaje 

          



 



        

            

   

