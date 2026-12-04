import random
from modulos.utils import comprobar_probabilidad
from modulos.jugador import modificar_vida, modificar_cordura, usar_item

def crear_monstruo(tipo: str) -> dict:
    """
    Devuelve los tipos de monstruos, luego si el tipo no está dentro del bestiario, se genera un "cuervo sombrio", si está dentro del bestiario se
    genera el tipo de monstruo seleccionado. 
    """
    bestiario = {
        "cuervo_sombrio": {"nombre": "cuervo_sombrio", "vida": 40,"ataque_min": 6,"ataque_max": 12,"debilidad": "linterna","probabilidad_huida": 50}, 
        "espectro": {"nombre": "espectro","vida": 55,"ataque_min": 8, "ataque_max": 16,"debilidad": "vela_negra","probabilidad_huida": 35},
        "doctor_plaga": {"nombre": "doctor_plaga","vida": 75, "ataque_min": 12, "ataque_max": 20, "debilidad": "amuleto", "probabilidad_huida": 20},
        "dama_del_velo": {"nombre": "dama_del_velo","vida": 95, "ataque_min": 15, "ataque_max": 25, "debilidad": "bisturi", "probabilidad_huida":10} 
        }
    if tipo not in bestiario:
        tipo = "cuervo_sombrio"
    monstruo = bestiario[tipo]
    return monstruo
    

def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    """
    utilizar 2 dados de 6 caras para determinar el dano, si el jugador porta la debilidad del monstruo
    se suma +10 de dano critico al dano.
    """
    dano = random.randint(1,6) + random.randint(1,6)
    if dados_manuales is not None:
        dano = dados_manuales
    critico = False
    if monstruo["debilidad"] in jugador["inventario"]:
        dano = dano + 10
        critico = True
    return (dano,critico)

    
def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    """
    calcular el daño del monstruo entre ataque_min y ataque:max, si se usa el dado_manual, se devuelve el daño
    """
    dano = random.randint(monstruo["ataque_min"],monstruo["ataque_max"])
    if dado_manual is not None:
        dano = dado_manual
    return dano
    

def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    """
    resolver turno de combate y devolver un diccionario con el resumen

    Funcion para resolver el turno del combate, calcular la probabilidad de huida y si falla el monstruo te ataca, calcular el daño que el monstruo hace al jugador.
    Calcular el daño del jugador, si la vida del monstruo cae a 0 es derrotado, si no contrataca. 
    Realizar la accion de calmarse la cual hace que el jugador recupere 15 de cordura, el monstruo ataca pero su daño se divide a la mitad entera.
    Aplicar el efecto del objeto, el monstruo contrataca.
    """
    huida_exitosa = False
    dano_monstruo_recibido = 0
    dano_jugador_recibido = 0
    cordura_cambio = 0
    monstruo_derrotado = False
    mensaje = ""
    
    if accion == "huir":
        if comprobar_probabilidad(monstruo["probabilidad_huida"], tirada_huida):
            huida_exitosa = True
            mensaje = "Has escapado con exito :D"
        else:
            dano = calcular_dano_monstruo(monstruo,dano_monstruo_manual)
            modificar_vida(jugador, -dano)
            dano_jugador_recibido = dano
            mensaje ="No has conseguido huir y el monstruo te ha atacado :("
    elif accion == "atacar":
        dano, critico = calcular_dano_jugador(jugador, monstruo, dano_jugador_manual)
        monstruo["vida"] -= dano
        dano_monstruo_recibido = dano
        if monstruo["vida"] <= 0:
            monstruo_derrotado = True
            mensaje = "Has derrotado al monstruo, felicidades :D"
        else:
            dano_monstruo = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            modificar_vida(jugador, -dano_monstruo)
            dano_jugador_recibido = dano_monstruo
            mensaje = "Has golpeado, pero te contraataca :o "
    elif accion == "calmarse":
        modificar_cordura(jugador, 15)
        cordura_cambio = 15
        dano_monstruo = calcular_dano_monstruo(monstruo, dano_monstruo_manual) // 2
        modificar_vida(jugador,-dano_monstruo)
        dano_jugador_recibido = dano_monstruo
        mensaje = "Has logrado calmarte, pero el monstruo te ataca ^^ "
    elif accion == "usar_item":
        mensaje_item = usar_item(jugador,objeto)
        dano_monstruo = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
        modificar_vida(jugador, -dano_monstruo)
        dano_jugador_recibido = dano_monstruo
        mensaje = mensaje_item + ". El monstruo te ataca"
    return {"huida_exitosa": huida_exitosa, "dano_monstruo_recibido": dano_jugador_recibido,
            "dano_jugador_recibido": dano_monstruo_recibido,"cordura_cambio": cordura_cambio,
            "monstruo_derrotado": monstruo_derrotado,"mensaje":mensaje,
    }

