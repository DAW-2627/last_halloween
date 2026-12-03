import random 

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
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
    pass

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int: 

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

    
    




