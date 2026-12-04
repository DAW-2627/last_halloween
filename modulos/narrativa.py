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
    jugador["turno"] += 1
    print(f"1. Biblioteca \n" 
           "2. Sotano \n"
            "3. Botica \n"
            "4.Desvan de rituales \n"
            "5.Capilla")    
    eleccion = int(input("Estás en el vestíbulo. Hacia dónde quieres ir?"))

    
    if eleccion == 1:
        direccion = "biblioteca"
    elif eleccion == 2:
        direccion = "sotano"
    elif eleccion == 3:
        direccion = "botica"
    elif eleccion == 4:
        direccion = "desvan_ritual"
    elif eleccion == 5:
        direccion = "botica"
    else:
        direccion = "vestibulo"
    
    return direccion

def escena_biblioteca(jugador):
    jugador["turno"] += 1
    
    print("Estás la Biblioteca. Hacia dónde quieres ir?")
    eleccion = input("Botica / Vestibulo")
    
    if eleccion == "biblioteca":
        direccion = eleccion
    elif eleccion == "sotano":
        direccion = eleccion
    else:
        direccion = "vestibulo"
    
    return direccion

def escena_botica(jugador):
    jugador["turno"] = jugador["turno"] + 1
    return jugador["turno"]

def escena_sotano(jugador):
    jugador["turno"] = jugador["turno"] + 1
    return jugador["turno"]

def escena_capilla(jugador):
    jugador["turno"] = jugador["turno"] + 1
    return jugador["turno"]

def escena_desvan_ritual(jugador):
    jugador["turno"] = jugador["turno"] + 1
    return jugador["turno"]