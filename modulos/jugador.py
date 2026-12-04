def calcular_estado_mental(cordura:int,vida:int)->str:
    """
    calcular el estado mental del jugador segun su valor de cordura y vida 
    .Devolver uno de los 4 estados(CATATONICO,PARANOICO,INQUIETO,ESTABLE)
    """
    if cordura <=0 or vida <=0:
        estado_mental="CATATONICO"
    elif cordura <35 or (cordura <50 and vida<30):
        estado_mental="PARANOICO"
    elif cordura < 70 or vida <45:
         estado_mental="INQUIETO"
    else:
        estado_mental="ESTABLE"
    return estado_mental

def crear_jugador(nombre:str,arquetipo:str="detective") -> dict:
    '''
    inicializar los arquetipos(detectivo, oculista,medico) de jugadores
      y un diccionario que le presenta con todos sus datos iniciales y 
      (Cualquier otro arquetipo se inicializa como "detective"
    '''
    if arquetipo=="detective":
        vida_max=110 
        cordura_max=90
        inventario=["linterna" , "cuaderno"]
    elif arquetipo=="ocultista": 
        vida_max=85
        cordura_max=120
        inventario= ["amuleto", "vela_negra"]
    elif arquetipo=="medico":
        vida_max=100
        cordura_max=100
        inventario= ["botiquin", "bisturi"]
    else:
        arquetipo="detective"
        vida_max=110 
        cordura_max=90
        inventario=["linterna" , "cuaderno"]
    jugador={
        "nombre":nombre,
        "arquetipo":arquetipo, 
        "vida": vida_max,
        "vida_max":vida_max,
        "cordura":cordura_max,
        "cordura_max":cordura_max,
        "estado_mental":calcular_estado_mental(cordura_max, vida_max),
        "inventario":inventario,
        "turno" :1, 
        "reliquias":0, 
        "habitacion_actual":"vestibulo"

    }
    return jugador
def modificar_vida(jugador:dict,cantidad:int)->int:
    '''
    Modificar la vida del usuario sin pasar de su valor
      maximo ni bajar de 0,actualizar y devolver el estado mental
    '''
    jugador["vida"]+= cantidad
    if jugador["vida"]> jugador["vida_max"] :
        jugador["vida"]=jugador["vida_max"]
    if jugador["vida"] <0:
        jugador["vida"]=0
    jugador["estado_mental"]=(calcular_estado_mental(jugador["cordura"],jugador["vida"]))
    return jugador["vida"] 
def modificar_cordura(jugador:dict,cantidad:int,tiene_luz:bool=False) -> int:
    '''
    Modificar la cordura del jugador y actualizar su estado mental
    '''
    if cantidad<0:
        if tiene_luz ==True:
            cantidad=int(cantidad/2)
        if jugador["turno"] % 3==0:
            cantidad-=4
    jugador["cordura"] += cantidad
    if jugador["cordura"] > jugador["cordura_max"]:
        jugador["cordura"]=jugador["cordura_max"]
    if jugador["cordura"]<0:
        jugador["cordura"]=0
    jugador["estado_mental"]=(calcular_estado_mental(jugador["cordura"],jugador["vida"]))
    return jugador["cordura"]
def agregar_item(jugador:dict,item:str,limite:int=4)-> bool:
    '''
    Transformar el nombre del item a minuscula y añader el
      objeto a la mochila si no esta repitedo y no es vacio
    '''
    item=item.lower()
    if len(jugador["inventario"])<limite:
        if item  not in  jugador["inventario"] and item!="":
            jugador["inventario"].append(item)
            return True
    else:
        return False
def eliminar_item(jugador:dict,item:str)->bool:
    '''
    Eliminar el objerto si ya existe en la 
    mochila y devuelve verdadero si no esta devuelve falso
    '''
    if item in jugador["inventario"] :
        jugador["inventario"].remove(item)
        item_esta=True
    else:
        item_esta=False
    return item_esta
def tiene_item(jugador:dict,item:str)->bool:
    '''
    deveulve verdadero si el objeto en minusclas esta
      dentro del inventario del jugador
    '''
    item=item.lower()
    if item in jugador["inventario"] :
        return True
def usar_item(jugador:dict,item:str) -> str:
    '''
    Permitir utilizar un objeto si esta en el inventrio y aplicar sus efectos
    '''
    if item not in jugador["inventario"]:
        return "Error:este eleminto no esta en el inventario" 
    if item=="botiquin":
        jugador["vida"]+=35
    elif item =="amuleto":
        jugador["cordura"]+=30
    elif item =="vela_negra":
        jugador["cordura"]+=20
        jugador["vida"]+=15
    elif item == "tonico":
        jugador["vida"]+=20
        jugador["cordura"]+=15
    else:
        mensage="Este objeto bo se puede consumir"
    
    eliminar_item(jugador,item)
    mensage="Objeto correctamente utilizado"
    return mensage
def esta_vivo(jugador:dict)-> bool:
    '''
    comprueba si el jugador sigue teniendo vida y cordura

    '''
    if jugador["vida"] > 0 and jugador["cordura"]>0:
        sigue_viviendo=True
    else:
         sigue_viviendo=False
    return sigue_viviendo
def obtener_estado_formateado(jugador: dict) -> str:
    '''
    Mostrar las informaciones del jugador en forma texto
    '''
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    estado = f"""
***** ESTADO DEL JUGADOR *****
Nombre: {jugador["nombre"]}
Arquetipo: {jugador["arquetipo"]}
Vida: {jugador["vida"]},{jugador["vida_max"]}
Cordura: {jugador["cordura"]},{jugador["cordura_max"]}
Estado mental: {jugador["estado_mental"]}
Inventario: {jugador["inventario"]}
Turno: {jugador["turno"]}
Reliquias: {jugador["reliquias"]}
Habitación actual: {jugador["habitacion_actual"]}
"""
    return estado
    



