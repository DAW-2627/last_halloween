def calcular_estado_mental(cordura: int, vida: int) -> str:
    """
    Esta funcion lo que hace es actualizar el estado mental del jugador, teniendo
    en cuenta la vida y la cordura que tiene en un momento indicado.
    """

    resultado = ""
    
    if cordura <= 0 or vida <= 0:
        resultado = "CATATONICO"
    elif cordura < 35 or (cordura < 50 and vida < 30):
        resultado = "PARANOICO"
    elif cordura < 70 or vida < 45:
        resultado = "INQUIETO"
    else:
        resultado = "ESTABLE"
    return resultado



def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    """
    Esta funcion es esencial, y se usa para crear el diccionario con la ficha
    de las estadisticas del jugador. Esta esta pensada para almacenar los datos, no
    para mostrarlos de forma estetica al jugador.
    """
    
    arquetipo_limpio = arquetipo.strip().lower()
    if arquetipo_limpio == "detective":
        vida_max = 110
        cordura_max = 90
        inventario = ["linterna", "cuaderno"]
    elif arquetipo_limpio == "ocultista":
        vida_max = 85
        cordura_max = 120
        inventario = ["amuleto", "vela_negra"]
    elif arquetipo_limpio == "medico":
        vida_max = 100
        cordura_max = 100
        inventario = ["botiquin", "bisturi"]
    else:
        arquetipo_limpio = "detective"
        vida_max = 110
        cordura_max = 90
        inventario = ["linterna", "cuaderno"]

    estado_mental = calcular_estado_mental(cordura_max, vida_max)
    return {
        "nombre": nombre.strip(),
        "arquetipo": arquetipo_limpio,
        "vida": vida_max,
        "vida_max": vida_max,
        "cordura": cordura_max,
        "cordura_max": cordura_max,
        "estado_mental": estado_mental,
        "inventario": inventario,
        "turno": 1,
        "reliquias": 0,
        "habitacion_actual": "vestibulo"
    }





def modificar_vida(jugador: dict, cantidad: int) -> int:
    """
    Esta funcion se usa para modificar la vida del jugador. Se llama cuando
    El jugador pierde vida contra un monstruo, o cuando se cura usando items.
    """
    vida_final = jugador["vida"] + cantidad
    if vida_final < 0:
        vida_final = 0
    elif vida_final > jugador["vida_max"]:
        vida_final = jugador["vida_max"]
    jugador["vida"] = vida_final
    
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return jugador["vida"]




def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    """
    Esta funcion se usa para hacer cambios en la cordura del jugador, teniendo en cuenta
    que hay situaciones con cambios variables como tener tener luz o estar en la hora bruja.
    """

    if cantidad < 0:
        if tiene_luz == True:
            cantidad = int(cantidad/2)
        if jugador["turno"] % 3 == 0:
            cantidad = cantidad - 4
    nueva_cordura = jugador["cordura"] + cantidad
    if nueva_cordura < 0:
            nueva_cordura = 0
    elif nueva_cordura > jugador["cordura_max"]:
            nueva_cordura = jugador["cordura_max"]
    jugador["cordura"] = nueva_cordura

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return jugador["cordura"]
    




def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    """
    Esta funcion lo unico que hace es añadir un item al inventario comprobando antes
    si hay espacio en el inventario y el item no esta ya en el inventario.
    """

    resultado = False
    item_limpio = item.strip().lower()

    if len(jugador["inventario"]) < limite and item_limpio not in jugador["inventario"] and item_limpio != "":
        jugador["inventario"].append(item_limpio)
        resultado = True
    else:
        resultado = False
    return resultado





def eliminar_item(jugador: dict, item: str) -> bool:
    """
    Esta funcion actua dentro de "usar_item" y lo que hace es eliminar
    el item del inventario si ha sido consumido.
    """

    resultado = False
    item_limpio = item.strip().lower()

    if item_limpio in jugador["inventario"]:
        jugador["inventario"].remove(item_limpio)
        resultado = True
    else:
        resultado = False
    return resultado




def tiene_item(jugador: dict, item: str) -> bool:
    """
    Esta funcion tambien actua dentro de la funcion "usar_item" y sirve para comprobar
    si el jugador dispone del item que quiere consumir.
    """
    
    resultado = False
    item_limpio = item.strip().lower()

    if item_limpio in jugador["inventario"]:
        resultado = True
    else:
        resultado = False
    return resultado




def usar_item(jugador: dict, item: str) -> str:
    """
    Esta funcion lo que hace es aplicar diferentes modificaciones segun el item consumido.
    Cuando el jugador elige una accion, puede usar un item, y debe ser
    consumible (estar en esta funcion necesariamente).
    """

    resultado = ""
    item_limpio = item.strip().lower()
    
    if tiene_item(jugador, item_limpio) == True:
        if item_limpio == "botiquin":
            jugador["vida"] = modificar_vida(jugador, 35)
            eliminar_item(jugador, item_limpio)
            resultado = (f'Se ha consumido: {item_limpio}')
        elif item_limpio == "amuleto":
            jugador["cordura"] = modificar_cordura(jugador, 30)
            eliminar_item(jugador, item_limpio)
            resultado = (f'Se ha consumido: {item_limpio}')
        elif item_limpio == "vela_negra":
            jugador["cordura"] = modificar_cordura(jugador, 20)
            jugador["vida"] = modificar_vida(jugador, 15)
            eliminar_item(jugador, item_limpio)
            resultado = (f'Se ha consumido: {item_limpio}')
        elif item_limpio == "tonico":
            jugador["vida"] = modificar_vida(jugador, 20)
            jugador["cordura"] = modificar_cordura(jugador, 15)
            eliminar_item(jugador, item_limpio)
            resultado = (f'Se ha consumido: {item_limpio}')
        else:
            resultado = "El item seleccionado no es consumible"
        
    else:
        resultado = "Error, no tienes ese item"

    return resultado




def esta_vivo(jugador: dict) -> bool:
    """
    Lo unico que hace esta funcion es comprobar si el jugador
    tiene simultaneamente al menos 1 punto de vida y 1 punto de cordura.
    """

    resultado = False

    if jugador["vida"] > 0 and jugador["cordura"] > 0:
        resultado = True
    else:
        resultado = False
    return resultado




def obtener_estado_formateado(jugador: dict) -> str:
    """
    Esta función devuelve un texto con el estado del jugador
    pensado justamente para el usuario, dejandolo limpio y estetico. Antes de devolver el texto
    recalculamos el estado mental porque depende de vida y cordura y no se
    actualiza automaticamente.
    """

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return (
    f'Nombre: {jugador["nombre"]} ({jugador["arquetipo"]})\n'
    f'Vida: {jugador["vida"]}/{jugador["vida_max"]} | Cordura: {jugador["cordura"]}/{jugador["cordura_max"]}\n'
    f'Estado: {jugador["estado_mental"]} | Turno: {jugador["turno"]} | Reliquias: {jugador["reliquias"]}\n'
    f'Inventario: {jugador["inventario"]}'
)
