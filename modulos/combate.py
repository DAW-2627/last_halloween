import random
def crear_monstruo(tipo: str) -> dict:
    """Aqui lo que hacemos es basicamente crear un diccionario con las caracteristicas del monstruo segun su tipo,
        si el que se escoge no existe se da al cuervo por defecto. Ademas crea una copia del
         diccionario para no estar modificando el original y delvolverlo ya preparado  """
    bestiario = {
        "cuervo_sombrio": {"vida": 40, "ataque_min": 6, "ataque_max": 12, "debilidad": "linterna", "probabilidad_huida": 50},
        "espectro": {"vida": 55, "ataque_min": 8, "ataque_max": 16, "debilidad": "vela_negra", "probabilidad_huida": 35},
        "doctor_plaga": {"vida": 75, "ataque_min": 12, "ataque_max": 20, "debilidad": "amuleto", "probabilidad_huida": 20},
        "dama_del_velo": {"vida": 95, "ataque_min": 15, "ataque_max": 25, "debilidad": "bisturi", "probabilidad_huida": 10}
    }
    
    if tipo not in bestiario:
        tipo = "cuervo_sombrio"
        
    enemigo = dict(bestiario[tipo])
    enemigo["nombre"] = tipo
    return enemigo

def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    """Si el monstruo no genera ningun daño entre, se crea un ataque aleatorio entre la cantidad max y min de este"""
    if dado_manual is not None:
        dano = dado_manual
    else:
        dano = random.randint(monstruo["ataque_min"], monstruo["ataque_max"]) 
    return dano

def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    """Aqui se calcula el daño del jugador, donde tira dos dados de 6 caras o se usa el valor manual
    , si ademas lleva el objeto que le da debilidad al monstruo, se suma 10 al daño que causa ,
     marca es_critico como true y nos devuelve el daño total que ha causado y si es critico o no  """
    es_critico = False
    if dados_manuales is not None:
        dano = dados_manuales
    else:
        dano = random.randint(1, 6) + random.randint(1, 6)
        es_critico = False

    if monstruo["debilidad"] in jugador["inventario"]:
        dano = dano + 10
        es_critico = True
    else:
        dano = dano

    return (dano, es_critico)


def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    """Aqui se resuelve un turno de combate segun la funcion que escojas : si huyes, atacas, te calmas o usas un objeto. Calcula los daños, la cordura y coprueba si el monstruo muere o consigues escapar.
    Cuando acabe el combate llamamos especificamente al diccionario de resultados que pueden haber y la mostramos"""
    resultado_combate ={
        "huida_exitosa": False,
        "dano_monstruo_recibido" : 0,
        "dano_jugador_recibido" : 0,
        "cordura_cambio": 0,
        "monstruo_derrotado" : False,
        "mensaje" : ""
    }

    if monstruo["vida"] <= 0 :
            monstruo["vida"] = 0
            resultado_combate["monstruo_derrotado"] = True
            resultado_combate["mensaje"] = "El monstruo ha sido derrotado "
    
    elif accion == "huir":
        if tirada_huida is None:
            tirada_huida = random.randint(1, 100)
        if tirada_huida <= monstruo["probabilidad_huida"]:
            resultado_combate["huida_exitosa"] = True
            resultado_combate["mensaje"] = "Has logrado escapar."
        else:
            dano_monstruo = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            jugador["vida"] = jugador["vida"] - dano_monstruo
            resultado_combate["dano_jugador_recibido"] = dano_monstruo
            resultado_combate["mensaje"] = f"No has logrado escapar, el monstruo te acata con {dano_monstruo} de daño"
    
    elif accion == "atacar":
        dano, es_critico = calcular_dano_jugador(jugador, monstruo, dano_jugador_manual)
        monstruo["vida"] = monstruo["vida"] - dano
        resultado_combate["dano_monstruo_recibido"] = dano
        resultado_combate["mensaje"] = f"Has atacado al monstruo con un ataque de {dano} de daño"

        if monstruo["vida"] <= 0 :
            monstruo["vida"] = 0
            resultado_combate["monstruo_derrotado"] = True
            resultado_combate["dano_monstruo_recibido"] = 0
            resultado_combate["mensaje"] = f"El monstruo ha sido derrotado con un ataque de {dano} de daño"
        else:
            dano_monstruo = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            jugador["vida"] = jugador["vida"] - dano_monstruo
            resultado_combate["dano_jugador_recibido"] = dano_monstruo
            resultado_combate["mensaje"] = f"El monstruo te ha atacado con un ataque de {dano_monstruo} de daño"

    elif accion == "calmarse":
        cordura_anterior = jugador["cordura"]
        jugador["cordura"] = min(jugador["cordura"] + 15, jugador["cordura_max"])
        resultado_combate["cordura_cambio"] = jugador["cordura"]  - cordura_anterior
        
        dano_monstruo = calcular_dano_monstruo(monstruo,dano_monstruo_manual) // 2
        jugador["vida"] -= dano_monstruo
        resultado_combate["dano_monstruo_recibido"] = dano_monstruo
        resultado_combate["mensaje"] = f"Recuperas cordura por calmarte. El ataque del monstruo es meno con un valor de {dano_monstruo}"

    elif accion == "usar_item":
        efectos = {
            "botiquín": {"vida": 35 , "cordura": 0},
            "amuleto": {"vida": 0 , "cordura": 30},
            "vela_negra": {"vida": 15 , "cordura": 20},
            "tonico": {"vida": 20 , "cordura": 15},
        }
        if objeto not in efectos:
            resultado_combate["mensaje"] = "Ese objeto no existe"
        elif objeto not in jugador["inventario"]:
            resultado_combate["mensaje"] = "Ese objeto no está disponible en el inventario"
        else:
            efecto = efectos[objeto]
            jugador["inventario"].remove(objeto)
            jugador["vida"] = min(jugador["vida"], jugador["vida_max"], efectos["vida"])
            jugador["cordura"] = min(jugador["cordura"], jugador["cordura_max"], efecto["cordura"])     
            jugador["mensaje"] = f"{objeto} usado"   

    return resultado_combate

