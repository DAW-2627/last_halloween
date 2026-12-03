import random

#ACABADA
def crear_monstruo(tipo: str) -> dict:
    '''
    Crea un monstruo, si el tipo de criatura no existe crea un cuervo
    '''

    monstruo = {"nombre": tipo, 
                "vida": int, 
                "ataque": list([]), 
                "debilidad": str, 
                "huida": int}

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
    daño_total = 0
    es_critico = False
    critico = 10

    if dados_manuales != None:
        daño_total = dados_manuales

    if monstruo["debilidad"] in jugador["inventario"] and dados_manuales != None:
        daño_total = dados_manuales + critico
        es_critico = True

    elif monstruo["debilidad"] in jugador["inventario"]:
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
#ACABADA
def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:

    resolucion = {"huida_exitosa": False, 
                  "dano_monstruo_recibido": int(0), 
                  "dano_jugador_recibido": int(0), 
                  "cordura_cambio": int(0), 
                  "monstruo_derrotado": False, 
                  "mesaje": ""}

    dano = 0

    if accion == "huir":
        if tirada_huida <= monstruo["huida"]:
            resolucion["huida_exitosa"] = True

        elif dano_monstruo_manual != None:
            jugador["vida"] -= dano_monstruo_manual
            resolucion["dano_monstruo_recibido"] += dano

        else:
            dano = calcular_dano_monstruo(monstruo)
            jugador["vida"] -= dano
            resolucion["dano_monstruo_recibido"] += dano


    if accion == "atacar":
        if dano_jugador_manual != None:
            dano = dano_jugador_manual

        else:
            dano_jugador = calcular_dano_jugador(jugador, monstruo)
            dano = dano_jugador[0]


        monstruo["vida"] -= dano
        resolucion["dano_jugador_recibido"] += dano

        if monstruo["vida"] < 0:
            resolucion["monstruo_derrotado"] = True

        elif monstruo["vida"] > 0:
            if dano_monstruo_manual != None:
                dano = dano_monstruo_manual

            else:
                dano = calcular_dano_monstruo(monstruo)

            jugador["vida"] -= dano
            resolucion["dano_monstruo_recibido"] += dano


    if accion == "calmarse":
        jugador["cordura"] += 15
        resolucion["cordura_cambio"] += 15
        if monstruo["vida"] > 0:
            if dano_monstruo_manual != None:
                dano = dano_monstruo_manual
            else:
                dano = int(calcular_dano_monstruo(monstruo))

            dano_reducido = dano // 2
            jugador["vida"] -= dano_reducido
            resolucion["dano_monstruo_recibido"] += dano_reducido


    if accion == "usar_item":
        mod_jugador.usar_item(objeto)


    return resolucion


