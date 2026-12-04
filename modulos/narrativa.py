from modulos.utils import leer_entero


def escena_vestibulo(personaje: dict) -> str:
    """
    Gestiona la escena del vestíbulo.
    """

    destino = "biblioteca"
    print("\nEstás en el vestíbulo de la mansión.")
    opcion = leer_entero("1. Ir a la biblioteca | 2. Ir a la botica", 1, 2)

    if opcion == 1:
        destino = "biblioteca"
    else:
        destino = "botica"

    personaje["turno"] = personaje["turno"] + 1
    return destino



def escena_biblioteca(personaje: dict) -> str:
    """
    Gestiona la escena de la biblioteca.
    """

    destino = "capilla"
    print("\nEstás en la biblioteca.")
    opcion = leer_entero("1. Coger reliquia e ir a la capilla | 2. Volver al vestíbulo", 1, 2)

    if opcion == 1:
        personaje["reliquias"] = personaje["reliquias"] + 1
        print("Has conseguido una reliquia.")
        destino = "capilla"
    else:
        destino = "vestibulo"

    personaje["turno"] = personaje["turno"] + 1
    return destino



def escena_botica(personaje: dict) -> str:
    """
    Gestiona la escena de la botica.
    """

    destino = "sotano"
    print("\nEstás en la botica.")
    opcion = leer_entero("1. Bajar al sótano | 2. Volver al vestíbulo", 1, 2)

    if opcion == 1:
        destino = "sotano"
    else:
        destino = "vestibulo"

    personaje["turno"] = personaje["turno"] + 1
    return destino



def escena_sotano(personaje: dict) -> str:
    """
    Gestiona la escena del sótano.
    """

    destino = "desvan_ritual"
    print("\nEstás en el sótano.")
    opcion = leer_entero("1. Coger reliquia del suelo y subir al desván | 2. Volver a la botica", 1, 2)

    if opcion == 1:
        personaje["reliquias"] = personaje["reliquias"] + 1
        print("Has conseguido una reliquia.")
        destino = "desvan_ritual"
    else:
        destino = "botica"

    personaje["turno"] = personaje["turno"] + 1
    return destino



def escena_capilla(personaje: dict) -> str:
    """
    Gestiona la escena de la capilla.
    """

    destino = "desvan_ritual"
    print("\nEstás en la capilla.")
    opcion = leer_entero("1. Subir al desván | 2. Volver a la biblioteca", 1, 2)

    if opcion == 1:
        destino = "desvan_ritual"
    else:
        destino = "biblioteca"

    personaje["turno"] = personaje["turno"] + 1
    return destino



def escena_desvan_ritual(personaje: dict) -> str:
    """
    Gestiona la escena final del desván ritual.
    """
    
    destino = "victoria"
    print("\nEstás en el desván del ritual. Tienes la salida delante.")
    opcion = leer_entero("1. Escapar de la mansión | 2. Aceptar el pacto oscuro | 3. Volver al vestíbulo", 1, 3)

    if opcion == 1:
        destino = "victoria"
    elif opcion == 2:
        destino = "pacto"
    else:
        destino = "vestibulo"

    personaje["turno"] = personaje["turno"] + 1
    return destino





def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    """
    Esta funcion sirve para determinar cual sera el mensaje final del juego, segun las estadísticas 
    del diccionario del jugador.
    """

    resultado = ("", "")

    if jugador["vida"] <= 0:
        resultado = ("colapso_fisico", "Tus heridas son mortales y pierdes la vida en la mansión.")
    elif jugador["vida"] > 0 and jugador["cordura"] <= 0:
        resultado = ("locura_eterna", "Logras escapar de la mansión, pero no vuelves a ser el mismo.")
    elif pacto_aceptado == True:
        resultado = ("pacto_sombrio", "Pactas con el cuervo y te conviertes en el dueño de la mansión.")
    elif jugador["vida"] >= 50 and jugador["cordura"] >= 50 and escapo_con_exito == True and jugador["reliquias"] >= 2:
        resultado = ("victoria_legendaria", "Logras escapar heroicamente con las reliquias.")
    elif escapo_con_exito == True and jugador["reliquias"] >= 1:
        resultado = ("victoria_agonica", "Consigues escapar con una reliquia al menos, pero con secuelas permanentes.")
    elif escapo_con_exito == True and jugador["reliquias"] == 0:
        resultado = ("huida_cobarde", "Huyes de la mansión, pero con las manos vacías.")
    else:
        resultado = ("atrapado_en_la_niebla", "Te quedas encerrado en la mansión para siempre.")
    return resultado