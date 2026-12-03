import random
def crear_monstruo(tipo: str) -> dict:
    #Se crean los valores por defecto ya que aun no existe nungun mounstruo
    if tipo == "cuervo_sombrio": 
        vida = 40
        ataque_min = 6
        ataque_max = 12
        debilidad = "linterna"
        huida = 0.5

    elif tipo == "espectro":
        vida = 55
        ataque_min = 8
        ataque_max = 16
        debilidad = "vela_negra"
        huida = 0.35

    elif tipo == "doctor_plaga" :
        vida = 75
        ataque_min = 12
        ataque_max = 20
        debilidad = "amuleto"
        huida = 0.20

    elif tipo == "dama_del_velo":
        vida = 95
        ataque_min = 15
        ataque_max = 25
        debilidad = "bisturi"
        huida = 0.10
    else:
        tipo = "cuervo_sombrio" 
        vida = 40
        ataque_min = 6
        ataque_max = 12
        debilidad = "linterna"
        huida = 0.5
       
    monstruo = {
            "tipo" : tipo,
            "vida" : vida,
            "ataque_min": ataque_min,
            "ataque_max" : ataque_max,
            "debilidad" : debilidad,
            "huida" : huida,
        }
    return monstruo


def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:

    if dados_manuales is not None:
        dano = dados_manuales
    else:
        dano = random.randint(1, 6) + random.randint(1, 6)

    es_critico = False

    if monstruo["debilidad"] in jugador["inventario"]:
        dano = dano + 10
        es_critico = True

    return (dano, es_critico)

def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    if dado_manual is not None:
        dano_montruo = random.randint(monstruo["ataque_min"], monstruo["ataque_max"]) 
    return (dado_manual, dano_montruo)