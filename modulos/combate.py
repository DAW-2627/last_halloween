from .jugador import modificar_vida, modificar_cordura, usar_item
from .utils import comprobar_probabilidad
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
        criatura = bestiario[tipo].copy()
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




def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    from modulos.utils import comprobar_probabilidad
    from modulos.jugador import usar_item
    combate={"dano_monstruo_recibido":0, "huida_exitosa": False,"dano_jugador_recibido":0,"cordura_cambio":0,
    "vida_cambio":0,"monstruo_derrotado":False,"mensaje":""}
    if accion=="huir":
        if tirada_huida is not None:
            tirada = tirada_huida
        else:
            from random import randint
            tirada = randint(1, 100)
        if comprobar_probabilidad(monstruo["huida"], tirada):
            combate["huida_exitosa"] = True
    elif accion=="atacar":
        if dano_jugador_manual is not None:
            dano_jugador = dano_jugador_manual
        else:
            dano_jugador = calcular_dano_jugador(jugador, monstruo)
        monstruo["vida"] -= dano_jugador
        combate["dano_jugador_recibido"] = dano_jugador
    elif accion=="calmarse":
        combate["cordura_cambio"] = 15
    elif accion=="usar_item":
        usar_item(jugador, objeto)
    else:
        None
    if monstruo["vida"] > 0 and combate["huida_exitosa"]==False:
        if accion=="calmarse":
            if dano_monstruo_manual is not None:
                dano_monstruo = int(dano_monstruo_manual / 2)
                combate["dano_monstruo_recibido"] = dano_monstruo
            else:
                dano_monstruo = int(calcular_dano_monstruo(monstruo) / 2)
                combate["dano_monstruo_recibido"] = dano_monstruo
        else:
            if dano_monstruo_manual is not None:
                dano_monstruo = dano_monstruo_manual
                combate["dano_monstruo_recibido"] = dano_monstruo
            else:
                dano_monstruo = calcular_dano_monstruo(monstruo)
                combate["dano_monstruo_recibido"] = dano_monstruo
    else:
        combate["monstruo_derrotado"] = True
    return combate
