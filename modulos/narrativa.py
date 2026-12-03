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

def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    '''
    Tiene que evaluar el desenlace y devolver (codigo_final, descripcion) segun la prioridad:
    colpaso_fisico, locura_eterna, pacto_sombrio, victoria_legendaria, victoria_agonica, huida_cobarde, atrapado_en_la_niebla.
    '''
    vida = jugador.get("vida", 0)
    cordura = jugador.get("cordura", 0)
    reliquias = jugador.get("reliquias", 0)
    turno = jugador.get("turno", 0)

    #1. colapso fisico
    if vida <= 0:
        return ("colapso_fisico")
    elif cordura <= 0:
        return ("locura_eterna")
    elif pacto_aceptado:
        return ("pacto_sombrio")
    elif escapo_con_exito and reliquias >= 2 and vida >= 50 and cordura >= 50:
        return ("victoria_legendaria")
    elif escapo_con_exito and reliquias >= 1 and (vida < 50 or cordura < 50):
        return ("victoria_agonica")