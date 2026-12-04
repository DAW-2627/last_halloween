def calcular_estado_mental(cordura: int, vida: int) -> str:    
    estado=""
    if cordura <= 0 or vida <= 0:
        estado = "CATATONICO"
    elif cordura < 35 or (cordura < 50 and vida < 30):
        estado = "PARANOICO"
    elif cordura < 70 or vida < 45:
        estado = "INQUIETO"
    else:
        estado = "ESTABLE"
    return estado

def sacar_arquetipo(arquetipo: str) -> dict:
    arquetipo = arquetipo.lower()
    arquetipos = {
        "detective": {"vida": 110, "cordura": 90, "inventario": ["linterna", "cuaderno"]},
        "ocultista": {"vida": 85, "cordura": 120, "inventario": ["amuleto", "vela negra"]},
        "medico": {"vida": 100, "cordura": 100, "inventario": ["botiquin", "bisturi"]}}
    arquetipo = arquetipos.get(arquetipo, arquetipos["detective"])
    return arquetipo

def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    personaje={"nombre": "", "arquetipo": "", "vida": 100, "vida_max": 100,
           "cordura": 100, "cordura_max": 100, "estado_mental": "ESTABLE", "inventario": [], 
           "turno": 0, "reliquias": 0, "habitacion_actual": ""}
    stats = sacar_arquetipo(arquetipo)
    estado_mental = calcular_estado_mental(stats["cordura"], stats["vida"])
    if arquetipo not in ["detective", "ocultista", "medico"]:
        arquetipo = "detective"
    personaje["nombre"]=nombre
    personaje["arquetipo"]=arquetipo
    personaje["vida"]=stats["vida"]
    personaje["vida_max"]=stats["vida"]
    personaje["cordura"]=stats["cordura"]
    personaje["cordura_max"]=stats["cordura"]
    personaje["estado_mental"]=estado_mental
    personaje["inventario"]=stats["inventario"]
    personaje["turno"]=1
    personaje["reliquias"]=0
    personaje["habitacion_actual"]="vestibulo"
    return personaje

def modificar_vida(personaje: dict, cantidad: int) -> int:
    personaje["vida"] += cantidad
    if personaje["vida"] > personaje["vida_max"]:
        personaje["vida"] = personaje["vida_max"]
    if personaje["vida"] < 0:
        personaje["vida"] = 0
    personaje["estado_mental"] = calcular_estado_mental(personaje["cordura"], personaje["vida"])
    return personaje["vida"]

def modificar_cordura(personaje: dict, cantidad: int, tiene_luz: bool = False) -> int:
    if tiene_luz==True:
        cantidad = int(cantidad / 2)
    if cantidad<0 and personaje["turno"]==(3 or 6 or 9 or 12):
        cantidad -=4
    personaje["cordura"] += cantidad
    if personaje["cordura"] > personaje["cordura_max"]:
        personaje["cordura"] = personaje["cordura_max"]
    if personaje["cordura"] < 0:
        personaje["cordura"] = 0
    personaje["estado_mental"] = calcular_estado_mental(personaje["cordura"], personaje["vida"])
    return personaje["cordura"]

def agregar_item(personaje: dict, item: str, limite: int = 4) -> bool:
    resultado = False
    item = item.lower()
    if (len(personaje["inventario"]) < limite) and (item not in personaje["inventario"]) and (item != ""):
        personaje["inventario"].append(item)
        resultado = True
    return resultado

def eliminar_item(personaje: dict, item: str) -> bool:
    resultado = False
    item = item.lower()
    if item in personaje["inventario"]:
        personaje["inventario"].remove(item)
        resultado = True
    return resultado

def tiene_item(personaje: dict, item: str) -> bool:
    item = item.lower()
    return item in personaje["inventario"]

def usar_item(personaje: dict, item: str) -> str:
    resultado = ""
    item=item.lower()
    if (item not in personaje["inventario"]) or (item not in ("botiquin", "amuleto", "vela negra", "tonico")):
        print("No puedes consumir ese objeto o no lo tienes en el inventario.")
    else:
        if item == "botiquin" and item in personaje["inventario"]:
            modificar_vida(personaje, 35)
            print("Has usado el botiquin, recuperas 35 puntos de vida.")
        elif item == "amuleto" and item in personaje["inventario"]:
            modificar_cordura(personaje, 30)
            print("Has usado el amuleto, recuperas 30 puntos de cordura.")
        elif item == "vela negra" and item in personaje["inventario"]:
            modificar_cordura(personaje, 20)
            modificar_vida(personaje, 15)
            print("Has usado la vela negra, recuperas 20 puntos de cordura y 15 puntos de vida.")
        elif item == "tonico" and item in personaje["inventario"]:
            modificar_cordura(personaje, 15)
            modificar_vida(personaje, 20)
            print("Has usado el tónico, recuperas 15 puntos de cordura y 20 puntos de vida.")
        eliminar_item(personaje, item)

def esta_vivo(personaje: dict) -> bool:
    return personaje["vida"] > 0 and personaje["cordura"] > 0

def obtener_estado_formateado(personaje: dict) -> str:
    objetos=personaje.get("inventario", [])
    personaje["estado_mental"]=calcular_estado_mental(personaje["cordura"], personaje["vida"])
    estado=f"nombre: {personaje['nombre']}, Arquetipo: {personaje['arquetipo']}\nVida: {personaje['vida']}, Cordura: {personaje['cordura']}, estado mental: {personaje['estado_mental']}\nTurno: {personaje['turno']}, Reliquias: {personaje['reliquias']}, Habitación Actual: {personaje['habitacion_actual']}\nInventario: {objetos}"
    return estado

