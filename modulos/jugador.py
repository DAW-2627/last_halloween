# Ficha, Inventario y Psique
'''
El diccionario de arquetipos.
'''
arquetipos = {
    "detective":{"vida_max": 110, "cordura_max": 90, "inventario": ["linterna", "cuaderno"]},
    "ocultista" : {"vida_max": 85, "cordura_max": 120, "inventario": ["amuleto", "vela_negra"]},
    "medico" : {"vida_max": 100, "cordura_max": 100, "inventario": ["botiquin", "bisturi"]}
}

def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    '''
    Tiene que inicializar el diccionario del jugador consultando el diccionario de los aquetipos.
    '''
    arq = arquetipo.lower()
    if arq not in arquetipos:
        arq = "detective"

    datos = arquetipos[arq]

    jugador = {
        "nombre": nombre,
        "arquetipo": arq,
        "vida": datos["vida_max"],
        "vida_max": datos["vida_max"],
        "cordura": datos["cordura_max"],
        "cordura_max": datos["cordura_max"],
        "estado_mental": calcular_estado_mental(datos["cordura_max"], datos["vida_max"]),
        "inventario": list(datos["inventario"]), # Copia para hacer independencia de la listta original inventario.
        "turno": 1,
        "reliquias": 0,
        "habitacion_actual": "vestibulo"
    }
    return jugador

def calcular_estado_mental(cordura: int, vida: int) -> str:
    '''
    Tiene que calcular y devolver el estado mental actual segun su cordura y la vida.
    '''
    if cordura <= 0 or vida <= 0:
        estado = "CATATONICO"
    elif (cordura < 35) or (cordura < 50 and vida < 30):
        estado = "PARANOICO"
    elif (cordura < 70) or (vida < 45):
        estado = "INQUIETO"
    else:
        estado = "ESTABLE"
    return estado


def modificar_vida(jugador: dict, cantidad: int) -> int:
    '''
    Suma o resta vida acotando estrictamente en [0, vida_max]. 
    Actualiza el "estado_mental" y devuelve el nuevo valor de el.
    '''
    vida_actual = jugador.get("vida", 100)
    vida_max = jugador.get("vida_max", 100)
    nueva_vida = max(0, min(vida_max, vida_actual + cantidad)) 
    jugador["vida"] = nueva_vida
    
    cordura_actual = jugador.get("cordura", 90)
    jugador["estado_mental"] = calcular_estado_mental(cordura_actual, nueva_vida) 

    nuevo_valor = jugador["vida"]
    return nuevo_valor

def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    '''
    Tiene que modificar la cordura aplicando reglas de luz y Hora Bruja si hay perdida, pero acotando [0, cordura_max].
    '''
    cantidad = int(cantidad)

    if cantidad < 0:
        if tiene_luz:
            cantidad = int(cantidad / 2)
        if jugador.get("turno", 1) % 3 == 0:
            cantidad -= 4
    cordura_actual = jugador.get("cordura", 90)
    cordura_max = jugador.get("cordura_max", 90) 
    nueva_cordura = max(0, min(cordura_max, cordura_actual + cantidad))
    jugador["cordura"] = nueva_cordura
    
    vida_actual = jugador.get("vida", 90)
    jugador["estado_mental"] = calcular_estado_mental(nueva_cordura, vida_actual)

    nuevo_valor = jugador["cordura"] 
    return nuevo_valor

def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    '''
    Tiene que anyadir un item a la mochila si cumple con las condiciones del limite, duplicidad y el contenido.
    '''
    item_limpio = item.strip().lower() # Limpio el item por si tiene espacios o alguna letra mayuscula.
    mochila = jugador.get("inventario", [])

    if not item_limpio or len(mochila) >= limite or item_limpio in mochila:
        exito = False
    else:
        mochila.append(item_limpio)
        jugador["inventario"] = mochila
        exito = True
    return exito

def eliminar_item(jugador: dict, item: str) -> bool:
    '''
    Tiene que elimina el item si existe en la mochila y devuelve True, si no esta, devuelve false.
    '''
    item_limpio = item.strip().lower()
    

    if item_limpio in jugador["inventario"]:
        jugador["inventario"].remove(item_limpio)
        exito = True
    else:
        exito = False
    return exito

def tiene_item(jugador: dict, item: str) -> bool:
    '''
    Tiene que devuelve True si el item (en minusculas) se encuentra en el inventario.
    '''
    item_buscado = item.strip().lower() 
    mochila = jugador.get("inventario", [])
    encontrado = item_buscado in mochila
    return encontrado

def usar_item(jugador: dict, item: str) -> str:
    '''
    Tiene que aplicar el beneficio de los consumibles, luego lo retira de la mochila.
    Si el objeto no esta o no es consumible, se debe de devolver un mensaje de error sin consumirlo.
    Tambien necesita un diccionario con los tipos de consumibles con sus beneficios.
    '''
    item_limpio = item.strip().lower()

    beneficios = {
        "botiquin": {"vida": 35, "cordura": 0},
        "amuleto": {"vida": 0, "cordura": 30},
        "vela_negra": {"vida": 15, "cordura": 20},
        "tonico": {"vida": 20, "cordura": 15},
    }

    if not tiene_item(jugador, item_limpio):
        mensaje = f"ERROR: El item '{item}' no esta en la mochila"
    elif item_limpio not in beneficios:
        mensaje = f"ERROR: El item '{item}' no es consumible valido."
    else:
        aplicar_beneficio = beneficios[item_limpio]
        if aplicar_beneficio["vida"] > 0:
            modificar_vida(jugador, aplicar_beneficio["vida"])
        if aplicar_beneficio["cordura"] > 0:
            modificar_cordura(jugador, aplicar_beneficio["cordura"])

        eliminar_item(jugador, item_limpio)
        mensaje = f"Se ha usado '{item_limpio}'."
    return mensaje



def esta_vivo(jugador: dict) -> bool:
    '''
    Tiene que devolver True solo si la vida y la cordura estan estrictamente mayores a 0.
    Tambien si es todo lo contrario, devolvera false.
    '''
    vida = jugador.get("vida", 0)
    cordura = jugador.get("cordura", 0)

    vivo = (vida > 0) and (cordura > 0)
    return vivo

def obtener_estado_formateado(jugador: dict) -> str:
    '''
    Tiene que devolver como un panel textual multilinea listo para imprimir por consola con el estado y los objetos.
    Tambien calculara el estado a partir de la vida y la cordura q tenga actualmente.
    '''
    estado = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    panel = (
        "====================================\n"
        f"ESTADO DEL JUGADOR: {jugador['nombre']} {jugador['arquetipo']}\n"
        "====================================\n"
        f"estado mental: {estado}\n"
        f"vida: {jugador['vida']} | {jugador['vida_max']}\n"
        f"cordura: {jugador['cordura']} | {jugador['cordura_max']}\n"
        f"lugar: {jugador['habitacion_actual']}\n"
        f"mochila: {jugador['inventario']}"
        "====================================\n"
    )
    return panel