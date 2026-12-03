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
    pass 


