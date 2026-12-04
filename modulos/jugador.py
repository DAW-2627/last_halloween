"""
Vamos a crear un diccionario con la informacion de los ARQUETIPOS 
"""
ARQUETIPOS = {"detective": {"vida_max": 110,"cordura_max": 90,"inventario": ["linterna", "cuaderno"],},
    "ocultista": {"vida_max": 85,"cordura_max": 120,"inventario": ["amuleto", "vela_negra"],},
    "medico": {"vida_max": 100,"cordura_max": 100,"inventario": ["botiquin", "bisturi"],},
}


USAR_ITEMS = {"botiquin":{"vida":35, "cordura":0},"amuleto": {"vida": 0,"cordura":30}, "vela_negra": {"cordura":20, "vida":15}, "tonico": {"vida":20, "cordura": 15}
}


def calcular_estado_mental(cordura: int, vida: int) -> str:
    """
    Calcular el estado mental del jugador mendiante el nivel de cordura y la cantida de vida
    """
    if cordura <= 0 or vida <= 0:
        return "CATATONICO"
    elif  cordura <50 and vida <30 or cordura < 35:
        return "PARANOICO"
    elif cordura <70 or vida <45:
        return "INQUIETO"
    else:
        return "ESTABLE"
    

def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    """
    funcion para crear al jugador, definir sus estadisticas y definir el "detective"
    """
    if arquetipo not in ARQUETIPOS:
        arquetipo = "detective"
    jugador = ARQUETIPOS[arquetipo]

    personaje = {"nombre": nombre, "arquetipo": arquetipo, "vida": jugador["vida_max"], "vida_max": jugador["vida_max"], "cordura": jugador["cordura_max"], 
    "cordura_max": jugador["cordura_max"], "estado_mental": (calcular_estado_mental(jugador["cordura_max"],jugador["vida_max"])), "inventario": list(jugador["inventario"]), 
    "turno": 1, "reliquias": 0, "habitacion_actual": "vestibulo"
    }
    return personaje


def modificar_vida(jugador: dict, cantidad: int) -> int:
    """
    Sumar o restar la vida del jugador sin que sea < 0 o > "vida Max", tambien actualizar su estado mental y devolver el nuevo valor
    """
    jugador["vida"] += cantidad
    if jugador["vida"] < 0:
        jugador["vida"] = 0
    if jugador["vida"] > jugador["vida_max"]:
        jugador["vida"] = jugador["vida_max"]
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"],jugador["vida"])
    return jugador["vida"]


def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    """
    Si la cantidad < 0 (perdida mental), si el jugador tiene luz es true la perdida de cordura se reduce a la mitad
    entera truncada hacia 0, si el turno del jugador es un un multiplo de 3 (la hora bruja), la perdida se agrava 
    con + 4 de daño psiquico aidcional. Acotar la cordura en [0,codura_max], actualizar estado mental y devolver el valor.
    """
    if cantidad < 0:
        if tiene_luz:
            cantidad = int(cantidad/2)
        if jugador["turno"] % 3 == 0:
            cantidad -= 4
    
    if jugador["cordura"] < 0:
        jugador["cordura"] = 0
    
    jugador["cordura"] += cantidad
    
    if jugador["cordura"] > jugador["cordura_max"]:
        jugador["cordura"] = jugador["cordura_max"]
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"],jugador["vida"])
    return jugador["cordura"]


def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    """
    Limpiar el item y pasarlo a minuscula, si coges el item del inventario, el item ya no esta en la 
    mochila y no es vacio, lo añadre y regresa True, en caso contrario regresar False.
    """
    limpiar_item = item.strip().lower()

    mochila = jugador["inventario"]

    if not limpiar_item or len(mochila) >= limite or limpiar_item in mochila:
        verificado = False
    else:
        mochila.append(limpiar_item)
        jugador["inventario"]
        verificado = True
    return verificado


def eliminar_item(jugador: dict, item: str) -> bool:
    """
    vamos a limpiar la variable item, luego vamos a retirar el item si existe en la mochila y regrear un True,
    si el item no esta en la mochila, regresar False.
    """
    item = item.strip().lower()

    if item in jugador["inventario"]:
        jugador["inventario"].remove(item)
        verificado = True
    else:
        verificado = False
    return verificado


def tiene_item(jugador: dict, item: str) -> bool:
    """
    Limpiar la palabra item, si item esta en el inventerio del jugador regresar un true
    """
    item = item.strip().lower()
    tiene_item = False
    if item in jugador["inventario"]:
        tiene_item = True
    return tiene_item


def usar_item(jugador: dict, item: str) -> str:
    """
    limpiar item, si el jugador no tiene el item en la mochila, dar una aviso sin consumir el item, si tiene el item pero no esta se puede usar, enviar otro aviso.
    si lo tiene y se puede usar modificar vida o cordura depende del item utilizado,enviar mensaje de que ha usado el item.
    """
    item = item.strip().lower()

    if not tiene_item(jugador, item):
        escribir = f"No tienes {item} en tu mochila"
    elif item not in USAR_ITEMS:
        escribir = f"{item}: No se puede utilizar"
    else:
        efecto = USAR_ITEMS[item]
        modificar_vida(jugador, efecto["vida"])
        modificar_cordura(jugador, efecto["cordura"])
        eliminar_item(jugador, item)
        escribir = f"Has utilziado{item}"
    return escribir 


def esta_vivo(jugador: dict) -> bool:
    """
    verificar si la vida del jugar es mayor a 0 y la cordura es mayor a 0, devolver un true
    """
    vivo = False
    if jugador["vida"] > 0 and jugador["cordura"] > 0:
        vivo = True
    return vivo


def obtener_estado_formateado(jugador: dict) -> str:
    """
    Devolver un panel textual con las estadisticas del jugar y sus itemns en la mochila
    """
    texto = f"""*** Nombre: {jugador['nombre']}*** 
    Vida: {jugador['vida']} 
    Cordura: {jugador['cordura']} 
    Estado: {calcular_estado_mental(jugador['cordura'],jugador['vida'])} 
    Mochila: {jugador['inventario']} """
    return texto