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
        return "CATATONICO"
    elif cordura < 35 or (cordura < 50 and vida < 30) :
         return "PARANOICO"
    elif  cordura < 70 or vida < 45 :
            return "INQUIETO"
    else:
            return "ESTABLE"
                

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