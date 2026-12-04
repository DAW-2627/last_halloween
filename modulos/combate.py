bestiario = {
    "cuervo_sombrio": {"vida":40, "ataque":[6, 12],"debilidad":"linterna", "huida":50},
    "espectro": {"vida":55, "ataque":[8, 16],"debilidad":"vela_negra", "huida":35},
    "doctor_plaga": {"vida":75, "ataque":[12, 20],"debilidad":"amuleto", "huida":20},
    "dama_del_velo": {"vida":95, "ataque":[15, 25],"debilidad":"bisturi", "huida":10}
    }
import random
def crear_monstruo(tipo: str) -> dict:

    criatura={}
    if tipo not in bestiario:
        criatura = bestiario["cuervo_sombrio"]
    else:
        criatura = bestiario[tipo] 
    return criatura 

def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    
    dano = 0
    critico = False
    if monstruo["debilidad"] in jugador["inventario"]:
        dano = +10
        critico = True
    if dados_manuales is not None:
        dano+= dados_manuales
    else:
        dado_1= random.randint(1,6)
        dado_2 = random.randint(1,6)
        dano += dado_1+dado_2
    return dano,critico

def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    
    if dado_manual is not None:
        dano_monstruo = dado_manual
    else:
        dano_monstruo = random.randint(monstruo["ataque"][0],monstruo["ataque"][1])

    return dano_monstruo

