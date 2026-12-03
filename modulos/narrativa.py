def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    """
    Esta funcion sirve para determinar cual sera el mensaje final del juego, segun las estadísticas 
    del diccionario del jugador.
    """

    resultado = ("", "")

    if jugador["vida"] <= 0:
        resultado = ("colapso_fisico", "Tus heridas son mortales y pierdes la vida en la mansión.")
    elif jugador["vida"] > 0 and jugador["cordura"] <= 0:
        resultado = ("locura_eterna", "Logras escapar de la mansión, pero no vuelves a ser el mismo.")
    elif pacto_aceptado == True:
        resultado = ("pacto_sombrio", "Pactas con el cuervo y te conviertes en el dueño de la mansión.")
    elif jugador["vida"] >= 50 and jugador["cordura"] >= 50 and escapo_con_exito == True and jugador["reliquias"] >= 2:
        resultado = ("victoria_legendaria", "Logras escapar heroicamente con las reliquias.")
    elif escapo_con_exito == True and jugador["reliquias"] >= 1:
        resultado = ("victoria_agonica", "Consigues escapar con una reliquia al menos, pero con secuelas permanentes.")
    elif escapo_con_exito == True and jugador["reliquias"] == 0:
        resultado = ("huida_cobarde", "Huyes de la mansión, pero con las manos vacías.")
    else:
        resultado = ("atrapado_en_la_niebla", "Te quedas encerrado en la mansión para siempre.")
    return resultado