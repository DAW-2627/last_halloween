'''
crear_monstruo(tipo: str) -> dict:
Devuelve los datos de la criatura. Si no existe, genera "cuervo_sombrio".
'''

def crear_monstruo(tipo: str) -> dict:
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
            "nombre": "Cuervo Sombrío",
            "vida": 40,
            "vida_max": 40,
            "ataque_min": 6,
            "ataque_max": 12,
            "debilidad": "linterna",
            "probabilidad_huida": 50
        }
    return bestiario

'''
calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
Daño base: 2 dados de 6 caras (2 a 12). 
Si el jugador porta la debilidad del monstruo en su inventario, suma +10 de daño crítico. 
Retorna (dano_total, es_critico).
'''

def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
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

'''
calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
Genera un daño aleatorio entre ataque_min y ataque_max.
'''

def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    import random
    if dado_manual == None:
        daño = random.randint(monstruo["ataque_min"], monstruo["ataque_max"])
    else:
        daño = dado_manual
    return daño

'''
resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
Procesa un turno:
    "huir": Evalúa la tirada contra probabilidad_huida. Si falla, el monstruo ataca.
    "atacar": El jugador golpea. Si la vida del enemigo cae a 0 o menos, es derrotado y no contraataca. Si sobrevive, contrataca.
    "calmarse": Recupera 15 de cordura; el monstruo ataca pero su daño se divide a la mitad entera (dano // 2).
    "usar_item": Aplica el efecto del objeto; el monstruo contrataca normalmente.
'''

def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    pass