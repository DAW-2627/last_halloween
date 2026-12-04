

import random 


def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """
    Solicita un numero entero dentro de un rango concreto.
    """
    seleccion = 0
    while seleccion == 0:
       
        try:
            entrada = int(input(f"{mensaje}: "))
            
            if entrada > minimo and entrada < maximo:
                seleccion = 1
        
        except ValueError:
            seleccion = 0
        
    return entrada 


def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    """
    Solicita un string asegurnadose que no tenga carácteres no deseados y verifica que pertenezca a la lista.
    """

    while permitir_vacio == False: 
        entrada = str(input(f"{mensaje}: "))
        entrada = entrada.strip().lower()
        
        if entrada == "":
            entrada = str(input(f"{mensaje}: "))
            entrada.strip().lower()
        else:
            permitir_vacio = True
        
        if opciones_validas is not None and entrada in opciones_validas:
            permitir_vacio = True

    return entrada


def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    """
    Simula el lanzamiento de dados obteniendo la suma de ambos.
    """

    resultado = 0
    
    if valor_forzado != None:
        return valor_forzado 

    if caras < 2: 
        caras = 2
        

    if cantidad <= 0:
        cantidad = 0
         

    while cantidad > 0: 
        resultado += random.randint(1, caras)
        cantidad -= 1 

    return resultado 


def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool: 
    """
    Determina si el evento tiene o no la probabilidad de ocurrir.
    """
    ocurrencia = False 
    if porcentaje <= 0: 
        ocurrencia = False

    if porcentaje >= 100:
        ocurrencia = True 

    if valor_azar is not None and valor_azar <= porcentaje:
        ocurrencia = True 

    return ocurrencia 


    
    




