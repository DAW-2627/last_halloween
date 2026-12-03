'''
Estados Mentales (calcular_estado_mental(cordura: int, vida: int) -> str):
    "CATATONICO": Si cordura <= 0 o vida <= 0.
    "PARANOICO": Si no está catatónico y cordura < 35, o 
    simultáneamente cordura < 50 y vida < 30.
    "INQUIETO": Si no cumple lo anterior y cordura < 70 o vida < 45.
    "ESTABLE": En cualquier otro caso.
'''

def calcular_estado_mental(cordura: int, vida: int) -> str:
    estado_mental = "ESTABLE"
    if cordura <= 0 or vida <= 0:
        estado_mental = "CATATONICO"
    elif cordura < 35 or (cordura < 50 and vida < 30):
        estado_mental = "PARANOICO"
    elif cordura < 70 or vida < 45:
        estado_mental = "INQUIETO"
    return estado_mental
    
'''
crear_jugador(nombre: str, arquetipo: str = "detective") -> dict
Inicializa el diccionario con turno en 1, reliquias en 0, habitación en "vestibulo" y estado mental calculado.
'''

def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    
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

'''
modificar_vida(jugador: dict, cantidad: int) -> int
Suma/resta vida acotando estrictamente en [0, vida_max]. 
Actualiza estado_mental y devuelve el nuevo valor.
'''

def modificar_vida(jugador: dict, cantidad: int) -> int:
    modificacion_vida = jugador["vida"] + cantidad

    if modificacion_vida < 0:
        modificacion_vida = 0
    elif modificacion_vida > jugador["vida_max"]:
        modificacion_vida = jugador["vida_max"]

    jugador["vida"] = modificacion_vida
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])

    return jugador["vida"]

'''
modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int
Si cantidad < 0 (pérdida mental): 
    a. Si tiene_luz es True, la pérdida se reduce a 
    la mitad entera truncada hacia cero (int(cantidad / 2)).
    b. Si jugador["turno"] es múltiplo de 3 (la Hora Bruja), la pérdida 
    se agrava con 4 puntos de daño psíquico adicionales. Acota la cordura 
    en [0, cordura_max], actualiza estado_mental y devuelve el nuevo valor.
'''

def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    return "Nueva funcion"