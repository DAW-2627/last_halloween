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