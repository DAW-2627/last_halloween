
def crear_monstruo(tipo: str) -> dict: 
    monstruo = {
        "tipo": str,
        "vida": int,
        "ataque": int,
        "debilidad": str,
        "huida": float,
    }

    if tipo == "cuervo_sombrio":
        monstruo["tipo"] = tipo 
        monstruo["vida"] = 40
        monstruo["ataque"] = (6,12)
        monstruo["debilidad"] = "linterna"
        monstruo["huida"] = 0.50

    elif tipo == "espectro":
        monstruo["tipo"] = tipo 
        monstruo["vida"] = 55
        monstruo["ataque"] = (8,16)
        monstruo["debilidad"] = "vela_negra"
        monstruo["huida"] = 0.35

    elif tipo == "doctor_plaga":
        monstruo["tipo"] = tipo 
        monstruo["vida"] = 75
        monstruo["ataque"] = (12,20)
        monstruo["debilidad"] = "amuleto"
        monstruo["huida"] = 0.20

    elif tipo == "dama_del_velo":
        monstruo["tipo"] = tipo 
        monstruo["vida"] = 95
        monstruo["ataque"] = (15,25)
        monstruo["debilidad"] = "bisturi"
        monstruo["huida"] = 0.10

    else:
        monstruo["tipo"] = "cuervo_sombrio"
        monstruo["vida"] = 40
        monstruo["ataque"] = (6,12)
        monstruo["debilidad"] = "linterna"
        monstruo["huida"] = 0.50

    return monstruo 

