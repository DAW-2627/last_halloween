from modulos import utils

def escena_vestibulo(jugador: dict) -> str:
    """
    Entra en la escena y presenta las consiguientes opciones de desplazamiento.
    """

    salas_posibles = ["bibloteca", "capilla", "sotano"]
    mensaje = f"Elige la siguiente sala: \n 1.{salas_posibles[0]}   2.{salas_posibles[1]}    3.{salas_posibles[2]}\n"

    print(f"Estás en el vestibulo.")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada


def escena_biblioteca(jugador:dict) -> str:
    """
    Entra en la escena y presenta las consiguientes opciones de desplazamiento.
    """
    
    salas_posibles = ["vestibulo", "capilla", "desvan"]
    mensaje = f"Elige la siguiente sala: \n 1.{salas_posibles[0]}   2.{salas_posibles[1]}    3.{salas_posibles[2]}\n"

    print(f"Estás en la biblioteca.")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada


def escena_botica(jugador:dict) -> str:
    """
    Entra en la escena y presenta las consiguientes opciones de desplazamiento.
    """

    salas_posibles = ["sotano"]
    mensaje = f"Elige la siguiente sala: \n 1.{salas_posibles[0]}\n"

    print(f"Estás en la botica.")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada

def escena_sotano(jugador:dict) -> str:
    """
    Entra en la escena y presenta las consiguientes opciones de desplazamiento.
    """

    salas_posibles = ["vestibulo", "botica"]
    mensaje = f"Elige la siguiente sala: \n 1.{salas_posibles[0]}   2.{salas_posibles[1]}\n"

    print(f"Estás en el sotano.")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada

def escena_capilla(jugador:dict) -> str:
    """
    Entra en la escena y presenta las consiguientes opciones de desplazamiento.
    """

    salas_posibles = ["vestibulo", "biblioteca"]
    mensaje = f"Elige la siguiente sala: \n 1.{salas_posibles[0]}   2.{salas_posibles[1]}\n"

    print(f"Estás en la capilla.")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada

def escena_desvan_ritual(jugador:dict) -> str:
    """
    Entra en la escena y presenta las consiguientes opciones de desplazamiento.
    """

    salas_posibles = ["biblioteca"]
    mensaje = f"Elige la siguiente sala: \n 1.{salas_posibles[0]}\n"

    print(f"Estás en el desvan")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada

def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    """
    Determina que condiciones provocarán un tipo de final u otro en la historia del juego.
    """
    descripcion = ""
    codigo_final = ""


    if jugador["vida"] <= 0: 
        descripcion = "Has muerto..."
        codigo_final = "colapso_fisico"

    elif jugador["vida"] > 0 and jugador["cordura"] <= 0: 
        descripcion = "Ya no puedes distinguir la realidad..."
        codigo_final = "locura_eterna"

    elif pacto_aceptado == True: 
        descripcion = "Tu alma ahora pertenece al mal..."
        codigo_final = "pacto_sombrio"

    elif jugador["vida"] >= 50 and jugador["cordura"] >= 50 and escapo_con_exito == True and jugador["reliquias"] >= 2: 
        descripcion = "¡¡Has escapado con éxito y con las manos llenas!!"
        codigo_final = "victoria_legendaria"

    elif jugador["vida"] > 0 and jugador["vida"] < 50 and jugador["reliquias"] >= 1 or jugador["vida"] > 0 and jugador["cordura"] < 50 and jugador["reliquias"] >= 1: 
        descripcion = "¡Has escapado medio vivo y con un bonito recuerdo!" 
        codigo_final = "victoria_agonica"

    elif jugador["vida"] > 0 and jugador["cordura"] > 0 and jugador["reliquias"] == 0 and escapo_con_exito == True: 
        descripcion = "Has escapado, pero no sin consecuencias..." 
        codigo_final = "huida_cobarde"

    elif jugador["turno"] > 12 or escapo_con_exito == False: 
        descripcion = "Ahora eres uno de nosotros..." 
        codigo_final = "atrapado_en_la_niebla"

    return codigo_final, descripcion
    