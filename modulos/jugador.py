"""Creación del personaje, inventario, salud y estado psicológico.

Nombre: Ali El Ghannay
"""


def calcular_estado_mental(cordura: int, vida: int) -> str:
    """Clasifica el estado mental según la cordura y la vida actuales.

    Args:
        cordura: Puntos actuales de cordura.
        vida: Puntos actuales de vida.

    Returns:
        CATATONICO, PARANOICO, INQUIETO o ESTABLE.
    """
    if cordura <= 0 or vida <= 0:
        return "CATATONICO"
    if cordura < 35 or (cordura < 50 and vida < 30):
        return "PARANOICO"
    if cordura < 70 or vida < 45:
        return "INQUIETO"
    return "ESTABLE"


def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    """Crea una ficha nueva con atributos e inventario del arquetipo.

    Args:
        nombre: Nombre visible del personaje.
        arquetipo: detective, ocultista o medico; otros valores usan detective.

    Returns:
        Diccionario mutable con las claves requeridas para el personaje.
    """
    arquetipos = {
        "detective": (110, 90, ["linterna", "cuaderno"]),
        "ocultista": (85, 120, ["amuleto", "vela_negra"]),
        "medico": (100, 100, ["botiquin", "bisturi"]),
    }
    elegido = str(arquetipo).strip().lower()
    if elegido not in arquetipos:
        elegido = "detective"
    vida_max, cordura_max, inventario = arquetipos[elegido]
    jugador = {
        "nombre": str(nombre).strip(),
        "arquetipo": elegido,
        "vida": vida_max,
        "vida_max": vida_max,
        "cordura": cordura_max,
        "cordura_max": cordura_max,
        "estado_mental": "ESTABLE",
        "inventario": inventario.copy(),
        "turno": 1,
        "reliquias": 0,
        "habitacion_actual": "vestibulo",
    }
    jugador["estado_mental"] = calcular_estado_mental(
        jugador["cordura"], jugador["vida"]
    )
    return jugador


def modificar_vida(jugador: dict, cantidad: int) -> int:
    """Modifica la vida dentro de sus límites y actualiza la psique.

    Args:
        jugador: Ficha que se modifica.
        cantidad: Cambio de vida; puede ser positivo o negativo.

    Returns:
        El nuevo valor de vida.
    """
    jugador["vida"] = max(0, min(jugador["vida_max"], jugador["vida"] + cantidad))
    jugador["estado_mental"] = calcular_estado_mental(
        jugador["cordura"], jugador["vida"]
    )
    return jugador["vida"]


def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    """Modifica la cordura, aplicando luz y la penalización de la Hora Bruja.

    Args:
        jugador: Ficha que se modifica.
        cantidad: Cambio de cordura; los valores negativos representan pérdidas.
        tiene_luz: Reduce a la mitad una pérdida negativa antes de otros efectos.

    Returns:
        El nuevo valor de cordura.
    """
    if cantidad < 0:
        if tiene_luz:
            cantidad = int(cantidad / 2)
        if jugador["turno"] % 3 == 0:
            cantidad -= 4
    jugador["cordura"] = max(
        0, min(jugador["cordura_max"], jugador["cordura"] + cantidad)
    )
    jugador["estado_mental"] = calcular_estado_mental(
        jugador["cordura"], jugador["vida"]
    )
    return jugador["cordura"]


def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    """Añade un objeto normalizado si hay espacio y no está duplicado.

    Args:
        jugador: Ficha cuyo inventario se modifica.
        item: Nombre del objeto.
        limite: Capacidad máxima del inventario.

    Returns:
        True si se añadió el objeto; False si no se pudo añadir.
    """
    nombre_item = str(item).strip().lower()
    inventario = jugador["inventario"]
    if (
        nombre_item
        and len(inventario) < limite
        and not tiene_item(jugador, nombre_item)
    ):
        inventario.append(nombre_item)
        return True
    return False


def eliminar_item(jugador: dict, item: str) -> bool:
    """Elimina el primer objeto cuyo nombre coincida sin distinguir mayúsculas.

    Args:
        jugador: Ficha cuyo inventario se modifica.
        item: Nombre del objeto que se quiere retirar.

    Returns:
        True si se eliminó un objeto; False si no estaba en la mochila.
    """
    buscado = str(item).strip().lower()
    for indice, objeto in enumerate(jugador["inventario"]):
        if str(objeto).strip().lower() == buscado:
            jugador["inventario"].pop(indice)
            return True
    return False


def tiene_item(jugador: dict, item: str) -> bool:
    """Comprueba la presencia de un objeto sin distinguir mayúsculas.

    Args:
        jugador: Ficha que se consulta.
        item: Nombre del objeto buscado.

    Returns:
        True si el objeto está en el inventario.
    """
    buscado = str(item).strip().lower()
    return any(str(objeto).strip().lower() == buscado for objeto in jugador["inventario"])


def usar_item(jugador: dict, item: str) -> str:
    """Aplica y consume un objeto curativo válido del inventario.

    Args:
        jugador: Ficha cuyos atributos e inventario se modifican.
        item: Nombre del objeto que se intenta usar.

    Returns:
        Mensaje que describe el uso o indica por qué no pudo usarse.
    """
    nombre_item = str(item).strip().lower()
    efectos = {
        "botiquin": (35, 0),
        "amuleto": (0, 30),
        "vela_negra": (15, 20),
        "tonico": (20, 15),
    }
    if not tiene_item(jugador, nombre_item):
        return f"No tienes {nombre_item} en el inventario."
    if nombre_item not in efectos:
        return f"{nombre_item} no es un objeto consumible."

    vida, cordura = efectos[nombre_item]
    if vida:
        modificar_vida(jugador, vida)
    if cordura:
        modificar_cordura(jugador, cordura)
    eliminar_item(jugador, nombre_item)
    return f"Has usado {nombre_item}."


def esta_vivo(jugador: dict) -> bool:
    """Indica si el personaje conserva vida y cordura positivas.

    Args:
        jugador: Ficha que se consulta.

    Returns:
        True únicamente si vida y cordura son mayores que cero.
    """
    return jugador["vida"] > 0 and jugador["cordura"] > 0


def obtener_estado_formateado(jugador: dict) -> str:
    """Devuelve un panel de texto con los atributos e inventario actuales.

    Args:
        jugador: Ficha que se presenta.

    Returns:
        Panel multilínea listo para imprimir en consola.
    """
    objetos = ", ".join(jugador["inventario"]) or "vacío"
    estado_mental = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return (
        f"Investigador: {jugador['nombre']} ({jugador['arquetipo']})\n"
        f"Vida: {jugador['vida']}/{jugador['vida_max']}\n"
        f"Cordura: {jugador['cordura']}/{jugador['cordura_max']}\n"
        f"Estado mental: {estado_mental}\n"
        f"Turno: {jugador['turno']} | Reliquias: {jugador['reliquias']}\n"
        f"Habitación: {jugador['habitacion_actual']}\n"
        f"Inventario: {objetos}"
    )
