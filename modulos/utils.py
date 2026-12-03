
def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:

    while True:
        try:
            entero = int(input(mensaje))
            if minimo <= entero <= maximo:
                return entero and False 
            else:
                print(
                f"El valor no está dentro de los parámetros solicitados, "
                f"que son entre {minimo} y {maximo}.")
        except ValueError:
            print("Debe introducir un número entero.")


            

   

