def avanzar_habitaciones(jugador: dict, destino:str) -> str:
    """Con esta funcion vamos a controlar lo que se modifica segun
      en la habitacion en la que se enuentre el personaje, cada que cambie de habitacion se irán sumando los turnos ademas de 
      preguntarle el siguiente destino y vamos guardando la ubicacion destino para devolverlo y que se ejecute el siguiente parametro"""
    habitacion_actual = jugador["habitacion_actual"]
    nueva_ubicacion = habitacion_actual

    if habitacion_actual == "vestibulo" and destino in ["biblioteca","botica"]:
        nueva_ubicacion = destino.strip().lower()
        jugador["habitacion_actual"] = nueva_ubicacion
        jugador["turno"] += 1
    
    elif habitacion_actual == "biblioteca" and destino in ["vestibulo","sotano"]:
        nueva_ubicacion = destino.strip().lower()
        jugador["habitacion_actual"] = nueva_ubicacion
        jugador["turno"] += 1
   
    elif habitacion_actual == "botica" and destino in ["vestibulo","capilla"]:
        nueva_ubicacion = destino.strip().lower()
        jugador["habitacion_actual"] = nueva_ubicacion
        jugador["turno"] += 1
   
    elif habitacion_actual == "sotano" and destino in ["biblioteca","desvan_ritual"]:
        nueva_ubicacion = destino.strip().lower()
        jugador["habitacion_actual"] = nueva_ubicacion
        jugador["turno"] += 1
  
    elif habitacion_actual == "capilla" and destino in ["botica","desvan_ritual"]:
        nueva_ubicacion = destino.strip().lower()
        jugador["habitacion_actual"] = nueva_ubicacion
        jugador["turno"] += 1
    
    elif habitacion_actual == "desvan_ritual" and destino in ["sotano","capilla"]:
        nueva_ubicacion = destino.strip().lower()
        jugador["habitacion_actual"] = nueva_ubicacion
        jugador["turno"] += 1
      
    return nueva_ubicacion

"""Aqui se decide como se acaba la partida(que le diremos al jugador) segun su estado"""
def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    codigo = ""
    texto = ""

    if jugador["vida"] <= 0:
        escapo_con_exito = False
        codigo = "colapso_fisico"
        texto = "Has muerto Loser. Tu cuerpecito no ha resistido"
   
    elif jugador["cordura"] <= 0:
        escapo_con_exito = False
        codigo = "locura_eterna"
        texto = "Has perdido la cordura para siempre tontin."
   
    elif pacto_aceptado:
        codigo = "pacto_sombrio"
        texto = "Has hecho un pacto oscuro buuuu "   
    
    elif escapo_con_exito and jugador["reliquias"] >= 2 and jugador["vida"] >= 50 and jugador["cordura"] >=50:
        codigo = "victoria_legendaria"
        texto = "Escapas con una reliquia, peero estás muy debilucho." 
    
    elif escapo_con_exito and jugador["reliquias"] >= 1 and (jugador["vida"] < 50 or jugador["cordura"] < 50):
        codigo = "victoria_agonica"
        texto = "Escapas con una reliquia, peero estás muy debilucho." 
    
    elif escapo_con_exito and jugador["reliquias"] == 0:
        escapo_con_exito = True
        codigo = "huida_cobarde"
        texto = "Escapas con vida 'WEEEEE', pero sin ninguna reliquia pringui "   

    else:
        codigo = "atrapado_en_la_niebla"
        texto = "Que pena, no logras escapar a tiempo. La niebla te ha alcanzado. :)"  
        texto = "¡HASTA LA PRÓXIMA!"   
    
    return codigo, texto

"""Para cuando llamemos al main se muestren las preguntas y vaya recogiendo los valores para ejecutar la fincion 
de recorre_habitaciones"""
""""Hacemos una funcionpor cada habitacion donde llamamos a la habitacion actual en la que esta el 
jugador y el destino al que quiere ir (limpio espacios y mayusculas para ahorrar errores) """

def escena_vestibulo(jugador):   
    print("Estás en el vestíbulo. Puedes ir a la biblioteca o a la botica.")
    destino = input("Donde quieres ir? [biblioteca,botica] ").lower().strip()
    return avanzar_habitaciones(jugador, destino)

def escena_biblioteca(jugador):

    print("Estás en la biblioteca.")
    destino = input("Donde quieres ir? [vestibulo,sotano]").lower().strip()
    return avanzar_habitaciones(jugador, destino)

def escena_botica(jugador):

    print("Estás en la botica.")
    destino = input("Donde quieres ir? [vestibulo,capilla]").lower().strip()
    return avanzar_habitaciones(jugador, destino)

def escena_sotano(jugador):

    print("Estás en el sótano.")
    destino = input("Donde quieres ir? [biblioteca,desvan_ritual]")
    return avanzar_habitaciones(jugador, destino).lower().strip()

def escena_capilla(jugador):

    print("Estás en la capilla.")
    destino = input("Donde quieres ir? [botica,desvan_ritual]").lower().strip()
    return avanzar_habitaciones(jugador, destino)

def escena_desvan_ritual(jugador):

    print("Estás en el desván ritual.")
    destino = input("Donde quieres ir? [sotano,capilla]").lower().strip()
    return avanzar_habitaciones(jugador, destino)
