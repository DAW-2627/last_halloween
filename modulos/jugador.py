#ACABADA
def calcular_estado_mental(cordura: int, vida: int) -> str:
    '''
    Calcula l'estat mental del jugador segons la seva cordura i la seva vida.
    '''
    
    if cordura <= 0 or vida <= 0:
        estado_mental = "CATATONICO"
    
    elif cordura < 35 or cordura < 50 and vida < 30:
        estado_mental = "PARANOICO"

    elif cordura < 70 or vida < 45:
        estado_mental = "INQUIETO"

    else:
        estado_mental = "ESTABLE"

    return estado_mental
#ACABADA
def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    '''
    Crea un diccionari d'un jugador amb el nom, el arquetip sel·leccionat.
    Si no es selecciona arquetip o es selecciona un invalid es posa "detectiu" per defecte.
    L'estat mental es calcula amb la funcio calcular_estado mental.
    '''
    
    jugador = {"nombre": nombre, 
               "arquetipo": arquetipo, 
               "vida": int, 
               "vida_max": int, 
               "cordura": int, 
               "cordura_max": int, 
               "estado_mental": str, 
               "inventario": list([]), 
               "turno": 1, 
               "reliquias": 0, 
               "habitacion_actual": "vestibulo"}


    if arquetipo == "ocultista":
        jugador["vida_max"] = 85
        jugador["vida"] = 85
        jugador["cordura_max"] = 120
        jugador["cordura"] = 120
        jugador["inventario"].append("amuleto")
        jugador["inventario"].append("vela_negra")

    elif arquetipo == "medico":
        jugador["vida_max"] = 100
        jugador["vida"] = 100
        jugador["cordura_max"] = 100
        jugador["cordura"] = 100
        jugador["inventario"].append("botiquin")
        jugador["inventario"].append("bisturi")

    else:
        jugador["arquetipo"] = "detective"
        jugador["vida_max"] = 110
        jugador["vida"] = 110
        jugador["cordura_max"] = 90
        jugador["cordura"] = 90
        jugador["inventario"].append("linterna")
        jugador["inventario"].append("cuaderno")


    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])

    return jugador
#ACABADA
def modificar_vida(jugador: dict, cantidad: int) -> int:
    '''
    Suma o resta vida al jugador, no puede pasarse de la vida max ni ser menor que 0
    Al final actualiza estado mental
    '''
    jugador["vida"] += cantidad

    if jugador["vida"] > jugador["vida_max"]:
        jugador["vida"] = jugador["vida_max"]

    if jugador["vida"] < 0:
        jugador["vida"] = 0

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])

    return jugador["vida"]
#ACABADA
def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
    '''
    Modifica la cordura sumandola o restandola.
    Si tiene luz la cantidad que le se aplica se divide entre 2.
    Si el turno en el que estan es multiplo de 3 se le resta 4.
    No se puede pasar de la cordura maxima ni ser menor que 0.
    '''
    if cantidad < 0:
        if tiene_luz == True:
            cantidad = int(cantidad / 2)
            print(cantidad)

        #Hora bruixa    
        if jugador["turno"] % 3 == 0:
            cantidad -= 4

    jugador["cordura"] += cantidad

    if jugador["cordura"] > jugador["cordura_max"]:
        jugador["cordura"] = jugador["cordura_max"]

    if jugador["cordura"] < 0:
        jugador["cordura"] = 0


    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])

    return jugador["cordura"]
#ACABADA
def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    '''
    Afegeix un item al inventari del jugador.
    El item no pot estar repetit.
    No es pot superar el limit d'items.
    Si s'ha afegit correctament retorna true.
    '''
    item = item.lower()
    agregat = False

    if len(jugador["inventario"]) < limite and item not in jugador["inventario"] and item != "":
        jugador["inventario"].append(item)
        agregat = True
    
    return agregat  
#ACABADA
def eliminar_item(jugador: dict, item: str) -> bool:
    '''
    Elimina el item si esta en el inventario y retorna true
    '''
    eliminat = False

    if item in jugador["inventario"]:
        jugador["inventario"].remove(item)
        eliminat = True

    return eliminat
#ACABADA
def tiene_item(jugador: dict, item: str) -> bool:
    '''
    Comprueba si el item esta dentro del inventario
    '''
    item = item.lower()
    esta_inventari = False

    if item in jugador["inventario"]:
        esta_inventari = True

    return esta_inventari
#ACABADA
def usar_item(jugador: dict, item: str) -> str:
    '''
    Usa el objeto solo si el jugador lo tiene en el inventario y modifica su salud o cordura.
    '''

    if item == "botiquin" and item in jugador["inventario"]:
        modificar_vida(jugador, +35)
        jugador["inventario"].remove(item)

    if item == "amuleto" and item in jugador["inventario"]:
        modificar_cordura(jugador, +30)
        jugador["inventario"].remove(item)

    if item == "vela_negra" and item in jugador["inventario"]:
        modificar_cordura(jugador, +20)
        modificar_vida(jugador, +15)
        jugador["inventario"].remove(item)

    if item == "tonico" and item in jugador["inventario"]:
        modificar_vida(jugador, +20)
        modificar_cordura(jugador, +15)
        jugador["inventario"].remove(item)

    else:
        print("Error: No tienes el objeto")

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return jugador["vida"]
#ACABADA
def esta_vivo(jugador: dict) -> bool:
    '''
    Comprueba si el jugador sigue vivo mirando si su vida y cordura són superiores a 0
    '''
    vivo = False

    if jugador["vida"] > 0 and jugador["cordura"] > 0:
        vivo = True

    return vivo
#ACABADA
def obtener_estado_formateado(jugador: dict) -> str:
    '''
    Obtienes el nombre, estado i el inventario del jugador
    Antes de devolver actualizar el estado mental
    '''

    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return(f"Nombre: {jugador["nombre"]}\nEstado: {jugador["estado_mental"]}\nObjetos: {jugador["inventario"]}")



