import random
from modulos.utils import tirar_dados, comprobar_probabilidad
from modulos.jugador import tiene_item, modificar_vida, modificar_cordura, usar_item


def crear_monstruo(tipo: str) -> dict:
    tipo_limpio = tipo.strip().lower()
    if tipo_limpio == "cuervo_sombrio":
        nombre = "cuervo_sombrio"
        vida = 40
        vida_max = 40
        ataque_min = 6
        ataque_max = 12
        debilidad = "linterna"
        probabilidad_huida = 50
    elif tipo_limpio == "espectro":
        nombre = "espectro"
        vida = 55
        vida_max = 55
        ataque_min = 8
        ataque_max = 16
        debilidad = "vela_negra"
        probabilidad_huida = 35
    elif tipo_limpio == "doctor_plaga":
        nombre = "doctor_plaga"
        vida = 75
        vida_max = 75
        ataque_min = 12
        ataque_max = 20
        debilidad = "amuleto"
        probabilidad_huida = 20
    elif tipo_limpio == "dama_del_velo":
        nombre = "dama_del_velo"
        vida = 95
        vida_max = 95
        ataque_min = 15
        ataque_max = 25
        debilidad = "bisturi"
        probabilidad_huida = 10
    else:
        nombre = "cuervo_sombrio"
        vida = 40
        vida_max = 40
        ataque_min = 6
        ataque_max = 12
        debilidad = "linterna"
        probabilidad_huida = 50

    return {
        "nombre": nombre,
        "vida": vida,
        "vida_max": vida_max,
        "ataque_min": ataque_min,
        "ataque_max": ataque_max,
        "debilidad": debilidad,
        "probabilidad_huida": probabilidad_huida
    }





def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    daño_base = tirar_dados(6, 2)









def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    return

def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo: int = None) -> dict:
    return