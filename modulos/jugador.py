def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:

    vida_max = 110
    cordura_max = 90 
    inventario = ["linterna", "cuaderno"]
   
    if arquetipo == "ocultista":
        vida_max = 85
        cordura_max = 120 
        inventario = ["amuleto", "vela_negra"]
    
    if arquetipo == "medico":
        vida_max = 100
        cordura_max = 100 
        inventario = ["botiquin", "bisturi"]

    if arquetipo not in ["detective", "ocultista", "medico"]:
        arquetipo = "detective"
    
    jugador = {
        "nombre": nombre, 
        "arquetipo": arquetipo,
        "turno": 1,
        "reliquias": 0,
        "habitacion_actual": "vestibulo",
        "vida": vida_max,
        "vida_max": vida_max,
        "cordura": cordura_max,
        "cordura_max": cordura_max,
        "estado_mental": "ESTABLE",
        "inventario": inventario,
    }
    return jugador


def calcular_estado_mental(cordura: int, vida: int) -> str :
    if cordura <= 0 or vida <= 0 :
        estado_mental =  "CATATONICO"
    elif cordura < 35 or (cordura < 50 and vida < 30) :
        estado_mental =  "PARANOICO"
    elif  cordura < 70 or vida < 45 :
        estado_mental =  "INQUIETO"
    else:
        estado_mental = "ESTABLE"
    return estado_mental            

def modificar_vida(jugador: dict, cantidad: int) -> int:
    vida = jugador["vida"] + cantidad 

    if vida < 0 :
        vida = 0 
    elif vida > jugador["vida_max"]:
        vida = jugador["vida_max"]
    
    jugador["vida"] = vida
    
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], vida)
    return vida

def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    cordura = jugador["cordura"]

    if cantidad < 0:
        if tiene_luz == True:
             cantidad = int(cantidad/2)
        if jugador["turno"] % 3 == 0:
             cantidad = cantidad - 4

    cordura = cordura + cantidad

    if cordura > jugador["cordura_max"]:
        cordura = jugador["cordura_max"]
    elif cordura < 0 :
         cordura = 0

    jugador["cordura"] = cordura 
    jugador["estado_mental"] = calcular_estado_mental(cordura, jugador["vida"])## actualiza estado_mental y devuelve el nuevo valor.

    return cordura

def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    item =  item.strip().lower()
    usar_item = True

    if item == "":
        usar_item =  False
    if len(jugador["inventario"]) >= limite :
        usar_item = False   
    if item in jugador["inventario"] :
        usar_item = False 
    if usar_item == True:        
        jugador["inventario"].append(item)     
   
    return usar_item

def eliminar_item(jugador: dict, item: str) -> bool:
    item = item.lower()
    eliminado = False
    if item in jugador["inventario"]:
        jugador["inventario"].remove(item)
        eliminado = True  
    return eliminado

def tiene_item(jugador: dict, item: str) -> bool:
    item = item.lower()
    tiene = False

    if item in jugador["inventario"]:
        tiene = True
    return tiene

def usar_item(jugador: dict, item: str) -> str:
    item = item.strip().lower()
    mensaje = "Objeto no encontrado o no es consumible"
    usado = False
    if item in jugador["inventario"]:
        if item == "botiquin":
            jugador["vida"] += 35
            usado = True
        elif item == "amuleto":
            jugador["cordura"] += 30
            usado = True
        elif item == "vela_negra":
            jugador["vida"] += 15     
            jugador["cordura"] += 20
            usado = True
        elif item == "tonico":
            jugador["vida"] += 20        
            jugador["cordura"] += 15  
            usado = True

    if item not in jugador["inventario"]:
        mensaje = "No se puede consumir el objeto, no existe en la lista de inventario"
    if usado == True:
        jugador["inventario"].remove(item)

    calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return mensaje 
        

def esta_vivo(jugador: dict) -> bool:
    esta_vivo = False
    if jugador["vida"] > 0 and jugador["cordura"] > 0:
        esta_vivo = True

    return esta_vivo

def obtener_estado_formateado(jugador: dict) -> str:
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    resultado_jugador =f""" 
***FORMACIÓN Y RESULTADOS DEL JUGADOR***
nombre: {jugador["nombre"]}
arquetipo: {jugador["arquetipo"]}
turno: {jugador["turno"]},
reliquias: {jugador["reliquias"]},
habitacion_actual: {jugador["habitacion_actual"]},
vida: {jugador["vida"]},
vida_max: {jugador["vida_max"]},
cordura: {jugador["cordura"]},
cordura_max: {jugador["cordura_max"]},
estado_mental: {jugador["estado_mental"]}
inventario: {jugador["inventario"]}
"""
    return resultado_jugador