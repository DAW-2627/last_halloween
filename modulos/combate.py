def crear_monstruo(tipo: str) -> dict:
    '''
    Crear un monstru dependiendo del tipo indique,cada monstruo tiene una vida,un ataque,una debilidad,un probabilidade huir
      y se devuelve los datos de ese monstrue sigun su tipo,si su tipo no existe  se genera el cuervo sombrio
    '''
    
    cuervo_sombrio={
        "vida": 40,
        "ataque" :[6, 12], 
        "debilidad": "linterna",
        "huida":50}
        
    espectro= {
        "vida" :55, 
        "ataque":[8, 16], 
        "debilidad" :"vela_negra", 
        "huida":35}
    doctor_plaga={
        "vida":75, 
        "ataque" :[12, 20], 
        "debilidad" :"amuleto", 
        "huida":20}
    dama_del_velo= {
        "vida" :95, 
        "ataque":[15, 25], 
        "debilidad" :"bisturi", 
        "huida" :10
        }
    if tipo =="cuervo_sombrio":
        monstreu= cuervo_sombrio
    elif tipo== "espectro":
        monstreu= espectro
    elif tipo=="doctor_plaga":
        monstreu= doctor_plaga
    elif tipo=="dama_del_velo":
        monstreu=dama_del_velo
    else:
        monstreu= cuervo_sombrio
    return monstreu
def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    '''
    Calcular el daño que se hace el jugador al monstruo apartir de sumar 2 dados que se tiran ,mirar si el jugador
      tiene en su inventario el objeto que es la debilidad de monstruo,si lo tiene añadimos 10 mas a su daño y el 
      ataque es critico , y se devuelve el daño total y si ha sido un ataque critico o no
    '''
    import random
    if dados_manuales != None:
        daño_base=dados_manuales
    else:
         dado1=random.randint(1,6)
         dado2=random.randint(1,6)
         daño_base=dado1 + dado2
        
    es_critico=False

    if monstruo["debilidad"] in jugador["inventario"]:
        daño_base += 10
        es_critico=True
    
    daño_total=daño_base
    return daño_total, es_critico
def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    '''
    Calcular el daño que hace el monstrue al jugador y el daño cambia de monstrue a otro,y se calacula apartir de usar un numero aleatorio o si puede poner manualmente y al final devolver el daño calculado
    '''
    import random
    if dado_manual != None:
        daño=dado_manual
    else:
        daño=random.randint(monstruo["ataque"][0],monstruo["ataque"][1])
    return daño
def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    '''
    Controlar lo que pasa en cada turno del combat , compreuba lo que quiere el jugador: huir,atacar,calmarse,usar un objeto.
    calcular el daño y actualizar la vida ,cordura segun el turno elegedo
    '''
    import random
    resultado = {
    "huida_exitosa": False,
    "dano_monstruo_recibido": 0,
    "dano_jugador_recibido": 0,
    "cordura_cambio": 0,
    "monstruo_derrotado": False,
    "mensaje": " "
}
    if accion=="huir":
        if tirada_huida==None:
            tirada_huida=random.randint(1,100)

        if tirada_huida <= monstruo["huida"]:
            resultado["huida_exitosa"] = True
        else:
            resultado["huida_exitosa"] = False
            daño = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            jugador["vida"] -= daño
            resultado["dano_jugador_recibido"] = daño
    elif accion=="atacar":
        daño,es_critico=calcular_dano_jugador(jugador,monstruo,dano_jugador_manual)
        monstruo["vida"] -=daño
        if monstruo["vida"]<=0:
            resultado["monstruo_derrotado"]=True
        else:
            daño_montruo=calcular_dano_monstruo(monstruo,dano_monstruo_manual)
            jugador["vida"] -= daño_montruo
            resultado["dano_jugador_recibido"]=daño_montruo
    elif accion=="calmarse":
        jugador["cordura"]+=15
        daño=calcular_dano_monstruo(monstruo,dano_monstruo_manual)
        daño= daño // 2
        jugador["vida"]-= daño
        resultado["dano_monstruo_recibido"]= daño
        resultado["cordura_cambio"]= 15
    elif accion=="usar_item":
        from jugador import usar_item
        mensaje= usar_item(jugador,objeto)
        resultado["mensaje"]=mensaje
        daño=calcular_dano_monstruo(monstruo,dano_monstruo_manual)
        jugador["vida"]-=daño
        resultado["dano_jugador_recibido"]=daño
    return resultado



        


