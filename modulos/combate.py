from modulos.utils import tirar_dados
from modulos.jugador import tiene_item
from modulos.utils import comprobar_probabilidad
from modulos.jugador import modificar_vida, modificar_cordura, usar_item
import random


def crear_monstruo(tipo: str) -> dict:
    """Crea un monstruo con sus características según el tipo recibido o un cuervo sombrío por defecto."""
    if tipo == "espectro":
        monstruo = {
    "tipo": "espectro",
    "vida": 55,
    "vida_max": 55,
    "ataque_min": 8,
    "ataque_max": 16,
    "debilidad": "vela_negra",
    "probabilidad_huida": 35
    }
    elif tipo == "doctor_plaga":
        monstruo = {
    "tipo": "doctor_plaga",
    "vida": 75,
    "vida_max": 75,
    "ataque_min": 12,
    "ataque_max": 20,
    "debilidad": "amuleto",
    "probabilidad_huida": 20
    }
    elif tipo == "dama_del_velo":
        monstruo = {
    "tipo": "dama_del_velo",
    "vida": 95,
    "vida_max": 95,
    "ataque_min": 15,
    "ataque_max": 25,
    "debilidad": "bisturi",
    "probabilidad_huida": 10
    }
    else:
        monstruo = {
    "tipo": "cuervo_sombrio",
    "vida": 40,
    "vida_max": 40,
    "ataque_min": 6,
    "ataque_max": 12,
    "debilidad": "linterna",
    "probabilidad_huida": 50
    }
    return monstruo


def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    """Calcula el daño del jugador lanzando dos dados y suma 10 puntos si tiene el objeto de la debilidad del monstruo."""
    es_critico = False
    dano_total = tirar_dados(6, 2, dados_manuales)
    debilidad = monstruo["debilidad"]

    if tiene_item(jugador, debilidad):
        dano_total += 10
        es_critico = True

    return dano_total, es_critico

def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    """Calcula el daño aleatorio del monstruo o utiliza el valor manual recibido."""
    if dado_manual != None:
        dano = dado_manual
    else:
        dano = random.randint( monstruo["ataque_min"], monstruo["ataque_max"])
    return dano

def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    """Resuelve un turno de combate según la acción elegida por el jugador y devuelve los resultados."""
    resultado = {
        "huida_exitosa": False,
        "dano_monstruo_recibido": 0,
        "dano_jugador_recibido": 0,
        "cordura_cambio": 0,
        "monstruo_derrotado": False,
        "mensaje": ""
    }

    cordura_inicial = jugador["cordura"]

    if accion == "huir":
        if comprobar_probabilidad(monstruo["probabilidad_huida"], tirada_huida):
            resultado["huida_exitosa"] = True
            resultado["mensaje"] = "Has escapado del monstruo."
        else:
            dano = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            modificar_vida(jugador, -dano)
            resultado["dano_monstruo_recibido"] = dano
            resultado["mensaje"] = "No has conseguido escapar."

    elif accion == "atacar":
        ataque = calcular_dano_jugador(jugador, monstruo, dano_jugador_manual)
        dano = ataque[0]

        monstruo["vida"] -= dano
        resultado["dano_jugador_recibido"] = dano

        if monstruo["vida"] <= 0:
            monstruo["vida"] = 0
            resultado["monstruo_derrotado"] = True
            resultado["mensaje"] = "Has derrotado al monstruo."
        else:
            dano = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            modificar_vida(jugador, -dano)
            resultado["dano_monstruo_recibido"] = dano
            resultado["mensaje"] = "El monstruo ha contraatacado."

    elif accion == "calmarse":
        modificar_cordura(jugador, 15)
        dano = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
        dano = dano // 2
        modificar_vida(jugador, -dano)
        resultado["dano_monstruo_recibido"] = dano
        resultado["mensaje"] = "Has recuperado cordura."

    elif accion == "usar_item":
        resultado["mensaje"] = usar_item(jugador, objeto)
        dano = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
        modificar_vida(jugador, -dano)
        resultado["dano_monstruo_recibido"] = dano

    resultado["cordura_cambio"] = jugador["cordura"] - cordura_inicial

    return resultado