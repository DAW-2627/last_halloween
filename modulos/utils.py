def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """Pide un número entero mediante un mensaje, comprueba que esté dentro de los límites permitidos y devuelve el número válido."""
    while True:
        numero_ingresado = input(f" {mensaje} , {minimo}  y {maximo} ")
        try: 
            numero_ingresado = int(numero_ingresado)
            if (numero_ingresado >= minimo) and (numero_ingresado <= maximo):
                return numero_ingresado
            else:
                print("No se ingreso un numero entero dentro de los limites")
        except ValueError: 
            print("No se ingreso un numero entero")

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:   
    """Pide un texto, elimina los espacios externos, lo convierte a minúsculas y comprueba que sea válido."""
    while True:
        texto_ingresado = input(mensaje)
        texto_ingresado = texto_ingresado.lower().strip()
        if (permitir_vacio == False) and (len(texto_ingresado) == 0 ):
            print("Debe ingresar un texto no vacío")
        elif (opciones_validas != None):
            encontrado = False
            for i in opciones_validas:
                if (i == texto_ingresado):
                    encontrado = True
            if (encontrado == True):
                return texto_ingresado
            else:
                print("Ingrese un texto valido")   
        else:
            return texto_ingresado