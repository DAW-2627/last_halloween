def crear_personaje(nombre: str, arquetipo: str = "detective") -> dict:
     '''
     esta funcion llamada crear personje pide un nombre en texto un arquetipo tambien en texto
     '''
     arquetico={
    "detective" = { 
       "vida"= 110
         "cordura" = 90
         "inventario" = ["linterna", "cuaderno"]
     }
     "oculista" = {
        "vida"= 85
        "cordura"= 120
        "inventario"= ["amuleto", "vela_negra"]
     }
     "medico" = {
        "vida"= 100
        "cordura"= 100
        "inventario"= ["botiquin", "bisturi"]
     }

     } 

def calcular_estado_mental(cordura: int, vida: int,) ->str 
''' 
la funcion pide 2 numeros enetero
'''
    if cordura <= 0 or vida <= 0 
    personaje: "catatonico"
    elif cordura is not "catatonico" and cordura <35 or (cordura < 50 and vida < 30)
    personaje: "paranoico"
    elif is not "catatonico" and "paranoico" and cordura <70 or vida < 45
    personaje: "inquieto"
    else ("estable")
        return:personaje

def crear_jugador(nombre: str, arquetipo: str = "detective")->dict 
'''
esta funcion pide un nombre en letras un arquetipo en letras y hacer un diccionario
'''
    if arquetipo == "detective"
        vida: 110 
        cordura: 120 
        inventario:["linterna", "cuaderno"]
    elif arquetipo == "oculista"
        vida:85 
        cordura: 120
        inventario: ["amuleto","amuleto_negro"]
    else arquetipo == "medico"
        vida: 100 
        cordura:100
     inventario: ["botiquin", "bisturi"]

def modificar_vida(jugador: dict, canitidad: int)-> int 
'''
esta funcion esta pidiendo un diccionario de jugador y una cantidad en numeros enteros
'''
    jugador: ["vida"] = ["cantidad"]
    if vida < 0: 
    if int("vida es mayor a 0") vida_max >0 ["vida"== 0]
    estado_mental = (calcular_estado_mental, cordura, vida)

def modificar_cordura(jugador: dict, cantidad. int, tiene_luz: bool = False) ->int :
    jugador=["cordura"] = jugador=["cordura"] + cantidad 
    return cantidad 






    

