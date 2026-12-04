def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    codigo = ""
    texto = ""

    if jugador["vida"] <= 0:
        codigo = "colapso_fisico"
        texto = "Has muerto Loser. Tu cuerpecito no ha resistido"
    elif jugador["cordura"] <= 0:
        codigo = "locura_eterna"
        texto = "Has perdido la cordura para siempre tontin."
    elif jugador["vida"] <= 0:
        codigo = "pacto_sombrio"
        texto = "Has hecho un pacto oscuro buuuu "   
    elif escapo_con_exito and jugador["reliquias"] >= 2 :
        if jugador["vida"] >= 50 and jugador["cordura"] >=50:
            codigo = "victoria_agonica"
            texto = "Escapas con una reliquia, peero estás muy debilucho." 
    elif escapo_con_exito and jugador["reliquias"] == 0:
        codigo = "huida_cobarde"
        texo = "Escapas con vida 'WEEEEE', pero sin ninguna reliquia pringui "   
    else:
        codigo = "atrapado_en_la_niebla"
        texto = "Que pena, no logras escapar a tiempo. La niebla te ha alcanzado. :)"  
        texto = "¡HASTA LA PRÓXIMA!"   
    
    return (codigo, texto)