from modulos import puzles
from modulos import utils
'''
determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple
Evalúa el desenlace y retorna (codigo_final, descripcion) según prioridad:
    "colapso_fisico": Si jugador["vida"] <= 0.
    "locura_eterna": Si jugador["vida"] > 0 pero jugador["cordura"] <= 0.
    "pacto_sombrio": Si pacto_aceptado es True.
    "victoria_legendaria": Vivo, escapo_con_exito == True, reliquias >= 2, y tanto vida como cordura son ≥ 50.
    "victoria_agonica": Vivo, escapó con al menos 1 reliquia, pero vida o cordura < 50.
    "huida_cobarde": Vivo, escapó sin ninguna reliquia (reliquias == 0).
    "atrapado_en_la_niebla": Si turno > 12 o no logró escapar.
'''
def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    if jugador["vida"] <= 0:
        codigo_final = "colapso_fisico" 
        descripcion = "Estas debil fisicamente perdiste"
    elif jugador["vida"] > 0 and jugador["cordura"] <= 0:
        codigo_final = "locura_eterna"
        descripcion = "Te volviste loco"
    elif pacto_aceptado == True:
        codigo_final = "pacto_sombrio"
        descripcion = "Aceptaste el pacto con el diablo."
    elif escapo_con_exito == True and jugador["reliquias"] >= 2 and jugador["vida"] >= 50 and jugador["cordura"] >= 50:
        codigo_final = "victoria_legendaria"
        descripcion = "Escapaste con algunas reliquias en buen estado fisico y tu mente sana"
    elif escapo_con_exito == True and jugador["reliquias"] >= 1 and (jugador["vida"] < 50 or jugador["cordura"] < 50):
        codigo_final = "victoria_agonica"
        descripcion = "Escapaste con al menos una reliquia, pero mal fisicamente o mentalmente"
    elif escapo_con_exito == True and jugador["reliquias"] == 0:
        codigo_final = "huida_cobarde"
        descripcion = "Huiste como un cobarde sin ninguna reliquia"
    else:
        codigo_final = "atrapado_en_la_niebla"
        descripcion = "Te quedaste atrapado en la niebla!!!!!"
    return codigo_final, descripcion


def escena_vestibulo(jugador):
    """
    Funcion que te dara a elegir entre si ir a biblioteca o capilla
    """
    print("Bienvenido, te encuentras en el vestibulo la aventura esta por comenzar")
    jugador["turno"] += 1
    print(f"1. Biblioteca \n" 
           "2. Capilla \n"
           "3. Sotano \n"
           "4. Huir")

    try:  
        eleccion = int(input("Sal y explora, hacia dónde quieres ir --> "))
        
        if eleccion == 1:
            direccion = "biblioteca"
        elif eleccion == 2:
            direccion = "capilla"
        elif eleccion == 3:
            direccion = "sotano"
        elif eleccion == 4:
            direccion = "Has salido de la mansion"
        else:
            print("Tu opcion esta fuera del rango por eso sigues en el vestibulo")
            direccion = "vestibulo"
                   
    except ValueError:
        print("Debes ingresar un numero entero")
        direccion = "vestibulo"
    return direccion

def escena_biblioteca(jugador):
    """
    Funcion que te dara a elegir entre si ir al desvan. botica, a la habitacion anterior o huir.
    """
    print("Haz llegado hasta la biblioteca, y chocaste con un libro magico \n"
          "para salir tendras que responder a esta adivinanza\n"
          "Que es verde por fuera y rojo por dentro?")
    print("Lo conseguisteeee")
    jugador["turno"] += 1
    print(f"1. Volver al vestibulo\n"
           "2. Botica \n"
           "3. Huir")    
    try:
        eleccion = int(input("Estss en la biblioteca, hacia dónde quieres ir? --> "))
        
        if eleccion == 1:
            direccion = "vestibulo"
        elif eleccion == 2:
            direccion = "botica"
        elif eleccion == 3:
            direccion = "Has salido de la mansion"
        else:
            print("Tu opcion esta fuera del rango por eso sigues en la biblioteca")
            direccion = "biblioteca"
            
    except ValueError:
        print("Debes ingresar un numero entero")
        direccion = "biblioteca"
        
    return direccion


def escena_botica(jugador):
    """
    Funcion que te dara a elegir entre si huir o volver a la habitacion anterior.
    """

    jugador["turno"] += 1
    print(f"1. Volver a la Biblioteca\n"
           "2. Huir")    
    try:
        eleccion = int(input("Estas en la botica, hacia dónde quieres ir? --> "))
        
        if eleccion == 1:
            direccion = "biblioteca"
        elif eleccion == 2:
            direccion = "Has salido de la mansion"
        else:
            print("Tu opcion esta fuera del rango por eso sigues en la biblioteca")
            direccion = "botica"
            
    except ValueError:
        print("Debes ingresar un numero entero")
        direccion = "botica"
        
    return direccion

def escena_capilla(jugador):
    """
    Funcion que te dara a elegir entre ir al desban, volver a la habitacion anterior o huir.
    """

    jugador["turno"] += 1
    print(f"1. Desvan de los rituales \n"
           "2. Volver al vestibulo \n" 
           "3. Huir")    
    try:
        eleccion = int(input("Estas en la capilla, hacia dónde quieres ir? --> "))
        
        if eleccion == 1:
            direccion = "desvan_ritual"
        elif eleccion == 2:
            direccion = "vestibulo"
        elif eleccion == 3:
            direccion = "Has salido de la mansion"
        else:
            print("Tu opcion esta fuera del rango por eso sigues en la capilla")
            direccion = "capilla"
            
    except ValueError:
        print("Debes ingresar un numero entero")
        direccion = "capilla"
        
    return direccion

def escena_sotano(jugador):
    """
    Funcion que te dara a elegir entre ir huir o volver a la habitacion anterior.
    """

    jugador["turno"] += 1
    print(f"1. Volver al vestibulo \n" 
           "2. Huir")    
    try:
        eleccion = int(input("Estas en el sotano, hacia dónde quieres ir? --> "))
        
        if eleccion == 1:
            direccion = "vestibulo"
        elif eleccion == 2:
            direccion = "Has salido de la mansion"
        else:
            print("Tu opcion esta fuera del rango por eso sigues en la sotano")
            direccion = "sotano"
            
    except ValueError:
        print("Debes ingresar un numero entero")
        direccion = "sotano"
        
    return direccion


def escena_desvan_ritual(jugador):
    """
    Funcion que te dara a elegir entre ir huir o volver a la habitacion anterior.
    """

    jugador["turno"] += 1
    print(f"1. Volver a la capilla \n" 
           "2. Huir")    
    try:
        eleccion = int(input("Estas en el Desvan de rituales, hacia dónde quieres ir? --> "))
        
        if eleccion == 1:
            direccion = "capilla"
        elif eleccion == 2:
            direccion = "Has salido de la mansion"
        else:
            print("Tu opcion esta fuera del rango por eso sigues en el Desvan de rituales")
            direccion = "desvan_ritual"
            
    except ValueError:
        print("Debes ingresar un numero entero")
        direccion = "desvan_ritual"
        
    return direccion