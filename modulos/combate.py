# Enfrentamientos por Turnos
from modulos.utils import tirar_dados, comprobar_probabilidad
import random
'''
diccionario de las criaturas
'''
bestiario = {
    "cuervo_sombrio": {"nombre": "cuervo_sombrio", "vida": 40, "ataque": (6, 12), "debilidad": "linterna", "huida": 50},
    "espectro": {"nombre": "espectro", "vida": 55, "ataque": (8, 16), "debilidad": "vela_negra", "huida": 35},
    "doctor_plaga": {"nombre": "docto_plaga", "vida": 75, "ataque": (12, 20), "debilidad": "amuleto", "huida": 20},
    "dama_del_velo": {"nombre": "dama_del_Velo", "vida": 95, "ataque": (15, 25), "debilidad": "bisturi", "huida": 10}
}

def crear_monstruo(tipo: str) -> dict:
    '''
    Tiene que devolver los datos de la criatura.
    Si no existe, genera "cuervo_sombrio".
    '''
    tipo = tipo.strip().lower()
    if tipo not in bestiario:
        tipo = "cuervo_sombrio"
    copia = dict(bestiario[tipo])
    return copia # Hace una copia para no modificar el original.

def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    '''
    Tiene que calcular el danyo del jugador.
    El danyoo base: 2 dados de 6 caras (2 a 12).
    Si el jugador porta la debilidad del mounstruo en su inventario, suma +10 de danyo critico.
    Devuelve "dano_total", "es_critico".
    '''
    dano_base = tirar_dados(caras = 6, cantidad = 2, valor_forzado = dados_manuales)
    es_critico = False
    debilidad = monstruo.get("debilidad")
    inventario = jugador.get("inventario") or [] # En inventario o se guarda lo que tiene jugador en el inventario o una lista vacia.

    # Tiene que mirar si lleva la debilidad en el inventario
    if debilidad and debilidad in inventario:
        dano_base += 10
        es_critico = True
    return (dano_base, es_critico)

def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    '''
    Tiene que generar un danyo aleatorio entre ataque_min y ataque_max.
    '''
    if dado_manual is not None:
        dado = dado_manual
    else:
        ataque_min, ataque_max = monstruo["ataque"]
        dado = random.randint(ataque_min, ataque_max)
    return dado

def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    '''
    Tiene que procesar un turno:
    huir: tiene que evaluar la tirada contra "probabilidad_huida". Si falla el mounstro taca.
    atacar: el jugador golpea. Si la vida del enemigo cae a 0 o menos, es derrotdado y no puede contratar. Si sobrevive, contrataca.
    calmarse: recupera 15 de cordura, el mounstro ataca pero su danyo se divide a la mitad entera (dano // 2).
    usar_item: aplica el efecto del objeto, el mounstro contrataca normalmente.
    Devuelte un diccionario con: huida_exitosa, dano_monstruo_recibido, dano_jugador_recibido, cordura_cambio, monstruo_derrotado, mensaje.
    '''
    combate = {
        "huida_exitosa": False,
        "dano_monstruo_recibido": 0,
        "dano_jugador_recibido": 0,
        "cordura_cambio": 0,
        "monstruo_derrotado": False,
        "mensaje": ""
    }

    accion = accion.strip().lower()

    if accion == "huir":
        probabilidad = monstruo.get("huida", 0)
        exito = comprobar_probabilidad(probabilidad, valor_azar = tirada_huida)

        if exito:
            combate["huida_exitosa"] = True
            combate["mensaje"] = "Has logrado huir!"
        else:
            dano_monstruo = calcular_dano_monstruo(monstruo, dado_manual = dano_monstruo_manual)
            combate["dano_monstruo_recibido"] = dano_monstruo
            combate["mensaje"] = f"Tu intento de huida a sido fallida, pedirte {dano_monstruo} de vida!"
    elif accion == "atacar":
        dano_jugador, es_critico = calcular_dano_jugador(jugador, monstruo, dados_manuales = dano_jugador_manual)
        combate["dano_jugador_recibido"] = dano_jugador
        monstruo["vida"] -= dano_jugador

        # Si el ataque fue critico, me apetecio indicarlo en un mensaje.
        if es_critico:
            ataque_critico = "GOLPE CRITICO con su debilidad!"
        else:
            ataque_critico = ""

        if monstruo["vida"] <= 0:
            combate["monstruo_derrotado"] = True
            combate["mensaje"] = f"Tu ataque causo {dano_jugador} de danyo.{ataque_critico}, el montruo a sido derrotado!"
        else:
            dano_monstruo = calcular_dano_monstruo(monstruo, dado_manual = dano_monstruo_manual)
            combate["dano_monstruo_recibido"] = dano_monstruo
            combate["mensaje"] = f"Tu ataque causo {dano_jugador} de danyo.{ataque_critico} El monstruo contraataca y te hace {dano_monstruo} de danyo!"
    elif accion == "calmarse":
        combate["cordura_cambio"] = 15
        dano_base_monstruo = calcular_dano_monstruo(monstruo, dado_manual = dano_monstruo_manual)
        dano_monstruo = dano_base_monstruo // 2
        combate["dano_monstruo_recibido"] = dano_monstruo
        combate["mensaje"] = f"Recuperaste 15 puntos de tu cordura. EL monstruo te ataca y te inflige {dano_monstruo} de danyo!"
    elif accion == "usar_item":
        combate["mensaje"] = f"Utilizas el objeto {objeto}!"
        dano_monstruo = calcular_dano_monstruo(monstruo, dado_manual = dano_monstruo_manual)
        combate["dano_monstruo_recibido"] = dano_monstruo
    else:
        combate["mensaje"] = "Accion no valida."
    return combate
