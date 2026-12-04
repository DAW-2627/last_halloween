import random
""" Leer entero en el rango valido . capturar el value error para que no se rompa el codigo y reintentar hasta aceptar el numero"""
def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """Pido un número al usuario y no paro hasta que me da uno válido. Si escribe letras o se sale del rango, le aviso y le vuelvo a preguntar. Cuando por fin acierta, le devuelvo el número ya comprobado."""                                                            
    while True: 
        try:
            number = int(input(mensaje))
            if number >= minimo and number <= maximo:
                return number
            else:
                print(f"El numero debe estar entre {minimo} y {maximo}")
                 
        except ValueError:
            print("Introduce numero válido")

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str: 
    """ Le pido un texto al usuario y lo devuelvo limpio, sin espacios de más y en minúsculas. Si el campo es obligatorio y lo deja vacío, o si escribe algo que no está entre las opciones, le vuelvo a preguntar. Al final le devuelvo el texto aceptado."""

    while True: 
            texto = input(mensaje).strip().lower() ## Limpio espacios y convierto en minuscula 

            if not permitir_vacio and texto == "":
                print("Campo obligatorio")
            elif opciones_validas and texto not in opciones_validas:
                print("Esa opcion no es válida")   

            else:
                return texto

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    """  Lanzo los dados que me pidan y devuelvo la suma de todos. Si me pasan un valor concreto, lo devuelvo tal cual sin sortear nada""" 

    if valor_forzado is not None: 
        resultado_dados = valor_forzado
    else:
        if caras < 2:
            caras = 2
        if cantidad <= 0:
            resultado_dados =  0 
        else:
            total = 0
            for i in range(cantidad):
                total = total + random.randint(1, caras)
            resultado_dados = total
    return resultado_dados

def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    """Miro si ocurre un evento con el porcentaje que me dan y devuelvo True o False. Si es 0 o 100 por ciento lo resuelvo sin sortear."""
    
    if porcentaje <= 0: 
        resultado = False 
    if porcentaje >= 100:
        resultado = True
    else:
        if valor_azar is not None: 
            resultado = valor_azar <= porcentaje
        else: 
            numero = random.randint(1, 100)
            resultado = numero <= porcentaje
    return resultado
