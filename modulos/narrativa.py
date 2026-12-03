# Estancias y Finales
'''
El grafo de exploracion con las 6 estacias requeridas 
'''
estancias = [
    "vestibulo",
    "biblioteca",
    "botica",
    "sotano",
    "capilla",
    "desvan_ritual"
]

def escena_vestibulo(jugador: dict) -> str:
    jugador["turno"] = jugador.get("turno", 1) + 1
    estancia = "biblioteca"
    return estancia

def escena_biblioteca(jugador: dict) -> str:
    jugador["turno"] = jugador.get("turno", 1) + 1
    estancia = "botica"
    return estancia

def escena_botica(jugador: dict) -> str:
    jugador["turno"] = jugador.get("turno", 1) + 1
    estancia = "sotano"
    return estancia

def escena_sotano(jugador: dict) -> str:
    jugador["turno"] = jugador.get("turno", 1) + 1
    estancia = "capilla"
    return estancia

def escena_capilla(jugador: dict) -> str:
    jugador["turno"] = jugador.get("turno", 1) + 1
    estancia = "desvan_ritual"
    return estancia

def escena_desvan_ritual(jugador: dict) -> str:
    jugador["turno"] = jugador.get("turno", 1) + 1
    estancia = "vestibulo"
    return estancia

def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    '''
    Tiene que evaluar el desenlace y devolver (codigo_final, descripcion) segun la prioridad:
    colpaso_fisico, locura_eterna, pacto_sombrio, victoria_legendaria, victoria_agonica, huida_cobarde, atrapado_en_la_niebla.
    '''
    vida = jugador.get("vida", 0)
    cordura = jugador.get("cordura", 0)
    reliquias = jugador.get("reliquias", 0)

    #1. colapso fisico
    if vida <= 0:
        final = ("colapso_fisico", "Terminaste teniendo un colapso fisico.")
    elif cordura <= 0:
        final = ("locura_eterna", "Te volviste demasiado loco...")
    elif pacto_aceptado:
        final = ("pacto_sombrio", "Has sellado un pacto oscuro...solo por tu supervivencia.")
    elif turno > 12:
        final = ("atrapado_en_la_niebla", "Te termino comiendo la niebla....  ")   
    elif escapo_con_exito:
        if escapo_con_exito and reliquias >= 2 and vida >= 50 and cordura >= 50:
            final = ("victoria_legendaria", "Has escapado con religuias y sin volverte chalao.")
        elif escapo_con_exito and reliquias >= 1 and (vida < 50 or cordura < 50):
            final = ("victoria_agonica", "Has podido salir con al menos 1 reliquia..pero tu vida y tu cordura es para mirarsela..")
        else:
            final = ("huida_cobarde", "Escapaste con vida pero sin nada..gallina.")
    else:
        final = ("atrapado_en_la_niebla", "Te termino comiendo la niebla..")
    return final