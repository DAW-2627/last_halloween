import random

"""
Bestiario:

    "cuervo_sombrio": Vida 40, Ataque [6, 12], Debilidad "linterna", Huida 50%.
    "espectro": Vida 55, Ataque [8, 16], Debilidad "vela_negra", Huida 35%.
    "doctor_plaga": Vida 75, Ataque [12, 20], Debilidad "amuleto", Huida 20%.
    "dama_del_velo": Vida 95, Ataque [15, 25], Debilidad "bisturi", Huida 10%.
"""

"""
crear_mostruo:
Devuelve los datos de la criatura. Si no existe, genera "cuervo_sombrio".
"""


def crear_monstruo(tipo: str) -> dict:
    bestiario = {
        0:{"nombre": "cuervo_sombrio","vida":40, "ataque": [6,12], "debilidad": "linterna", "huida": 50},
        1:{"nombre": "espectro","vida":55, "ataque": [8,16], "debilidad": "vela_negra", "huida": 35},
        2:{"nombre": "doctor_plaga","vida":75, "ataque": [12,20], "debilidad": "amuleto", "huida": 35},
        3:{"nombre": "dama_del_velo","vida":95, "ataque": [15,25], "debilidad": "bisturi", "huida": 10}
    }

    bestia_a_crear = {}

    indice = 0
    num_bestia = 0

    for item in bestiario:
        if tipo == bestiario[indice]["nombre"]:
            num_bestia = indice
        
        bestia_a_crear = bestiario[num_bestia]
        indice += 1

    return bestia_a_crear


"""
calcular_dano_jugador:
Daño base: 2 dados de 6 caras (2 a 12). 
Si el jugador porta la debilidad del monstruo en su inventario, suma +10 de daño crítico. 
Retorna (dano_total, es_critico).
"""


def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    dano_total = 0
    es_critico = False
    dano_hecho = (dano_total, es_critico)
    dano_jugador_min = 1
    dano_jugador_max = 6
    inventario_jugador = jugador["inventario"]
    debilidad_monstruo = monstruo["debilidad"]

    dado1 = random.randrange(dano_jugador_min, dano_jugador_max + 1)
    dado2 = random.randrange(dano_jugador_min, dano_jugador_max + 1)
    dano_total = dado1 + dado2

    indice = 0

    for item in inventario_jugador:
        if inventario_jugador[indice] == debilidad_monstruo:
            es_critico = True
        indice += 1

    if dados_manuales != None:
        dano_total = dados_manuales
    
    if es_critico == True:
        dano_total += 10
    
    dano_hecho = (dano_total, es_critico)

    return dano_hecho

"""
calcular_dano_mostruo:
Genera un daño aleatorio entre ataque_min y ataque_max.
"""


def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    dano_monstruo_min = monstruo["ataque"][0]
    dano_monstruo_max = monstruo["ataque"][1]
    dano_monstruo = 0

    if dado_manual != None:
        dano_monstruo = dado_manual
    else:
        dano_monstruo = random.randint(dano_monstruo_min - 1, dano_monstruo_max + 1)

    return dano_monstruo


"""
resolver_turno:combate:
Procesa un turno:

    "huir": Evalúa la tirada contra probabilidad_huida. Si falla, el monstruo ataca.
    "atacar": El jugador golpea. Si la vida del enemigo cae a 0 o menos, es derrotado y no contraataca. Si sobrevive, contrataca.
    "calmarse": Recupera 15 de cordura; el monstruo ataca pero su daño se divide a la mitad entera (dano // 2).
    "usar_item": Aplica el efecto del objeto; el monstruo contrataca normalmente.
    Retorna un diccionario con: huida_exitosa, dano_monstruo_recibido, dano_jugador_recibido, cordura_cambio, monstruo_derrotado, mensaje.
"""


def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    huida_exitosa = False
    dano_monstruo_recibido = 0
    dano_jugador_recibido = 0
    cordura_cambio = 0
    monstruo_derrotado = False
    mensaje = ""

    if accion == "huir":
        if tirada_huida > monstruo["huida"]:
            huida_exitosa = False
            dano_jugador_recibido = calcular_dano_monstruo(monstruo)
        elif tirada_huida < monstruo["huida"]:
            huida_exitosa = True
    elif accion == "atacar":
        dano_monstruo_recibido = calcular_dano_jugador(jugador, monstruo)
    elif accion == "calmarse":
        pass
    elif accion == "usar_item":
        pass

    turno_resuelto = (huida_exitosa, dano_monstruo_recibido, dano_jugador_recibido, cordura_cambio, monstruo_derrotado, mensaje)

    return turno_resuelto
