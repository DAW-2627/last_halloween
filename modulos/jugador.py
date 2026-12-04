

def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    """
    Inicializa el personaje del jugador y asigna el arquetipo con sus atributos correspondientes.
    """

    jugador = {
        "nombre": str, 
        "arquetipo": str,
        "vida": int,
        "vida_max": int,
        "cordura": int,
        "cordura_max": int,
        "estado_mental": str,
        "inventario": list,
        "turno": int,
        "reliquias": int,
        "habitacion_actual": str, 
    }

    if arquetipo == "detective": 
        jugador["nombre"] = nombre
        jugador["arquetipo"] = arquetipo
        jugador["vida_max"] = 110
        jugador["vida"] = jugador["vida_max"]
        jugador["cordura_max"] = 90
        jugador["cordura"] = jugador["cordura_max"]
        jugador["estado_mental"] = ""
        jugador["inventario"] = ["linterna", "cuaderno"]
        jugador["turno"] = 1
        jugador["reliquias"] = 0
        jugador["habitacion_actual"] = "vestibulo"
        jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])


    elif arquetipo == "ocultista":
        jugador["nombre"] = nombre
        jugador["arquetipo"] = arquetipo
        jugador["vida_max"] = 85
        jugador["vida"] = jugador["vida_max"]
        jugador["cordura_max"] = 120
        jugador["cordura"] = jugador["cordura_max"]
        jugador["estado_mental"] = ""
        jugador["inventario"] = ["amuleto", "vela_negra"]
        jugador["turno"] = 1
        jugador["reliquias"] = 0
        jugador["habitacion_actual"] = "vestibulo"
        jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])


    elif arquetipo == "medico":
        jugador["nombre"] = nombre
        jugador["arquetipo"] = arquetipo
        jugador["vida_max"] = 100
        jugador["vida"] = jugador["vida_max"]
        jugador["cordura_max"] = 100
        jugador["cordura"] = jugador["cordura_max"]
        jugador["estado_mental"] = ""
        jugador["inventario"] = ["botiquin", "bisturi"]
        jugador["turno"] = 1
        jugador["reliquias"] = 0
        jugador["habitacion_actual"] = "vestibulo"
        jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])


    else:
        jugador["nombre"] = nombre
        jugador["arquetipo"] = "detective"
        jugador["vida_max"] = 110
        jugador["vida"] = jugador["vida_max"]
        jugador["cordura_max"] = 90
        jugador["cordura"] = jugador["cordura_max"]
        jugador["estado_mental"] = ""
        jugador["inventario"] = ["linterna", "cuaderno"]
        jugador["turno"] = 1
        jugador["reliquias"] = 0
        jugador["habitacion_actual"] = "vestibulo"
        jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])


    return jugador


def calcular_estado_mental(cordura: int, vida: int) -> str:
    """
    Crea los diferentes "Estados Mentales" del jugador y establece las condiciones de los mismos.
    """

    if cordura <= 0 or vida <= 0:
        return "CATATONICO"
    
    elif cordura < 35 or cordura < 50 and vida < 30:
        return "PARANOICO"
        
    elif cordura < 70 or vida < 45:
        return "INQUIETO"

    else: 
        return "ESTABLE"
        

def modificar_vida(jugador: dict, cantidad: int) -> int:
    """
    Crea la capacidad de añadir o restar vida al jugador acotando un minimo y un maximo y 
    actualiza el "Estado Mental" en funcion de esta. 
    """
    
    jugador["vida"] += cantidad
     
    if jugador["vida"] > jugador["vida_max"]: 
        jugador["vida"] = jugador["vida_max"]

    elif jugador["vida"] < 0: 
        jugador["vida"] = 0

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    
    return jugador["vida"]


def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    """
    Crea la capacidad de añadir o restar cordura al jugador, acotando un minimo y un maximo y
    actualiza el "Estado Mental" en funcion de esta. 
    """
    
    if cantidad < 0:
        if tiene_luz == True:
            cantidad = int(cantidad/2)
        if jugador["turno"] %3 == 0:
            cantidad -= 4
    
    jugador["cordura"] += cantidad 

    if jugador["cordura"] > jugador["cordura_max"]: 
            jugador["cordura"] = jugador["cordura_max"]
        
    elif jugador["cordura"] < 0: 
            jugador["cordura"] = 0

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])

    return jugador["cordura"]


def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool: 
    """
    Permite añadir objetos al inventario del jugador. 
    """
    
    item = item.strip().lower()
    if len(jugador["inventario"]) < limite:
        for objeto in jugador["inventario"]:
            if objeto != item and item != "": 
                jugador["inventario"].append(item)
                return True
    else:
        return False


def tiene_item(jugador: dict, item: str) -> bool:
    """
    Comprueba si el jugador tiene el item en el inventario.
    """
    
    item = item.strip().lower()
    if item in jugador["inventario"]:
        return True


def eliminar_item(jugador: dict, item: str) -> bool:
    """
    Comprueba si el jugador tiene el item en el inventario y lo retira del inventario.
    """
    item = item.strip().lower()
    if item in jugador["inventario"]:
            jugador["inventario"].remove(item)
            return True 
    else:
        return False


def usar_item(jugador: dict, item: str) -> str:
    """
    Aplica el efecto del item y lo retira del inventario del jugador.
    """ 
    
    try: 
        if item == "botiquin":
            jugador["vida"] += 35
            jugador["inventario"].remove("botiquin")

        if item == "amuleto":
            jugador["cordura"] += 30
            jugador["inventario"].remove("amuleto")

        if item == "vela_negra":
            jugador["vida"] += 15
            jugador["cordura"] += 20
            jugador["inventario"].remove("vela_negra")

        if item == "tonico":
            jugador["vida"] += 20
            jugador["cordura"] += 15
            jugador["inventario"].remove("tonico")

    except ValueError:
        return "El objeto no está en el inventario."


def esta_vivo(jugador: dict) -> bool:
    """
    Comprueba si el jugador tiene el valor de vida y el valor de cordura por encima de 0.
    """

    if jugador["vida"] > 0 and jugador["cordura"] > 0: 
        return True 
    else:
        return False


def obtener_estado_formateado(jugador: dict) -> str: 
    """
    Imprime en pantalla el nombre, el estado mental y los objetos del jugador.
    """

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return (
        f"Nombre: {jugador['nombre']}\n"
        f"Estado mental: {jugador['estado_mental']}\n"
        f"Inventario: {jugador['inventario']}"
    )
















