from modulos import utils
from modulos import jugador as mod_jugador
from modulos import puzles
from modulos import combate

def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    """Determina el final de la historia segun el estado del jugador y las decisiones tomadas."""
    vida = jugador["vida"]
    cordura = jugador["cordura"]
    reliquias = jugador["reliquias"]
    turno = jugador["turno"]

    if vida <= 0:
        codigo_final = "colapso_fisico"
        descripcion = "El jugador no ha sobrevivido."

    elif cordura <= 0:
        codigo_final = "locura_eterna"
        descripcion = "El jugador ha perdido completamente la cordura."

    elif pacto_aceptado == True:
        codigo_final = "pacto_sombrio"
        descripcion = "El jugador ha aceptado el pacto oscuro."

    elif escapo_con_exito == True and reliquias >= 2 and vida >= 50 and cordura >= 50:
        codigo_final = "victoria_legendaria"
        descripcion = "El jugador ha escapado y ha roto la maldicion."

    elif escapo_con_exito == True and reliquias >= 1 and (vida < 50 or cordura < 50):
        codigo_final = "victoria_agonica"
        descripcion = "El jugador ha escapado en condiciones criticas."

    elif escapo_con_exito == True and reliquias == 0:
        codigo_final = "huida_cobarde"
        descripcion = "El jugador ha escapado sin conseguir reliquias."

    elif turno > 12 or escapo_con_exito == False:
        codigo_final = "atrapado_en_la_niebla"
        descripcion = "El jugador no ha conseguido escapar."

    else:
        codigo_final = "victoria_agonica"
        descripcion = "El jugador ha escapado con una sola reliquia."

    return codigo_final, descripcion

def escena_vestibulo(jugador: dict) -> str:
    """Permite al jugador elegir la siguiente habitación."""

    print("\nHas entrado en el vestíbulo.")
    print("1. Ir a la biblioteca")
    print("2. Ir a la botica")

    opcion = utils.leer_entero("Elige una opción: ", 1, 2)

    if opcion == 1:
        siguiente = "biblioteca"
    else:
        siguiente = "botica"

    jugador["turno"] += 1

    return siguiente

def escena_biblioteca(jugador: dict) -> str:
    """Resuelve el acertijo del reloj y devuelve la siguiente habitación."""

    print("\nHas entrado en la biblioteca.")

    if jugador.get("reloj_resuelto", False) == False:
        print("Encuentras un reloj que marca las 10.")
        print("¿Qué hora marcará después de sumar 5 horas?")

        respuesta = utils.leer_entero("Respuesta: ", 1, 12)
        solucion = puzles.calcular_hora_reloj(10, 5)

        if respuesta == solucion:
            print("¡Correcto! Has conseguido una reliquia.")
            jugador["reliquias"] += 1
            jugador["reloj_resuelto"] = True
        else:
            print("Respuesta incorrecta. Pierdes cordura.")
            mod_jugador.modificar_cordura(jugador, -10)

    print("1. Volver al vestíbulo")
    print("2. Ir al sótano")

    opcion = utils.leer_entero("Elige una opción: ", 1, 2)

    if opcion == 1:
        siguiente = "vestibulo"
    else:
        siguiente = "sotano"

    jugador["turno"] += 1

    return siguiente

def escena_botica(jugador: dict) -> str:
    """Permite recoger un tónico y elegir la siguiente habitación."""

    print("\nHas entrado en la botica.")

    if jugador.get("tonico_recogido", False) == False:
        print("Encuentras un tónico sobre una mesa.")

        if mod_jugador.agregar_item(jugador, "tonico"):
            print("Has guardado el tónico en tu inventario.")
            jugador["tonico_recogido"] = True
        else:
            print("No puedes guardar el tónico.")
    else:
        print("Ya has recogido el tónico de esta habitación.")

    print("1. Volver al vestíbulo")
    print("2. Ir a la capilla")

    opcion = utils.leer_entero("Elige una opción: ", 1, 2)

    if opcion == 1:
        siguiente = "vestibulo"
    else:
        siguiente = "capilla"

    jugador["turno"] += 1

    return siguiente