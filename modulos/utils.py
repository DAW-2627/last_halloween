"""Contiene funciones para validar datos ingresados por el usuario, tirar dados y comprobar probabilidades."""
import random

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

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    """Simula la tirada de una cantidad de dados con las caras indicadas y devuelve la suma de los resultados o un valor forzado."""
    total = 0
    if (valor_forzado != None):
        total = valor_forzado
    elif(cantidad <= 0):
        total = 0
    else:
        if(caras < 2):
            caras = 2        
        contador = 0
        while (contador < cantidad): 
            numero = random.randint(1, caras)
            total = total + numero
            contador = contador + 1
    return total

def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    """Comprueba si se cumple una probabilidad utilizando un porcentaje y un valor aleatorio o indicado, devolviendo True o False."""
    if (porcentaje <= 0):
        resultado = False
    elif (porcentaje >= 100):
        resultado = True
    else:
        if (valor_azar == None):
            valor_azar = random.randint(1,100)
        if (valor_azar <= porcentaje):
            resultado = True
        else:
            resultado = False
    return resultado
