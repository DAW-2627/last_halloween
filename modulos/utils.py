def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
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