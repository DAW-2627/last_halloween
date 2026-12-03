def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    """
    Determina que condiciones provocarán un tipo de final u otro en la historia del juego.
    """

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

    elif jugador["vida"] > 0 and jugador["vida"] < 50 and jugador["reliquias"] >= 1 or jugador["cordura"] and jugador["reliquias"] >= 1: 
        descripcion = "" 
        codigo_final = "victoria_agonica"

    elif jugador["vida"] > 0 and jugador["reliquias"] == 0 and escapo_con_exito == True: 
        descripcion = "" 
        codigo_final = "huida_cobarde"

    elif jugador["turno"] > 12 and escapo_con_exito == False: 
        descripcion = "" 
        codigo_final = "atrapado_en_la_niebla"

    return codigo_final, descripcion
    