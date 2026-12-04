import random

def crear_monstruo(tipo: str) -> dict: 
    """
    Creación de los diccionarios de monstruos y asignación de sus atributos". 
    """

    monstruo = {
        "tipo": str,
        "vida": int,
        "ataque": int,
        "debilidad": str,
        "huida": float,
    }

    if tipo == "cuervo_sombrio":
        monstruo["tipo"] = tipo 
        monstruo["vida"] = 40
        monstruo["ataque"] = (6,12)
        monstruo["debilidad"] = "linterna"
        monstruo["huida"] = 0.50

    elif tipo == "espectro":
        monstruo["tipo"] = tipo 
        monstruo["vida"] = 55
        monstruo["ataque"] = (8,16)
        monstruo["debilidad"] = "vela_negra"
        monstruo["huida"] = 0.35

    elif tipo == "doctor_plaga":
        monstruo["tipo"] = tipo 
        monstruo["vida"] = 75
        monstruo["ataque"] = (12,20)
        monstruo["debilidad"] = "amuleto"
        monstruo["huida"] = 0.20

    elif tipo == "dama_del_velo":
        monstruo["tipo"] = tipo 
        monstruo["vida"] = 95
        monstruo["ataque"] = (15,25)
        monstruo["debilidad"] = "bisturi"
        monstruo["huida"] = 0.10

    else:
        monstruo["tipo"] = "cuervo_sombrio"
        monstruo["vida"] = 40
        monstruo["ataque"] = (6,12)
        monstruo["debilidad"] = "linterna"
        monstruo["huida"] = 0.50

    return monstruo 

def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    """
    Formula para calcular el daño que efectua el jugador al monstruo.
    """

    dano_base = random.randint(2, 12)
    dano_critico = 0
    es_critco = False

    if dados_manuales is not None:
        dano_base = dados_manuales 

    if monstruo["debilidad"] in jugador["inventario"]: 
        dano_critico += 10
        es_critco = True

    dano_total = dano_base + dano_critico

    return dano_total, es_critco


def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    """
    Formula para calcular el daño que el monstruo hace al jugador.
    """

    ataque_min, ataque_max = monstruo["ataque"]

    if dado_manual is not None: 
        return dado_manual

    return random.randint(ataque_min, ataque_max)


def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    """
    Crea diferentes comandos a realizar por el jugador durante su turno, y devuelve sus efectos.
    """
    resolver_turno = {
        "huida_exitosa": False,
        "dano_monstruo_recibido": 0,
        "dano_jugador_recibido": 0, 
        "cordura_cambio": 0, 
        "monstruo_derrotado": False, 
        "mensaje": "", 
    }

    if dano_jugador_manual is not None:
        dano_jugador = dano_jugador_manual

    if dano_monstruo_manual is not None:
        dano_monstruo = dano_monstruo_manual

    if accion == "huir":
        if tirada_huida > monstruo["huida"]:
            resolver_turno["huida_exitosa"] = True
        else:
            resolver_turno["huida_exitosa"] = False 
            resolver_turno["dano_monstruo_recibido"] = dano_monstruo
            jugador["vida"] -= dano_monstruo

    elif accion == "atacar": 
        resolver_turno["dano_jugador_recibido"] = dano_jugador
        monstruo["vida"] -= dano_jugador
        
        if monstruo["vida"] <= 0:
            resolver_turno["monstruo_derrotado"] = True 
        else:
            resolver_turno["dano_jugador_recibido"] = dano_monstruo
            jugador["vida"] -= dano_monstruo

    elif accion == "calmarse":
        resolver_turno["cordura_cambio"] = 15
        jugador["cordura"] += 15
        dano_mitad = dano_monstruo // 2
        resolver_turno["dano_monstruo_recibido"] = dano_mitad
        jugador["vida"] -= dano_mitad

    elif accion == "usar_item":
        if objeto == "botiquin":
            jugador["vida"] += 35
            jugador["inventario"].remove("botiquin")

        elif objeto == "amuleto":
            jugador["cordura"] += 30
            jugador["inventario"].remove("amuleto")

        elif objeto == "vela_negra":
            jugador["vida"] += 15
            jugador["cordura"] += 20
            jugador["inventario"].remove("vela_negra")

        elif objeto == "tonico":
            jugador["vida"] += 20
            jugador["cordura"] += 15
            jugador["inventario"].remove("tonico")
            
        resolver_turno["dano_jugador_recibido"] = dano_monstruo
        jugador["vida"] -= dano_monstruo
        
    return resolver_turno 



