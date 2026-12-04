
mapa = {
    "vestibulo": ["biblioteca", "botica"],
    "biblioteca": ["vestibulo","sotano"],
    "botica": ["vestibulo", "capilla"],
    "capilla": ["botica", "desvan_de_rituales"],
    "desvan_de_rituales": ["capilla", "sotano"],
    "sotano": ["biblioteca", "desvan_de_rituales"]

}



def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    reliquias = jugador["reliquias"]
    turno = jugador["turno"]

    if jugador["vida"] <= 0:
        final = ("colapso_fisico", "El jugador ha sucumbido a sus heridas y no puede continuar su aventura.")
    elif jugador["vida"] > 0 and jugador["cordura"] <= 0:
        final = ("locura_eterna","El jugador no logra poner en orden sus ideas y sucumbe a la locura")
    elif pacto_aceptado == True:
        final = ("pacto_sombrio","El jugador acepta el pacto y sucumbe a la oscuridad")
    elif escapo_con_exito == True and reliquias >=2 and jugador["vida"]>=50 and jugador["cordura"]>=50:
        final= ("victoria_legendaria","El jugador escapa sin mucho esfuerzo y con las reliquias en su poder")
    elif escapo_con_exito == True and reliquias >=1 and (jugador["vida"]<50 or jugador["cordura"]<50):
        final =("victoria_agonica","El jugador con suerte logro escapar")
    elif escapo_con_exito == True and reliquias == 0:
        final=("huida_cobarde","El jugador huye despavorido sin cumplir su objetivo")
    elif turno > 12 or escapo_con_exito == False:
        final=("atrapado_en_la_niebla","El jugador fracasa y queda atrapado en la niebla")
    return final 
        
        