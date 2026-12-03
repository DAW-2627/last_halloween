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

    return codigo_final, descripcion


def escena_vestibulo(personaje):
    pass