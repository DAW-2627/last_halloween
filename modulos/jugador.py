
jugador = {"nombre": "",
            "arquetipo": "", 
            "vida": 0, 
            "vida_max": 0,
            "cordura": 0, 
            "cordura_max": 0,
            "estado_mental": "", 
            "inventario": [], 
            "turno": 0, 
            "reliquias": 0, 
            "habitacion_actual": ""
            }

arquetipos = {
    "detective": {"vida_max": 110, "cordura_max": 90, "inventario": ["linterna", "cuaderno"]},
    "ocultista": {"vida_max": 85, "cordura_max": 120, "inventario": ["amuleto", "vela_negra"]},
    "medico": {"vida_max": 100, "cordura_max": 100, "inventario": ["botiquin", "bisturi"]},
}

def calcular_estado_mental(cordura: int, vida: int) -> str:

    if cordura <= 0 or vida <= 0:
        estado_mental = "CATATONICO"

    elif cordura < 35 or (cordura < 50 and vida < 30):
        estado_mental = "PARANOICO"

    elif cordura < 70 or vida < 45:
        estado_mental = "INQUIETO"

    else:
        estado_mental = "ESTABLE"

    return estado_mental

def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    '''
    esta funcion usa el diccionario previamente creado y hace una copia para el personaje nuevo
    modificando la copia y no el original'''
    if arquetipo not in arquetipos:
        arquetipo = "detective"

    nuevo_jugador = jugador.copy()

    nuevo_jugador["nombre"] = nombre
    nuevo_jugador["arquetipo"] = arquetipo
    nuevo_jugador["turno"] = 1
    nuevo_jugador["habitacion_actual"] = "vestibulo"
    nuevo_jugador["inventario"] = arquetipos[arquetipo]["inventario"].copy()
    nuevo_jugador["cordura_max"] = arquetipos[arquetipo]["cordura_max"]
    nuevo_jugador["cordura"] = arquetipos[arquetipo]["cordura_max"]
    nuevo_jugador["vida_max"] = arquetipos[arquetipo]["vida_max"]
    nuevo_jugador["vida"] = arquetipos[arquetipo]["vida_max"]
    nuevo_jugador["estado_mental"] = calcular_estado_mental(
        nuevo_jugador["cordura"], nuevo_jugador["vida"]
    )
    return nuevo_jugador

def modificar_vida(jugador: dict, cantidad: int) -> int:
    '''
    Esta funcion modifica la vida basandose en los valores del diccionario ya creado
    acota la vida entre 0 y su vida maxima dependiendo del arquetipo
    '''
    vida = jugador["vida"] 
    vida_max = jugador["vida_max"]
    nueva_vida = vida + cantidad
    if nueva_vida <= 0:
       nueva_vida=0 
    if nueva_vida >= vida_max:
        nueva_vida= vida_max 
    jugador["vida"] = nueva_vida
    nuevo_estado_mental = calcular_estado_mental(jugador["cordura"],jugador["vida"])
    jugador["estado_mental"]=nuevo_estado_mental
    return nueva_vida

def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    '''esta funcion calcula la modificacion de cordura basado en el diccionario creado
    y en parametros especificos'''

    cordura = jugador["cordura"]
    cordura_maxima = jugador["cordura_max"]
    if cantidad <0 and tiene_luz == True:
        cantidad= (int(cantidad/2))
    if (jugador["turno"] % 3) == 0  and cantidad <0:
        cantidad = cantidad - 4
    nueva_cordura = cordura + cantidad 
    if nueva_cordura <=0:
        nueva_cordura = 0
    if nueva_cordura >= cordura_maxima:
        nueva_cordura = cordura_maxima
    jugador["cordura"]=nueva_cordura 
    nuevo_estado_mental = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    jugador["estado_mental"] = nuevo_estado_mental 
    return nueva_cordura

def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    '''
    esta funcion recibe un item, limpia el texto y comprueba si ya esta en la mochila y si
    el texto no esta vacio, luego de eso lo agrega o no'''
    clean_item = item.lower().strip()
    if len(jugador["inventario"]) < limite and clean_item not in jugador["inventario"] and clean_item != "":
        jugador["inventario"].append(clean_item)
        return True
    else:
        return False

def eliminar_item(jugador: dict, item: str) -> bool:
    '''
    esta funcion comprueba si hay un item en la mochila y lo elimina, si no hay no elimina nada'''
    clean_item = item.lower().strip()
    if clean_item in jugador["inventario"]:
        jugador["inventario"].remove(clean_item)
        return True 
    else :
        return False 

def tiene_item(jugador: dict, item: str) -> bool:
    '''
    Esta funcion limpia el texto recibido y comprueba que este en el diccionario'''
    clean_item = item.lower().strip()
    return clean_item in jugador ["inventario"]

consumibles = {
    "botiquin":35,
    "amuleto":30,
    "vela_negra": (20, 15),
    "tonico": (15, 20) 
}

def usar_item(jugador: dict, item: str) -> str:
    clean_item = item.lower().strip()
    if clean_item in jugador["inventario"]:
        if clean_item not in consumibles:
            return f"El item {clean_item} no se puede consumir" 
    else:
        return f"El item {clean_item} no se encuentra en tu inventario" 
    efecto = consumibles[clean_item]
    if isinstance(efecto, tuple):
        vida, cordura = efecto
        modificar_vida(jugador, vida)
        modificar_cordura(jugador, cordura)
    elif clean_item == "amuleto":
        modificar_cordura(jugador, efecto)
    else:
        modificar_vida(jugador, efecto)

    eliminar_item(jugador, clean_item)
    return f"Has usado {clean_item}"

def esta_vivo(jugador: dict) -> bool:

    vida = jugador ["vida"]
    cordura = jugador ["cordura"]

    if vida > 0 and cordura > 0:
        return True 
    else:
        return False 


def obtener_estado_formateado(jugador: dict) -> str:
    nombre = jugador["nombre"]
    estado = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    inventario = jugador["inventario"]

    panel = f"""
    ================================
       ESTADO DEL JUGADOR
    ================================
    Nombre: {nombre}
    Estado mental: {estado}
    
    Objetos:
    {", ".join(inventario) if inventario else "Mochila vacía"}
    ================================
    """
    return panel
    