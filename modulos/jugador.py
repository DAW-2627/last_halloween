"""Aqui definiremos los posibles estados del jugador"""

def calcular_estado_mental(cordura: int, vida: int) -> str:
    if cordura <= 0 or vida <= 0: 
        return "catatonico"
    if cordura < 35 or cordura < 50 and vida < 30:
        return "paranoico"
    if cordura < 70 or vida < 40:
        return "inquieto"
    else:
        return "estable"

def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    if arquetipo not in ["detective", "ocultista", "medico"]:
        arquetipo = "detective"

    if arquetipo == "detective":
        vida_max = 110
        cordura_max = 90
    elif arquetipo == "ocultista":
        vida_max = 85
        cordura_max = 120
    elif arquetipo == "medico":
        vida_max = 100
        cordura_max = 100

    datos_jugador = {
     "nombre": nombre,    
    "arquetipo": arquetipo,
    "vida_max": vida_max,
    "cordura_max": cordura_max,
    "vida": vida_max,
    "cordura": cordura_max,
    "estado_mental": calcular_estado_mental(cordura_max, vida_max),
    "turno": 1,
    "reliquias": 0,
    "habitacion_actual": "vestibulo",
    }
    return datos_jugador

def modificar_vida(jugador: dict, cantidad: int) -> int:
    jugador["vida"]