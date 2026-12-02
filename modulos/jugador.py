def calcular_estado_mental(cordura: int, vida: int) -> str:
    if cordura <= 0 or vida <= 0:
        return "CATATONICO"
    elif cordura < 35 or (cordura < 50 and vida < 30):
        return "PARANOICO"
    elif cordura < 70 or vida < 45:
        return "INQUIETO"
    else:
        return "ESTABLE"


def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    
    arquetipo_limpio = arquetipo.strip().lower()
    if arquetipo_limpio == "detective":
        vida_max = 110
        cordura_max = 90
        inventario = ["linterna", "cuaderno"]
    elif arquetipo_limpio == "ocultista":
        vida_max = 85
        cordura_max = 120
        inventario = ["amuleto", "vela_negra"]
    elif arquetipo_limpio == "medico":
        vida_max = 100
        cordura_max = 100
        inventario = ["botiquin", "bisturi"]
    else:
        arquetipo_limpio = "detective"
        vida_max = 110
        cordura_max = 90
        inventario = ["linterna", "cuaderno"]

    estado_mental = calcular_estado_mental(cordura_max, vida_max)
    return {
        "nombre": nombre.strip(),
        "arquetipo": arquetipo_limpio,
        "vida": vida_max,
        "vida_max": vida_max,
        "cordura": cordura_max,
        "cordura_max": cordura_max,
        "estado_mental": estado_mental,
        "inventario": inventario,
        "turno": 1,
        "reliquias": 0,
        "habitacion_actual": "vestibulo"
    }



def modificar_vida(jugador: dict, cantidad: int) -> int:
    return

def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    return

def eliminar_item(jugador: dict, item: str) -> bool:
    return

def