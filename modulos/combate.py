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

def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    ...

def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:

    ataque_minimo = int(monstruo["ataque"][0])
    ataque_maximo = int(monstruo["ataque"][1])
    
    daño = random.randint(ataque_minimo, ataque_maximo)

    return daño


m = crear_monstruo("a")

print(calcular_dano_monstruo(m))