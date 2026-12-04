from modulos import utils

#ACABADA
def escena_vestibulo(jugador: dict) -> str:
    '''
    Esta funcion te da a elegir ir a biblioteca o a capilla
    '''
    salas_posibles = ["biblioteca", "capilla"]
    mensaje = f"Elige la sala a la que quieres ir (escribela): \n 1.{salas_posibles[0]}                  2.{salas_posibles[1]}\n"

    print("Entras al vestibulo y ves entradas a dos habitaciones... \nCual eliges?")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada

#ACABADA
def escena_biblioteca(jugador: dict) -> str:
    '''
    Esta funcion te da a elegir ir a vestibulo o a sotano
    '''
    salas_posibles = ["vestibulo", "sotano", "botica"]
    mensaje = f"Elige la sala a la que quieres ir (escribela): \n 1.{salas_posibles[0]}                  2.{salas_posibles[1]}                  3.{salas_posibles[2]}\n"

    print("Entras a la bilioteca... \nHay dos posibles salidas a otra sala, pero rebuscando entre las estanterias ves una entrada al sotano... \nPor donde eliges ir?")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada

#ACABADA
def escena_botica(jugador: dict) -> dict:
    '''
    Esta funcion te da a elegir ir a biblioteca o a capilla
    '''
    salas_posibles = ["biblioteca", "capilla"]
    mensaje = f"Elige la sala a la que quieres ir (escribela): \n 1.{salas_posibles[0]}                  2.{salas_posibles[1]}\n"

    print("Has entrado a la botica, esta toda la sala hecha mierda...")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada


#ACABADA
def escena_sotano(jugador: dict) -> dict:
    '''
    Esta funcion te da a elegir ir a biblioteca
    '''
    salas_posibles = ["biblioteca"]
    mensaje = f"Elige la sala a la que quieres ir (escribela): \n 1.{salas_posibles[0]}\n"

    print("Llegas al sotano, hay tres palancas...")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada


#ACABADA
def escena_capilla(jugador: dict) -> dict:
    '''
    Esta funcion te da a elegir ir a botica, vestibulo o desvan_ritual 
    '''
    salas_posibles = ["vestibulo", "botica", "desvan_ritual"]
    mensaje = f"Elige la sala a la que quieres ir (escribela): \n 1.{salas_posibles[0]}                  2.{salas_posibles[1]}                  3.{salas_posibles[2]}\n"

    print("llegas a la capilla, da mal rollete... ves una entrada a un desvan.")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1

    return sala_seleccionada


#ACABADA
def escena_desvan_ritual(jugador: dict) -> dict:
    '''
    Esta funcion te da a elegir ir a capilla
    '''
    salas_posibles = ["capilla"]
    mensaje = f"Elige la sala a la que quieres ir (escribela): \n 1.{salas_posibles[0]}\n"

    print("Entras al desvan y encuentras un ritual...")
    sala_seleccionada = utils.leer_texto(mensaje, salas_posibles)
    jugador["turno"] += 1
    
    return sala_seleccionada



#ACABADA
def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple: 
    
    if jugador["vida"] <= 0:
        descripcion = ""
        codigo_final = "colapso_fisico"

    elif jugador["vida"] > 0 and jugador["cordura"] <= 0:
        descripcion = "Has muerto..."
        codigo_final = "locura_eterna"

    elif pacto_aceptado == True:
        descripcion = "Has aceptado el pacto..."
        codigo_final = "pacto_sombrio"

    elif jugador["vida"] >= 50 and jugador["cordura"] >= 50 and escapo_con_exito == True and jugador["reliquias"] >= 2:
        descripcion = "Has escapado sano y salvo!"
        codigo_final = "victoria_legendaria"

    elif jugador["vida"] > 0 and escapo_con_exito == True and jugador["reliquias"] >= 1 and (jugador["vida"] < 50 or jugador["cordura"] < 50):
        descripcion = "Has escapado por los pelos..."
        codigo_final = "victoria_agonica"

    elif jugador["vida"] > 0 and escapo_con_exito == True and jugador["reliquias"] == 0:
        descripcion = "Has conseguido huir pero no has logrado nada..."
        codigo_final = "huida_cobarde"

    elif jugador["turno"] > 12 or escapo_con_exito == False:
        descripcion = "Estas atrapado para siempre..."
        codigo_final = "atrapado_en_la_niebla"

    return codigo_final, descripcion