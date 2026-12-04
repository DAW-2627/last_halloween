"""Modulo combate.py"""

def crear_monstruo(tipo: str) -> dict:
    """
    Funcion que genera un monstruo, si el monstruo existe te devuelve un
    diccionario con informacion, si no existe devuelve por defecto uno
    """
    if tipo == "espectro":
        bestiario = {
            "nombre": "Espectro",
            "vida": 55,
            "vida_max": 55,
            "ataque_min": 8,
            "ataque_max": 16,
            "debilidad": "vela_negra",
            "probabilidad_huida": 35
        }
    elif tipo == "doctor_plaga":
        bestiario = {
            "nombre": "Doctor Plaga",
            "vida": 75,
            "vida_max": 75,
            "ataque_min": 12,
            "ataque_max": 20, 
            "debilidad": "amuleto",
            "probabilidad_huida": 20
        }
    elif tipo == "dama_del_velo":
        bestiario = {
            "nombre": "Dama del Velo",
            "vida": 95,
            "vida_max": 95,
            "ataque_min": 15,
            "ataque_max": 25,
            "debilidad": "bisturi",
            "probabilidad_huida": 10
        }
    else:
        bestiario = {
            "nombre": "cuervo_sombrio",
            "vida": 40,
            "vida_max": 40,
            "ataque_min": 6,
            "ataque_max": 12,
            "debilidad": "linterna",
            "probabilidad_huida": 50
        }
    return bestiario

def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    """
    Funcion que calcula el daño del jugador, se encarga de simular un lanzamiento de dos dados 
    con la opcion de agregar una tirada manual, revisa en el inventario si hay objetos con daño critico
    a algunos tipos de monstruos. Devuelve una tuple.
    """
    import random
    if dados_manuales == None:
        dano_base = random.randint(2, 12)
    else:
        dano_base = dados_manuales

    es_critico = False

    if monstruo["debilidad"] in jugador["inventario"]:
        dano_total = dano_base + 10
        es_critico = True
    else:
        dano_total = dano_base

    return dano_total, es_critico

def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    """
    Esta funcion tiene que generar un daño aleatorio entre el ataque minimo y el ataque maximo 
    que tiene el monstruo
    """
    import random
    if dado_manual == None:
        daño = random.randint(monstruo["ataque_min"], monstruo["ataque_max"])
    else:
        daño = dado_manual
    return daño

def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    """
    Esta funcion se encarga de resolver los turnos en cada combate, consulta al jugador que quiere
    hacer en su turno. Procesa el uso de items y el daño y la vida que se puede bajar por los turnos. 
    Devuelve diccionario actualizado dependiendo de que pase en cada turno.
    """
    resultado = {
        "huida_exitosa": False,
        "dano_monstruo_recibido": 0,
        "dano_jugador_recibido": 0,
        "cordura_cambio": 0,
        "monstruo_derrotado": False,
        "mensaje": ""
    }
    
    if accion == "huir":
        if tirada_huida is not None:
            tirada = tirada_huida
        else:
            tirada = random.randint(1, 100)
            
        if tirada <= monstruo["probabilidad_huida"]:
            resultado["huida_exitosa"] = True
            resultado["mensaje"] = "Conseguiste escapar del combate como un cobarde."
        else:
            dano_enemigo = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            jugador["vida"] -= dano_enemigo
            resultado["dano_monstruo_recibido"] = dano_enemigo
            resultado["mensaje"] = f"El intento de retirada fue un fracaso y por eso te hicieron {dano_enemigo} de daño."
            
    elif accion == "atacar":
        dano_jugador, critico = calcular_dano_jugador(jugador, monstruo, dano_jugador_manual)
        monstruo["vida"] -= dano_jugador
        resultado["dano_jugador_recibido"] = dano_jugador
        
        if monstruo["vida"] <= 0:
            monstruo["vida"] = 0
            resultado["monstruo_derrotado"] = True
            if critico:
                resultado["mensaje"] = f"Haz hecho un ataque crítico: {dano_jugador} y has derrotado al enemigo!!!"
            else:
                resultado["mensaje"] = f"Haz hecho un ataque:{dano_jugador} y has derrotado al enemigo!!!"
        else:
            dano_enemigo = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            jugador["vida"] -= dano_enemigo
            resultado["dano_monstruo_recibido"] = dano_enemigo
            resultado["mensaje"] = f"Ataque: {dano_jugador} y el monstruo contraataca con: {dano_enemigo}"
            
    elif accion == "calmarse":
        jugador["cordura"] = jugador.get("cordura", 0) + 15
        resultado["cordura_cambio"] = 15
        dano_enemigo = calcular_dano_monstruo(monstruo, dano_monstruo_manual) // 2
        jugador["vida"] -= dano_enemigo
        resultado["dano_monstruo_recibido"] = dano_enemigo
        resultado["mensaje"] = f"Recuperas 15 de cordura y reduces el golpe enemigo: {dano_enemigo}."
        
    elif accion == "usar_item":
        item_limpio = objeto.strip().lower()
        existe = False

        if item_limpio in jugador["inventario"]:
            if item_limpio == "botiquin":
                jugador["vida"] += 35
                jugador["inventario"].remove(item_limpio)
                existe = True
                mensaje_item = "Has usado un botiquín y has obtenido 35 de vida."
                
            elif item_limpio == "amuleto":
                jugador["cordura"] += 30
                resultado["cordura_cambio"] = 30
                jugador["inventario"].remove(item_limpio)
                existe = True
                mensaje_item = "Has usado un amuleto y has obtenido 30 de cordura."
                
            elif item_limpio == "vela_negra":
                jugador["cordura"] += 20
                jugador["vida"] += 15
                resultado["cordura_cambio"] = 20
                jugador["inventario"].remove(item_limpio)
                existe = True
                mensaje_item = "Has usado una vela negra y has obtenido 20 de cordura y 15 de vida."
                
            elif item_limpio == "tonico":
                jugador["vida"] += 20
                jugador["cordura"] += 15
                resultado["cordura_cambio"] = 15
                jugador["inventario"].remove(item_limpio)
                existe = True
                mensaje_item = "Has usado el tónico y has obtenido 20 de vida y 15 de cordura."
                
            else:
                mensaje_item = f"El objeto: {objeto} no es consumible."
        else:
            mensaje_item = f"No tienes: {objeto} en tu inventario."

        dano_enemigo = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
        jugador["vida"] -= dano_enemigo
        resultado["dano_monstruo_recibido"] = dano_enemigo
        
        if existe:
            resultado["mensaje"] = f"{mensaje_item} pero el monstruo aprovecha para atacarte con: {dano_enemigo} de daño."
        else:
            resultado["mensaje"] = f"{mensaje_item} pierdes el turno y el monstruo aprovecha para atacarte con: {dano_enemigo} de daño."
            
    return resultado
