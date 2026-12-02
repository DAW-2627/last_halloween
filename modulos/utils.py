#Imputs, Outputs, Excepciones y Azar. 

#Solicita un número entero mostrando el rango permitido. 
"""
def leer_entero(): 
    numero = int(input("Introduce un número entre el 1 y el 6: "))
    
    while numero < 1 or numero > 6:
        try:
            numero = int(numero)
        except ValueError:
            print("Eso no es un número entre el 1 y el 6!")
    print("Selección correcta")
"""






def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    seleccion = 0
    while seleccion == 0:
        entrada = input(f"{mensaje} {minimo} {maximo}: ")
        
        try:
            #Comprobar que no hay espacios.
            if " " in entrada:
                raise ValueError("No se permiten espacios en blanco.")
            
            #Guardar el valor en una variable como entero.
            numero = int(entrada)
            
            #Comprobar que está en el rango.
            if numero < minimo or numero > maximo:
                raise ValueError(f"El número debe estar entre {minimo} y {maximo}.")
            
            seleccion = 1
            return numero
            
            
        except ValueError:
            print(f"Entrada no válida.")





