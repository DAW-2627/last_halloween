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
    vida_final = jugador["vida"] + cantidad
    if vida_final < 0:
        vida_final = 0
    elif vida_final > jugador["vida_max"]:
        vida_final = jugador["vida_max"]
    jugador["vida"] = vida_final
    
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return jugador["vida"]




def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    if cantidad < 0:
        if tiene_luz == True:
            cantidad = int(cantidad/2)
        if jugador["turno"] % 3 == 0:
            cantidad = cantidad - 4
    nueva_cordura = jugador["cordura"] + cantidad
    if nueva_cordura < 0:
            nueva_cordura = 0
    elif nueva_cordura > jugador["cordura_max"]:
            nueva_cordura = jugador["cordura_max"]
    jugador["cordura"] = nueva_cordura

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return jugador["cordura"]
    





def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    item_limpio = item.strip().lower()
    if len(jugador["inventario"]) < limite and item_limpio not in jugador["inventario"] and item_limpio != "":
        jugador["inventario"].append(item_limpio)
        return True
    else:
        return False





def eliminar_item(jugador: dict, item: str) -> bool:
    item_limpio = item.strip().lower()
    if item_limpio in jugador["inventario"]:
        jugador["inventario"].remove(item_limpio)
        return True
    else:
        return False




def tiene_item(jugador: dict, item: str) -> bool:
    item_limpio = item.strip().lower()
    if item_limpio in jugador["inventario"]:
        return True
    else:
        return False



def usar_item(jugador: dict, item: str) -> str:
    item_limpio = item.strip().lower()
    if tiene_item(jugador, item_limpio) == False:
        return "Error, no tienes ese objeto en el inventario"
    if item_limpio == "botiquin":
        jugador["vida"] = modificar_vida(jugador, 35)
    elif item_limpio == "amuleto":
        jugador["cordura"] = modificar_cordura(jugador, 30)
    elif item_limpio == "vela_negra":
        jugador["cordura"] = modificar_cordura(jugador, 20)
        jugador["vida"] = modificar_vida(jugador, 15)
    elif item_limpio == "tonico":
        jugador["vida"] = modificar_vida(jugador, 20)
        jugador["cordura"] = modificar_cordura(jugador, 15)
    else:
        return "Error: no se ha podido consumir el item"
    eliminar_item(jugador, item_limpio)
    return (f'Se ha consumido: {item_limpio}')




def esta_vivo(jugador: dict) -> bool:
    if jugador["vida"] > 0 and jugador["cordura"] > 0:
        return True
    else:
        return False



def obtener_estado_formateado(jugador: dict) -> str:
    return (
    f'Nombre: {jugador["nombre"]} ({jugador["arquetipo"]})\n'
    f'Vida: {jugador["vida"]}/{jugador["vida_max"]} | Cordura: {jugador["cordura"]}/{jugador["cordura_max"]}\n'
    f'Estado: {jugador["estado_mental"]} | Turno: {jugador["turno"]} | Reliquias: {jugador["reliquias"]}\n'
    f'Inventario: {jugador["inventario"]}'
)
