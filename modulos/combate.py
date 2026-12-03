import random

#ACABADA
def crear_monstruo(tipo: str) -> dict:
    '''
    Crea un monstruo, si el tipo de criatura no existe crea un cuervo
    '''

    monstruo = {"nombre": tipo, "vida": int, "ataque": list([]), "debilidad": str, "huida": int}

    if tipo == "espectro":
        monstruo["vida"] = 55
        monstruo["ataque"].append(8)
        monstruo["ataque"].append(16)
        monstruo["debilidad"] = "vela_negra"
        monstruo["huida"] = 35

    elif tipo == "doctor_plaga":
        monstruo["vida"] = 75
        monstruo["ataque"].append(12)
        monstruo["ataque"].append(20)
        monstruo["debilidad"] = "amuleto"
        monstruo["huida"] = 20

    elif tipo == "dama_del_velo":
        monstruo["vida"] = 95
        monstruo["ataque"].append(15)
        monstruo["ataque"].append(25)
        monstruo["debilidad"] = "bisturi"
        monstruo["huida"] = 10

    else:
        monstruo["nombre"] = "cuervo_sombrio"
        monstruo["vida"] = 40
        monstruo["ataque"].append(6)
        monstruo["ataque"].append(12)
        monstruo["debilidad"] = "linterna"
        monstruo["huida"] = 50

    return monstruo
#ACABADA
def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    '''
    Calcula el daño del jugador con dos dados de 6 caras.
    Si el jugador tiene el objeto debilidad del monstruo hace 10 de daño extra.
    El daño puede ser dado por dados manuales.
    '''
    daño = random.randint(2, 12)
    es_critico = False
    critico = 10

    if dados_manuales != None:
        daño = dados_manuales

    if monstruo["debilidad"] in jugador["inventario"]:
        daño_total = daño + critico
        es_critico = True

    return (daño_total, es_critico)
#ACABADA
def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    '''
    Genera un numero aleatori entre el atac mínim i el màxim.
    El daño puede ser dado por dados manuales.
    '''
    ataque_minimo = int(monstruo["ataque"][0])
    ataque_maximo = int(monstruo["ataque"][1])
    
    daño = random.randint(ataque_minimo, ataque_maximo)

    if dado_manual != None:
        daño = dado_manual

    return daño

#Falta fer
def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:

    resulucion = {"huida_exitosa": bool, "dano_monstrui_recibido": int, "dano_jugador_recibido": int, "cordura_cambio": int, "monstruo_derrotado": bool, "mesaje": str}

    if accion == "huir":
        if tirada_huida > monstruo["huida"]:
            return True

        else:
            jugador["vida"] -= calcular_dano_monstruo(monstruo) 