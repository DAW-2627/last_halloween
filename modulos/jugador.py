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

""""
def modificar_vida(jugador: dict, cantidad: int) -> int:
def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:



def calcular_estado_mental(cordura: int, vida: int) -> int :
    
    
   """

