#comentario de prueba
def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    jugador = {
        "nombre": nombre, 
        "arquetipo": arquetipo,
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


    if arquetipo == "detective": 
        jugador["vida_max"] = 110
        jugador["cordura_max"] = 90
        jugador["inventario"] = ["linterna", "cuaderno"]

        return jugador

    if arquetipo == "ocultista":
        jugador["vida_max"] = 85
        jugador["cordura_max"] = 120
        jugador["inventario"] = ["amuleto", "vela_negra"]

        return jugador

    if arquetipo == "medico":
        jugador["vida_max"] = 100
        jugador["cordura_max"] = 100
        jugador["inventario"] = ["botiquin", "bisturi"]

        return jugador

    if arquetipo == "arquetipo_inventado":
        jugador["arquetipo"] = "detective"
        jugador["vida_max"] = 110
        jugador["cordura_max"] = 90
        jugador["inventario"] = ["linterna", "cuaderno"]

        return jugador


def calcular_estado_mental(cordura: int, vida: int) -> str:
    if cordura <= 0 or vida <= 0:
        return "CATATONICO"
    if jugador["estado_mental"] is not "CATATONICO" and cordura < 35 or cordura < 50 and vida < 30:
        return "PARANOICO"