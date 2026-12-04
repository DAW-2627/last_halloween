"""Modulo jugador.py"""

def calcular_estado_mental(cordura: int, vida: int) -> str:
    """
    Calcula el estado mental, dependiendo de la cordura y la vida de un jugador
    se devolvera el estado mental en un string.
    """
    estado_mental = "ESTABLE"
    if cordura <= 0 or vida <= 0:
        estado_mental = "CATATONICO"
    elif cordura < 35 or (cordura < 50 and vida < 30):
        estado_mental = "PARANOICO"
    elif cordura < 70 or vida < 45:
        estado_mental = "INQUIETO"
    return estado_mental
    
def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    """
    Crea un jugador con su nombre, arquetipo como diccionario y dependiendo del arquetipo 
    tendra diferente vida, cordura y inventario inicial.
    """
    if arquetipo == "ocultista":
        vida_max = 85
        cordura_max = 120
        inventario = ["amuleto", "vela_negra"]
    elif arquetipo == "medico":
        vida_max = 100
        cordura_max = 100
        inventario = ["botiquin", "bisturi"]
    else:
        arquetipo = "detective"
        vida_max = 110
        cordura_max = 90
        inventario = ["linterna", "cuaderno"]
    
    jugador = {
        "nombre": nombre,
        "arquetipo": arquetipo,
        "vida": vida_max,
        "vida_max": vida_max,
        "cordura": cordura_max,
        "cordura_max": cordura_max,
        "estado_mental": calcular_estado_mental(cordura_max, vida_max),
        "inventario": inventario,
        "turno": 1,
        "reliquias": 0,
        "habitacion_actual": "vestibulo",
    }

    return jugador

def modificar_vida(jugador: dict, cantidad: int) -> int:
    """
    Modifica la vida de el jugador, y cambia el estado mental del jugador, 
    devuelve la vida modificada del jugador
    """
    jugador["vida"] = jugador["vida"] + cantidad

    if jugador["vida"] < 0:
        jugador["vida"] = 0
    elif jugador["vida"] > jugador["vida_max"]:
        jugador["vida"] = jugador["vida_max"]

    jugador["vida"] = jugador["vida"]
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])

    return jugador["vida"]

def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    """
    Modifica la cordura de el jugador, y cambia el estado mental del jugador.  
    Compara los niveles de cordura y devuelve la cordura modificada del jugador
    """
    if cantidad < 0:
        if tiene_luz == True:
            cantidad = int(cantidad / 2)
        if jugador["turno"] % 3 == 0:
            cantidad = cantidad - 4

    jugador["cordura"] = jugador["cordura"] + cantidad
    
    if jugador["cordura"] < 0:
        jugador["cordura"] = 0
    elif jugador["cordura"] > jugador["cordura_max"]:
        jugador["cordura"] = jugador["cordura_max"]

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return jugador["cordura"]

def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    """
    Agrega items a un jugador, pide item lo limpia y revisa de que no este vacio, 
    se encarga de revisar que el item no este repetido y si no es asi lo guarda al inventario 
    del jugador, devolvera un booleano.
    """
    item_limpio = item.strip().lower()
    devuelve = True

    if item_limpio == "":
        devuelve = False
    if len(jugador["inventario"]) >= limite:
        devuelve = False
    if item_limpio in jugador["inventario"]:
        devuelve = False
    
    if devuelve == True:
        jugador["inventario"].append(item_limpio)
    
    return devuelve

def eliminar_item(jugador: dict, item: str) -> bool:
    """
    Esta funcion se encarga de eliminar un item, busca de que exista el item 
    en el inventario del jugador y lo borra si lo encuentra, devolvera un boolano.
    """
    item_limpio = item.strip().lower()
    existe = False

    if item_limpio in jugador["inventario"]:
        jugador["inventario"].remove(item_limpio)
        existe = True

    return existe

def tiene_item(jugador: dict, item: str) -> bool:
    """
    Esta funcion se encarga de verificar de que exista un item en el
    inventario del jugador, devolvera un boolano
    """
    item_limpio = item.strip().lower()
    existe = False

    if item_limpio in jugador["inventario"]:
        existe = True

    return existe

def usar_item(jugador: dict, item: str) -> str:
    """
    Esta funcion usa los items, dara beneficios a los jugadores que tengan los
    items consumibles, los que no sean consumibles no cambiara nada.
    Devolvera un mensaje, elimanara el item usado y modificara la vida
    """
    item_limpio = item.strip().lower()

    if item_limpio == "botiquin":
        modificar_vida(jugador, 35)
        eliminar_item(jugador, item_limpio)
        mensaje = "Has usado un botiquin y haz obtenido 35 de vida"
    elif item_limpio == "amuleto":
        modificar_cordura(jugador, 30)
        eliminar_item(jugador, item_limpio)
        mensaje = "Has usado un amuleto y haz obtenido 30 de cordura"
    elif item_limpio == "vela_negra":
        modificar_cordura(jugador, 20)
        modificar_vida(jugador, 15)
        eliminar_item(jugador, item_limpio)
        mensaje = "Has usado una vela negra y haz obtenido 20 de cordura y 15 de vida"
    elif item_limpio == "tonico":
        modificar_vida(jugador, 20)
        modificar_cordura(jugador, 15)
        eliminar_item(jugador, item_limpio)
        mensaje = "Has usado el tonico y haz obtenido 20 de vida y 15 de cordura"
    else:
        mensaje = f"Este item llamdo '{item_limpio}' no es consumible."

    return mensaje

def esta_vivo(jugador: dict) -> bool:
    """
    Comprueba de que el jugador esta vivo, comparando vida y cordura con 0 
    devolvera si esta vivo en booleano
    """
    if jugador["vida"] > 0 and jugador["cordura"] > 0:
        vida = True
    else:
        vida = False   

    return vida

def obtener_estado_formateado(jugador: dict) -> str:
    """
    Funcion que obtiene los estados formateados, devuelve un panel 
    textual multilínea listo para imprimir por consola con el estado y los objetos.
    """
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"]) 

    return (
        f"Nombre: {jugador['nombre']}\n"
        f"Arquetipo: {jugador['arquetipo']}\n"
        f"Vida: {jugador['vida']}\{jugador['vida_max']}\n"
        f"Cordura: {jugador['cordura']}\{jugador['cordura_max']}\n"
        f"Estado Mental: {jugador['estado_mental']}\n"
        f"Turno: {jugador['turno']}\n"
        f"Reliquias: {jugador['reliquias']}\n"
        f"Habitación Actual: {jugador['habitacion_actual']}\n"
        f"Inventario: {jugador['inventario']}\n"
    )