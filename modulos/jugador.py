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
    jugador["vida"] = jugador["vida"] + cantidad

    if jugador["vida"] < 0:
        jugador["vida"] = 0
    elif jugador["vida"] > jugador["vida_max"]:
        jugador["vida"] = jugador["vida_max"]

    jugador["vida"] = jugador["vida"]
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

'''
agregar_item(jugador: dict, item: str, limite: int = 4) -> bool
Limpia el nombre a minúsculas. Si len(inventario) < limite, 
el ítem no está ya en la mochila y no es vacío,
lo añade y retorna True; en caso contrario retorna False.
'''

def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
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

'''
eliminar_item(jugador: dict, item: str) -> bool
Retira el ítem si existe en la mochila y retorna True; si no está, retorna False.
'''

def eliminar_item(jugador: dict, item: str) -> bool:
    item_limpio = item.strip().lower()
    existe = False

    if item_limpio in jugador["inventario"]:
        jugador["inventario"].remove(item_limpio)
        existe = True

    return existe

'''
tiene_item(jugador: dict, item: str) -> bool
Retorna True si el ítem (en minúsculas) se encuentra en el inventario.
'''

def tiene_item(jugador: dict, item: str) -> bool:
    item_limpio = item.strip().lower()
    existe = False

    if item_limpio in jugador["inventario"]:
        existe = True

    return existe

'''
usar_item(jugador: dict, item: str) -> str
Aplica el beneficio de consumibles y lo retira de la mochila: 
    "botiquin": +35 Vida.
    "amuleto": +30 Cordura.
    "vela_negra": +20 Cordura y +15 Vida.
    "tonico": +20 Vida y +15 Cordura.
Si el objeto no está o no es consumible, devuelve un mensaje de error sin consumirlo.   
'''

def usar_item(jugador: dict, item: str) -> str:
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

'''
esta_vivo(jugador: dict) -> bool
Retorna True si y solo si vida > 0 y cordura > 0.
'''

def esta_vivo(jugador: dict) -> bool:

    if jugador["vida"] > 0 and jugador["cordura"] > 0:
        vida = True
    else:
        vida = False   

    return vida

'''
obtener_estado_formateado(jugador: dict) -> str
Devuelve un panel textual multilínea listo para imprimir por consola con el estado y los objetos.
'''

def obtener_estado_formateado(jugador: dict) -> str:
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