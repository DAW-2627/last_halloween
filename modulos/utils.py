import random
""" Leer entero en el rango valido . capturar el value error para que no se rompa el codigo y reintentar hasta aceptar el numero"""
def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:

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
    """ Leer un input , limpiar espacios y convertir en minuscula y validar la opcion"""

    while True: 
            texto = input(mensaje).strip().lower() ## Limpio espacios y convierto en minuscula 

            if not permitir_vacio and texto == "":
                print("Campo obligatorio")
            elif opciones_validas and texto not in opciones_validas:
                print("Esa opcion no es válida")   

            else:
                return texto

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    """ Simula el lanzamiento de dados devolviendo la suma total """ 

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
    """Determinar si un evento con provabilidad porcentaje(0 a 100) ocurre"""
    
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