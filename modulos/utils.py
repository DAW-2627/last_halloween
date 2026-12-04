def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    while True:
        try:
            valor = int(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            else:
                print(f"Error: el valor debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: debe ingresar un número entero.")

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    while True:
        texto = input(mensaje).strip().lower()
        if not permitir_vacio and not texto:
            print("Error: no se permite un valor vacío.")
            continue
        if opciones_validas is not None and texto not in opciones_validas:
            print(f"Error: el valor debe ser uno de los siguientes: {', '.join(opciones_validas)}.")
            continue
        return texto

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    resultado = 0
    if valor_forzado is not None:
        resultado = valor_forzado
    else:
        from random import randint
        resultado = sum(randint(1, caras) for _ in range(cantidad))
    return resultado

def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    resultado = False
    if porcentaje <= 0:
        resultado = False
    if porcentaje >= 100:
        resultado = True
    if valor_azar is None:
        from random import randint
        valor_azar = randint(1, 100)
        resultado = valor_azar <= porcentaje
    else:
        resultado = valor_azar <= porcentaje
    return resultado
