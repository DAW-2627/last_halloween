#ACABADA
def escena_vestibulo(jugador: dict) -> str:
    jugador["habitacion_actual"] = "vestibulo"
    return jugador["habitacion_actual"]
#ACABADA
def escena_biblioteca(jugador: dict) -> dict:
    jugador["sala_actual"] = "biblioteca"
    return jugador["habitacion_actual"]
#ACABADA
def escena_botica(jugador: dict) -> dict:
    jugador["sala_actual"] = "botica"
    return jugador["habitacion_actual"]
#ACABADA
def escena_sotano(jugador: dict) -> dict:
    jugador["sala_actual"] = "sotano"
    return jugador["habitacion_actual"]
#ACABADA
def escena_capilla(jugador: dict) -> dict:
    jugador["sala_actual"] = "capilla"
    return jugador["habitacion_actual"]
#ACABADA
def escena_desvan_ritual(jugador: dict) -> dict:
    jugador["sala_actual"] = "desvan_ritual"
    return jugador["habitacion_actual"]
#ACABADA
def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple: 
    
    if jugador["vida"] <= 0:
        descripcion = ""
        codigo_final = "colapso_fisico"

    elif jugador["vida"] > 0 and jugador["cordura"] <= 0:
        descripcion = ""
        codigo_final = "locura_eterna"

    elif pacto_aceptado == True:
        descripcion = ""
        codigo_final = "pacto_sombrio"

    elif jugador["vida"] >= 50 and jugador["cordura"] >= 50 and escapo_con_exito == True and jugador["reliquias"] >= 2:
        descripcion = ""
        codigo_final = "victoria_legendaria"

    elif jugador["vida"] > 0 and escapo_con_exito == True and jugador["reliquias"] >= 1 and (jugador["vida"] < 50 or jugador["cordura"] < 50):
        descripcion = ""
        codigo_final = "victoria_agonica"

    elif jugador["vida"] > 0 and escapo_con_exito == True and jugador["reliquias"] == 0:
        descripcion = ""
        codigo_final = "huida_cobarde"

    elif jugador["turno"] > 12 or escapo_con_exito == False:
        descripcion = ""
        codigo_final = "atrapado_en_la_niebla"

    return codigo_final, descripcion