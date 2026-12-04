"""Contiene las funciones para crear al jugador, gestionar su vida, cordura, inventario y consultar su estado actual."""

def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    """Crea un jugador con su nombre y arquetipo, asigna sus estadísticas e inventario inicial y devuelve un diccionario."""
    if (arquetipo == "ocultista"):
        max_vida = 85
        max_cordura = 120
        inventario = ["amuleto", "vela_negra"]
    elif (arquetipo == "medico"):
        max_vida = 100
        max_cordura = 100
        inventario = ["botiquin", "bisturi"]
    else:
        arquetipo = "detective"
        max_vida = 110
        max_cordura = 90
        inventario = ["linterna", "cuaderno"]
        
    estado_mental = calcular_estado_mental( max_cordura, max_vida)
    
    jugador = {"nombre" : nombre,
    "arquetipo" : arquetipo,
    "vida" : max_vida,
    "vida_max": max_vida,
    "cordura" : max_cordura,
    "cordura_max" : max_cordura,
    "estado_mental" : estado_mental,
    "inventario" : inventario,
    "turno" : 1,
    "reliquias" : 0,
    "habitacion_actual" : "vestibulo"
    }
    return jugador

def calcular_estado_mental(cordura: int, vida: int) -> str:
    """Comprueba los niveles de vida y cordura del jugador y devuelve su estado mental actual."""
    if (cordura <= 0) or (vida <= 0 ):
        estado_mental = "CATATONICO"
    elif (cordura < 35) or ((cordura < 50) and (vida < 30)):
        estado_mental = "PARANOICO"
    elif (cordura < 70) or (vida < 45):
        estado_mental = "INQUIETO"
    else:
        estado_mental = "ESTABLE"
    return estado_mental

def modificar_vida(jugador: dict, cantidad: int) -> int:
    """Aumenta o disminuye la vida del jugador respetando sus límites, actualiza su estado mental y devuelve la vida actual."""
    vida_actual = jugador["vida"] + (cantidad)
    if (vida_actual < 0 ):
        vida_actual = 0 
    elif (vida_actual > jugador["vida_max"]):
        vida_actual = jugador["vida_max"]
    jugador["vida"] = vida_actual
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"] , vida_actual)    
    return vida_actual

def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    """Aumenta o disminuye la cordura del jugador teniendo en cuenta la luz, el turno y sus límites, actualiza su estado mental y devuelve la cordura actual."""
    if (cantidad < 0 ):
        if (tiene_luz == True):
            cantidad = cantidad / 2 
            cantidad = int (cantidad)
        if (jugador ["turno"] % 3 == 0 ):
            cantidad = cantidad - 4
    jugador ["cordura"] = (jugador ["cordura"]) + cantidad 
    if (jugador ["cordura"] < 0 ):
        jugador ["cordura"] = 0
    elif(jugador ["cordura"] > jugador ["cordura_max"]):
        jugador ["cordura"] = jugador ["cordura_max"]
    
    jugador ["estado_mental"] = calcular_estado_mental(jugador ["cordura"], jugador ["vida"])
    return jugador ["cordura"]

def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    """Agrega un objeto al inventario del jugador si hay espacio y no está repetido, devolviendo True o False según el resultado."""
    resultado = False
    encontrado = False
    item = item.lower()
    for i in jugador["inventario"]:
        if (i == item):
            encontrado = True
    if (len(jugador["inventario"]) < limite) and (encontrado == False) and (len(item) > 0):
        jugador["inventario"].append(item)
        resultado = True 
    return resultado  

def eliminar_item(jugador: dict, item: str) -> bool:
    """Elimina un objeto del inventario del jugador si existe y devuelve True o False según el resultado."""
    encontrado = False
    for i in jugador["inventario"]:
        if (i == item):
            encontrado = True
    if (encontrado == True):
        jugador["inventario"].remove(item)
    return encontrado  

def tiene_item(jugador: dict, item: str) -> bool:
    """Comprueba si un objeto está en el inventario del jugador y devuelve True si existe o False si no existe."""
    item = item.lower()
    encontrado = False
    for i in jugador["inventario"]:
        if (i == item):
            encontrado = True
    return encontrado

def usar_item(jugador: dict, item: str) -> str:
    """Comprueba si el jugador tiene un objeto, aplica sus efectos si se puede consumir, lo elimina del inventario y devuelve un mensaje con el resultado."""
    item = item.lower()
    consumido = False
    mensaje = ""
    encontrado = tiene_item(jugador, item)
    if(encontrado == False):
        mensaje = "No se encontro el item en el inventario"
    else:
        if(item == "botiquin"):
            modificar_vida(jugador, cantidad = 35)
            consumido = True
        elif(item == "amuleto"):
            modificar_cordura(jugador, cantidad = 30)
            consumido = True
        elif(item == "vela_negra"):
            modificar_cordura(jugador, cantidad = 20)
            modificar_vida(jugador, cantidad = 15)
            consumido = True
        elif(item == "tonico"):
            modificar_vida(jugador, cantidad = 20)
            modificar_cordura(jugador, cantidad = 15)
            consumido = True
        else:
            mensaje = "El item seleccionado no es consumible"
    if(consumido == True):
        eliminar_item(jugador, item)
        mensaje = "El item se consumio correctamente"
    return mensaje

def esta_vivo(jugador: dict) -> bool:
    """Comprueba la vida y la cordura del jugador y devuelve True si sigue vivo o False en caso contrario."""
    if jugador["vida"] <= 0 or jugador["cordura"] <= 0:
        vivo = False
    else:
        vivo = True
    return vivo

def obtener_estado_formateado(jugador: dict) -> str:
    """Obtiene los datos del jugador, calcula su estado mental actual y devuelve toda la información en un texto ordenado."""
    nombre = jugador["nombre"]
    arquetipo = jugador["arquetipo"]
    vida = jugador["vida"]
    vida_max = jugador["vida_max"]
    cordura = jugador["cordura"]
    cordura_max = jugador["cordura_max"]
    estado_mental = calcular_estado_mental(cordura, vida)
    inventario = jugador["inventario"]

    estado = f"Nombre: {nombre}\n"
    estado += f"Arquetipo: {arquetipo}\n"
    estado += f"Vida: {vida}/{vida_max}\n"
    estado += f"Cordura: {cordura}/{cordura_max}\n"
    estado += f"Estado mental: {estado_mental.upper()}\n"
    estado += f"Inventario: {inventario}"
    return estado