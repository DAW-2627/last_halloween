"""
El personaje se representa con un diccionario de datos mutable con las claves:
"nombre" (str), "arquetipo" (str), "vida" (int), "vida_max" (int), "cordura" (int),
"cordura_max" (int), "estado_mental" (str), "inventario" (list de str), "turno" (int),
"reliquias" (int), "habitacion_actual" (str).
"""

"""
Arquetipos:

    "detective": vida_max: 110, cordura_max: 90, inventario: ["linterna", "cuaderno"].
    "ocultista": vida_max: 85, cordura_max: 120, inventario: ["amuleto", "vela_negra"].
    "medico": vida_max: 100, cordura_max: 100, inventario: ["botiquin", "bisturi"].
    (Cualquier otro arquetipo se inicializa como "detective").

Estados Mentales (calcular_estado_mental(cordura: int, vida: int) -> str):

    "CATATONICO": Si cordura <= 0 o vida <= 0.
    "PARANOICO": Si no está catatónico y cordura < 35, o simultáneamente cordura < 50 y vida < 30.
    "INQUIETO": Si no cumple lo anterior y cordura < 70 o vida < 45.
    "ESTABLE": En cualquier otro caso.
"""

"""
crear_jugador:
Inicializa el diccionario con turno en 1, reliquias en 0, habitación en "vestibulo" y estado mental calculado.
"""


def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    jugador = {
        "nombre": nombre,
        "arquetipo": "",
        "vida": 0,
        "vida_max": 0,
        "cordura": 0,
        "cordura_max": 0,
        "estado_mental": "",
        "inventario": [],
        "turno": 1,
        "reliquias": 0,
        "habitacion_actual": "vestibulo",
    }

    if arquetipo == "detective":
        jugador["arquetipo"] = arquetipo
        jugador["vida"] = 110
        jugador["vida_max"] = 110
        jugador["cordura"] = 90
        jugador["cordura_max"] = 90
        jugador["inventario"] = ["linterna", "cuaderno"]
    elif arquetipo == "ocultista":
        jugador["arquetipo"] = arquetipo
        jugador["vida"] = 85
        jugador["vida_max"] = 85
        jugador["cordura"] = 120
        jugador["cordura_max"] = 120
        jugador["inventario"] = ["amuleto", "vela_negra"]
    elif arquetipo == "medico":
        jugador["arquetipo"] = arquetipo
        jugador["vida"] = 100
        jugador["vida_max"] = 100
        jugador["cordura"] = 100
        jugador["cordura_max"] = 100
        jugador["inventario"] = ["botiquin", "bisturi"]
    else:
        jugador["arquetipo"] = "detective"
        jugador["vida"] = 110
        jugador["vida_max"] = 110
        jugador["cordura"] = 90
        jugador["cordura_max"] = 90
        jugador["inventario"] = ["linterna", "cuaderno"]

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])

    return jugador

def calcular_estado_mental(cordura: int, vida: int) -> str:
    estado_mental = "ESTABLE"

    if cordura <= 0 or vida <= 0:
        estado_mental = "CATATONICO"
    elif estado_mental != "CATATONICO" and cordura < 35 or cordura < 50 and vida < 50:
        estado_mental = "PARANOICO"
    elif cordura < 70 or vida < 45:
        estado_mental = "INQUIETO"
    else:
        estado_mental = "ESTABLE"

    return estado_mental


"""
modificar_vida:
Suma/resta vida acotando estrictamente en [0, vida_max]. Actualiza estado_mental y devuelve el nuevo valor.
"""


def modificar_vida(jugador: dict, cantidad: int) -> int:
    vida_actual = jugador["vida"]
    vida_maxima = jugador["vida_max"]
    vida_modificada = vida_actual

    vida_modificada = vida_actual + cantidad

    if vida_modificada > vida_maxima:
        vida_modificada = vida_maxima
    elif vida_modificada < 0:
        vida_modificada = 0
        jugador["estado_mental"] = "CATATONICO"

    vida_actual = vida_modificada

    return vida_modificada

# porq aqui si va????

if __name__ == "__main__":
    print(modificar_vida(crear_jugador("akira"), -20))


"""
modificar_cordura:
Si cantidad < 0 (pérdida mental):

    Si tiene_luz es True, la pérdida se reduce a la mitad entera truncada hacia cero (int(cantidad / 2)).
    Si jugador["turno"] es múltiplo de 3 (la Hora Bruja), la pérdida se agrava con 4 puntos de daño psíquico adicionales.
    Acota la cordura en [0, cordura_max], actualiza estado_mental y devuelve el nuevo valor.
"""


def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    cordura_actual = jugador["cordura"]
    cordura_maxima = jugador["cordura_max"]
    multiplo_de_3 = False

    if cantidad % 3 == 0:
        multiplo_de_3 = True

    if tiene_luz == True and cantidad < 0:
        cantidad = int(cantidad / 2)

    if multiplo_de_3 == True:
        cantidad = cantidad - 4

    cordura_modificada = cordura_actual + cantidad

    return cordura_modificada


# aqui funciona pero por alguna razon en los test no??? :c
if __name__ == "__main__":
    print(modificar_cordura(crear_jugador("akira"), -20, True))


"""
agregar_item:
Limpia el nombre a minúsculas. 
Si len(inventario) < limite, el ítem no está ya en la mochila y no es vacío, lo añade y retorna True; en caso contrario retorna False.
"""


def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    item.lower()
    item_añadido = False
    inventario_jugador = jugador["inventario"]

    if (len(inventario_jugador) < limite and item not in inventario_jugador and item != ""):
        inventario_jugador.append(item)
        item_añadido = True
    else:
        item_añadido = False

    return item_añadido


"""
eliminar_item:
Retira el ítem si existe en la mochila y retorna True; si no está, retorna False.
"""


def eliminar_item(jugador: dict, item: str) -> bool:
    item.lower()
    item_eliminado = False
    inventario_jugador = jugador["inventario"]

    if item in inventario_jugador:
        inventario_jugador.remove(item)
        item_eliminado = True
    else:
        item_eliminado = False

    return item_eliminado


"""
tiene_item:
Retorna True si el ítem (en minúsculas) se encuentra en el inventario.
"""


def tiene_item(jugador: dict, item: str) -> bool:
    item.lower()
    tiene_item = False
    inventario_jugador = jugador["inventario"]

    if item in inventario_jugador:
        tiene_item = True
    else:
        tiene_item = False

    return tiene_item


"""
usar_item:
Aplica el beneficio de consumibles y lo retira de la mochila:

    "botiquin": +35 Vida.
    "amuleto": +30 Cordura.
    "vela_negra": +20 Cordura y +15 Vida.
    "tonico": +20 Vida y +15 Cordura.
    Si el objeto no está o no es consumible, devuelve un mensaje de error sin consumirlo.
"""


def usar_item(jugador: dict, item: str) -> str:
    item.lower()
    inventario_jugador = jugador["inventario"]
    beneficio_vida_botiquin = 35
    beneficio_cordura_amuleto = 30
    beneficio_vida_vela_negra = 15
    beneficio_cordura_vela_negra = 20
    beneficio_vida_tonico = 20
    beneficio_cordura_tonico = 15
    msg = "ningun item usado"

    if item == "botiquin" and tiene_item(jugador, item):
        jugador["vida"] = modificar_vida(jugador, beneficio_vida_botiquin)
        eliminar_item(jugador, item)
        msg = "botiquin usado, te cura:", beneficio_vida_botiquin, "puntos de vida"
    else:
        msg = "no tienes ningun botiquin"

    if item == "amuleto":
        jugador["cordura"] = modificar_cordura(jugador, beneficio_cordura_amuleto)
        eliminar_item(jugador, item)
        msg = "amuleto usado, te cura:", beneficio_cordura_amuleto, "puntos de cordura"
    else:
        msg = "no tienes ningun amuleto"

    if item == "vela_negra" and tiene_item(jugador, item):
        jugador["vida"] = modificar_vida(jugador, beneficio_vida_vela_negra)
        jugador["cordura"] = modificar_cordura(jugador, beneficio_cordura_vela_negra)
        eliminar_item(jugador, item)
        msg = ("vela negra usada, te cura:", beneficio_vida_vela_negra, "puntos de vida y", beneficio_cordura_vela_negra, "puntos de cordura")
    else:
        msg = "no tienes ninguna vela negra"

    if item == "tonico" and tiene_item(jugador, item):
        jugador["vida"] = modificar_vida(jugador, beneficio_vida_vela_negra)
        jugador["cordura"] = modificar_cordura(jugador, beneficio_cordura_vela_negra)
        eliminar_item(jugador, item)
        msg = ("tonico usado, te cura:",beneficio_vida_tonico,"puntos de vida y",beneficio_cordura_tonico,"puntos de cordura")
    else:
        msg = "no tienes ningun tonico"

    return msg


"""
esta_vivo:
Retorna True si y solo si vida > 0 y cordura > 0.
"""


def esta_vivo(jugador: dict) -> bool:
    esta_vivo = True

    if jugador["vida"] <= 0 or jugador["cordura"] <= 0:
        esta_vivo = False
    else:
        esta_vivo = True

    return esta_vivo


"""
obtener_estado_formateado:
Devuelve un panel textual multilínea listo para imprimir por consola con el estado y los objetos.
"""

def obtener_estado_formateado(jugador: dict) -> str:
    # TODO hacer q pase el test
    #estado = jugador["estado_mental"] + "\n" + str(jugador["inventario"]) + "\n" + str(jugador["turno"]) + "\n" + str(jugador["vida"]) + "\n" + str(jugador["cordura"]) + "\n" + jugador["habitacion_actual"]
    estado = jugador["estado_mental"] + "\n" + "inventario:" + "\n" + str(jugador["inventario"]) + "\n" + "turno: " + str(jugador["turno"])

    return estado

