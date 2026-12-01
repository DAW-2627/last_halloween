'''
leer_entero(mensaje: str, minimo: int, maximo: int) -> int
Solicita un número entero mostrando el rango permitido. Captura ValueError mediante try-except si la entrada contiene caracteres no numéricos o 
espacios vacíos. Insiste en bucle hasta que el usuario introduzca un entero dentro de [minimo, maximo].
'''

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    while True:
        try:
            numero = int(input(f"{mensaje} entre {minimo} y {maximo}: "))
            if numero < minimo or numero > maximo:
                print(f"Esta mal, ya que el numero debe estar entre {minimo} y {maximo}.")
            else:
                return numero
        except ValueError:
            print("Error de formato. Introduce un numero entero")

'''
leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str
Lee una cadena limpiando espacios externos (.strip()) y pasándola a minúsculas (.lower())
Si permitir_vacio es False, repite la petición si la cadena queda vacía.
Si se proporciona opciones_validas (ej: ["norte", "sur"]), verifica que pertenezca a la lista.
'''
def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    
    texto = input(mensaje)
    texto = texto.strip().lower()

    return texto