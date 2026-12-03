import random
""" 
Solicita un número entero mostrando el rango permitido.  
Captura `ValueError` mediante `try-except` 
si la entrada contiene caracteres no numéricos o espacios vacíos.
Insiste en bucle hasta que el usuario introduzca un entero dentro de `[minimo, maximo]`.
"""
def leer_entero(mensaje: str,  minimo: int, maximo: int) -> int:
    """
    esta funcion lee y guarda un entero y si el entero no esta en el rango del minimo y maximo se repite el mensaje
    tambien captura un error si el usuario ingresa una letra o espacios para que el programa no finalice
    """  

    while True:
        num= input(f"{mensaje} (el minimo es: {minimo} y el maximo es: {maximo})")
        try:
            numero= int(num)
            if numero > maximo or numero < minimo:     
                print ("tu numero no es valido" )
            else:
                return numero
        except ValueError:
            print(" debes introducir solo numeros, sin letras ni espacios vacios ")

"""+-
Lee una cadena limpiando espacios externos (`.strip()`) y pasándola a minúsculas (`.lower()`). 
Si `permitir_vacio` es `False`, repite la petición si la cadena queda vacía. 
Si se proporciona `opciones_validas` (ej: `["norte", "sur"]`), verifica que pertenezca a la lista.
"""
def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    while True:
        cadena=input(mensaje)
        cadena_limpia= cadena.strip().lower()

        if  permitir_vacio== False and cadena_limpia== "":
            print("error, vuelve a intentarlo")
        elif opciones_validas != None and cadena_limpia not in opciones_validas:
            print("error vuelve a intentarlo ")
        else:
            return cadena_limpia

"""
Simula el lanzamiento de dados devolviendo la suma total.  
Si `valor_forzado` no es `None`, devuelve directamente dicho valor (facilita pruebas deterministas).  
Si `caras < 2`, asegura al menos 2 caras. Si `cantidad <= 0`, devuelve 0.
"""
def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:

    if valor_forzado != None :   
        return valor_forzado
    if cantidad <= 0:
        return 0

    if caras < 2:
        caras = 2

    contador= 0
    cazar= random.randint
    for n in range(cantidad):
        contador += cazar(1,caras) 
    return contador

"""  
Determina si un evento con probabilidad `porcentaje` (0 a 100) ocurre.  
Si `porcentaje <= 0` retorna `False`; si `porcentaje >= 100` retorna `True`.  
Si `valor_azar` no es `None`, se utiliza dicho entero (entre 1 y 100) 
en lugar de llamar a `random.randint(1, 100)`. Retorna `True` si `valor_azar <= porcentaje`.
"""
def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    
    if porcentaje <= 0:
        return False
    elif porcentaje >= 100 :
        return True
    
    if valor_azar == None:
        valor_azar = random.randint(1,100)

    if valor_azar <= porcentaje:
        return True
    else:
        return False
    
if __name__=="__main__":
    """PRUEBA DE LA FUNCION 1
     prueba=leer_entero("ingresa un numero entero", 1,9)
     print(f"tu numero es verdadero, {prueba}")
    """
    """PRUEBA DE LA FUNCION 2 
    prueba=leer_texto ("ingresa el texto")
    print (f"tu texto limpio es,{prueba}")
    prueba2=leer_texto ("direccion norte/ sur ", opciones_validas=["norte", "sur"])
    print (f"tu direccion es,{prueba2}")
    prueba3=leer_texto("3. Comentario opcional para ver si funciona el permiter dejarlo vacio ", permitir_vacio=True)
    print(f" {prueba3}")
    """
    """PRUEBA DE LA FUNCION 3
    print(f"tiras 1 dado de 6 caras y la cara es {tirar_dados()}")
    print(f"tiras 4 dados de 6 caras y la suma es  {tirar_dados(caras=6, cantidad=4)}")
    print(f"el valor forzado es (10): {tirar_dados(valor_forzado=10)}")
    print(f"no tiramos nada: {tirar_dados(cantidad=0)}")
    print(f" tiramos caras que es igual o mayor de 2 y timaros 3 veces: {tirar_dados(caras=1, cantidad=3)}")
    """

    """ PRUEBA DE LA FUNCION 4
    print(f"Probabilidad de 0 : {comprobar_probabilidad(0)}")
    print(f"Probabilidad de 100: {comprobar_probabilidad(100)}")
    print(f"probabilidad de 40 con valor azar de 25: {comprobar_probabilidad(40, valor_azar=25)}")
    print(f"probabilida de 40 con valorazarde 60: {comprobar_probabilidad(40, valor_azar=60)}")
    print(f"probabilidad de 50 con aleatorio real: {comprobar_probabilidad(50)}")
    """