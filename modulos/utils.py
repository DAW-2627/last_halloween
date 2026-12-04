def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    '''
    Esta funcion lo que hace es que pide un mensaje al usuario donde le pide un minimo o maximo en numeros enteros 
    '''
    #valueError va con y try except por si el usuario la puede liar con la respuesta que nos de , strip es por si el usuario puso un espacion y lo quita pa que no hayan errores futuros 
    valido = False 
    while not valido:
        try:
            numero_entero = int(f"{mensaje}[{minimo}-{maximo}]") 
            if minimo <= numero_entero <= maximo:
                
                #que el numero esta entre minimo y el maximo
                valido = True
                return  numero_entero
            else:
                print("Ese numero esta fuera del rango")
        except ValueError:
            print("Eso no es un numero entero")

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str 
    '''
    La funcion leer_texto contiene mensaje str que le pregunta al usuario en texto 
    la segunda variable esta diciendo que le doy al usuario una lista a elegir pero si no contiene es igual a none 
    y lo siguiente que indica es que la ultima variable es booleana y da a entender que es falsa  
    '''
    valido = False 
    while not valido:
        try:
            palabra_valida = input(f"{mensaje} [{opciones_validas}-{permitir_vacio}]")
            if palabra_valida == ""
                valido = True 
                return: palabra_valida
            else:
                print("La palabra no es correcta") continue
            if opciones_validas: list = None and permitir_vacio: bool = False
        #FALTA POR TERMINAR 
        except 
#str significa palabra y none es que no hay nada 
#la viariable permitir vacio es boolena y que es igual a falsa  

import random 
def tirar_dados(caras: int = 6, cantidad = int = 1, valor_forzado: int = None) -> int
''' 
esta funcion lo que hace es qu ete esta diciendo que la funcion contiene la variable  
'''
    if valor_forzado is not None 
        return valor_forzado 
    if cantidad <= o:
        return 0
    if caras < 2 
        caras = 2
        total = 0
#FALTA POR TERMINAR 
def comprobar_probabilidad(porcentaje: int, valor_azar: int = None)
    '''
    esta funcion lo que hace es que esta mostrando variables que una es porcentaje en numeros enteros luego un valor en numeros enteros pero si no hay nada no se devuelve nada 
    '''
    if porcentaje <= 0:
        return False 
    if porcentaje <= 100:
        return True 
    if valor_azar is None:
        valor_azar = random.randint(1, 100) 
    return valor_azar <= porcentaje 










