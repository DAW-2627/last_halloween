'''
crear_monstruo(tipo: str) -> dict:
Devuelve los datos de la criatura. Si no existe, genera "cuervo_sombrio".
'''


def crear_monstruo(tipo: str) -> dict:
    if tipo == "espectro":
        bestiario = {
            "nombre": "Espectro",
            "vida": 55,
            "vida_max": 55,
            "ataque_min": 8,
            "ataque_max": 16,
            "debilidad": "vela_negra",
            "probabilidad_huida": 35
        }
    elif tipo == "doctor_plaga":
        bestiario = {
            "nombre": "Doctor Plaga",
            "vida": 75,
            "vida_max": 75,
            "ataque_min": 12,
            "ataque_max": 20,
            "debilidad": "amuleto",
            "probabilidad_huida": 20
        }
    elif tipo == "dama_del_velo":
        bestiario = {
            "nombre": "Dama del Velo",
            "vida": 95,
            "vida_max": 95,
            "ataque_min": 15,
            "ataque_max": 25,
            "debilidad": "bisturi",
            "probabilidad_huida": 10
        }
    else:
        bestiario = {
            "nombre": "Cuervo Sombrío",
            "vida": 40,
            "vida_max": 40,
            "ataque_min": 6,
            "ataque_max": 12,
            "debilidad": "linterna",
            "probabilidad_huida": 50
        }
    return bestiario