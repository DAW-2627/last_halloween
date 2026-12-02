def calcular_estado_mental(cordura: int, vida: int) -> str:
    
    if cordura <= 0 or vida <= 0:
        return "CATATONICO"
    
    elif cordura < 35 or cordura < 50 and vida < 30:
        return "PARANOICO"

    elif cordura < 70 or vida < 45:
        return "INQUIETO"

    else:
        return "ESTABLE"

def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    
    jugador = {"nombre": nombre, "arquetipo": arquetipo, "vida": int, "vida_max": int, "cordura": int, "cordura_max": int, "estado_mental": str, "inventario": [], "turno": 1, "reliquias": 0, "habitacion_actual": "vestibulo"}

    if arquetipo == "detective":
        jugador["vida_max"] = 110
        jugador["cordura_max"] = 90
        jugador["inventario"] = "linterna", "cuaderno"

    elif arquetipo == "ocultista":
        jugador["vida_max"] = 85
        jugador["cordura_max"] = 120
        jugador["inventario"] = "amuleto", "vela_negra"

    elif arquetipo == "medico":
        jugador["vida_max"] = 100
        jugador["cordura_max"] = 100
        jugador["inventario"] = "botiquin", "bisturi"

    else:
        jugador["arquetipo"] = "detective"

    return jugador

#Falta acabar
def modificar_vida(jugador: dict, cantidad: int) -> int:
    
    jugador["vida"] = cantidad

    if jugador["vida"] < jugador["vida_max"]:
        jugador["vida"] = jugador["vida_max"]

    if jugador["vida"] < 0:
        jugador["vida"] = 0

    return jugador["vida"]

def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:

    if cantidad < 0:
        if tiene_luz == True:
            cantidad = int(cantidad / 2)

        if jugador["turno"]:
            ...

    jugador["cordura"] -= cantidad

    return jugador["cordura"]