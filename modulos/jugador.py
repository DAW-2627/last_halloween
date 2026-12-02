jugador = {
    "nombre": str, 
    "arquetipo": str,
    "vida": int,
    "vida_max": int,
    "cordura": int,
    "cordura_max": int,
    "estado_mental": str,
    "inventario": list,
    "turno": int,
    "reliquias": int,
    "habitacion_actual": str, 
}


def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:

    if arquetipo == "detective": 
        jugador["nombre"] = nombre
        jugador["vida_max"] = 110
        jugador["cordura_max"] = 90
        jugador["inventario"] = ["linterna", "cuaderno"]
        jugador["turno"] = 1
        jugador["reliquias"] = 0
        jugador["habitacion_actual"] = "vestibulo"

        return jugador

    if arquetipo == "ocultista":
        jugador["nombre"] = nombre
        jugador["vida_max"] = 85
        jugador["cordura_max"] = 120
        jugador["inventario"] = ["amuleto", "vela_negra"]
        jugador["turno"] = 1
        jugador["reliquias"] = 0
        jugador["habitacion_actual"] = "vestibulo"

        return jugador

    if arquetipo == "medico":
        jugador["nombre"] = nombre
        jugador["vida_max"] = 100
        jugador["cordura_max"] = 100
        jugador["inventario"] = ["botiquin", "bisturi"]
        jugador["turno"] = 1
        jugador["reliquias"] = 0
        jugador["habitacion_actual"] = "vestibulo"

        return jugador

    if arquetipo == "arquetipo_inventado":
        jugador["nombre"] = nombre
        jugador["arquetipo"] = "detective"
        jugador["vida_max"] = 110
        jugador["cordura_max"] = 90
        jugador["inventario"] = ["linterna", "cuaderno"]
        jugador["turno"] = 1
        jugador["reliquias"] = 0
        jugador["habitacion_actual"] = "vestibulo"

        return jugador


def calcular_estado_mental(cordura: int, vida: int) -> str:
    if cordura <= 0 or vida <= 0:
        return "CATATONICO"
    
    if jugador["estado_mental"] != "CATATONICO" and cordura < 35 or cordura < 50 and vida < 30:
        return "PARANOICO"
    
    if jugador["estado_mental"] != ("CATATONICO", "PARANOICO") and cordura < 70 or ["estado_mental"] != "CATATONICO" and not "PARANOICO" and vida < 45:
        return "INQUIETO"

    else: 
        return "ESTABLE"