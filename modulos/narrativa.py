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

def escena_sotano(jugador: dict) -> str:
    """Gestiona el combate, la caja fuerte y la siguiente habitación."""

    print("\nHas entrado en el sótano.")

    if not jugador.get("cuervo_derrotado", False):
        monstruo = combate.crear_monstruo("cuervo_sombrio")
        huida = False

        print("¡Un cuervo sombrío te ataca!")

        while mod_jugador.esta_vivo(jugador) and monstruo["vida"] > 0 and not huida:
            print("1. Atacar")
            print("2. Calmarse")
            print("3. Huir")

            opcion = utils.leer_entero("Elige una acción: ", 1, 3)

            if opcion == 1:
                accion = "atacar"
            elif opcion == 2:
                accion = "calmarse"
            else:
                accion = "huir"

            resultado = combate.resolver_turno_combate(
                jugador, monstruo, accion
            )

            print(resultado["mensaje"])
            huida = resultado["huida_exitosa"]

            if resultado["monstruo_derrotado"]:
                jugador["cuervo_derrotado"] = True

    siguiente = "biblioteca"

    if not mod_jugador.esta_vivo(jugador):
        siguiente = "fin"

    elif jugador.get("cuervo_derrotado", False):

        if not jugador.get("caja_resuelta", False):
            print("Encuentras una caja fuerte.")
            print("Pista: el código es el año 1924.")

            intento = utils.leer_texto("Introduce el código: ")
            resultado = puzles.evaluar_codigo_caja_fuerte(
                intento, "1924"
            )

            if resultado[0] == 4:
                print("¡Has conseguido una reliquia!")
                jugador["reliquias"] += 1
                jugador["caja_resuelta"] = True
            else:
                print("Código incorrecto.")

        print("1. Volver a la biblioteca")
        print("2. Ir al desván ritual")

        opcion = utils.leer_entero("Elige una opción: ", 1, 2)

        if opcion == 1:
            siguiente = "biblioteca"
        else:
            siguiente = "desvan_ritual"

    if siguiente != "fin":
        jugador["turno"] += 1

    return siguiente

def escena_capilla(jugador: dict) -> str:
    """Gestiona los acertijos de la capilla y el desplazamiento."""

    print("\nHas entrado en la capilla.")

    if not jugador.get("capilla_resuelta", False):
        print("Encuentras una inscripción misteriosa.")
        print("Pista: el apellido del dueño de la mansión.")

        intento = utils.leer_texto("Introduce la palabra: ")

        if puzles.verificar_palabra_clave(intento, "raven"):
            print("¡Palabra correcta!")
            print("Encuentras un mecanismo con tres palancas.")
            print("Pista: la palanca central es la segura.")

            opcion = utils.leer_texto(
                "Elige izquierda, centro o derecha: ",
                ["izquierda", "centro", "derecha"]
            )

            if puzles.desactivar_mecanismo(opcion, ["centro"]):
                print("¡Has conseguido una reliquia!")
                jugador["reliquias"] += 1
                jugador["capilla_resuelta"] = True
            else:
                print("Has activado una trampa. Pierdes vida.")
                mod_jugador.modificar_vida(jugador, -15)

        else:
            print("Palabra incorrecta. Pierdes cordura.")
            mod_jugador.modificar_cordura(jugador, -10)

    siguiente = "fin"

    if mod_jugador.esta_vivo(jugador):
        print("1. Volver a la botica")
        print("2. Ir al desván ritual")

        opcion = utils.leer_entero("Elige una opción: ", 1, 2)

        if opcion == 1:
            siguiente = "botica"
        else:
            siguiente = "desvan_ritual"

        jugador["turno"] += 1

    return siguiente

def escena_desvan_ritual(jugador: dict) -> str:
    """Gestiona el ritual y las decisiones finales del jugador."""

    print("\nHas entrado en el desván ritual.")
    print("Encuentras un altar rodeado de velas negras.")

    print("1. Resolver el ritual")
    print("2. Aceptar el pacto oscuro")
    print("3. Volver al sótano")
    print("4. Volver a la capilla")

    opcion = utils.leer_entero("Elige una opción: ", 1, 4)

    siguiente = "desvan_ritual"

    if opcion == 1:
        print("Debes descubrir un código de tres cifras.")
        print("Pista: el código está entre 650 y 670.")

        intento = utils.leer_entero("Introduce el código: ", 100, 999)
        resultado = puzles.evaluar_proximidad_ritual(666, intento)

        if resultado == "EXACTO":
            print("¡Has roto la maldición de la mansión!")
            siguiente = "victoria"
        else:
            print("Código incorrecto:", resultado)
            print("Pierdes 15 puntos de cordura.")
            mod_jugador.modificar_cordura(jugador, -15)

    elif opcion == 2:
        print("Has aceptado el pacto oscuro.")
        siguiente = "pacto"

    elif opcion == 3:
        siguiente = "sotano"
        jugador["turno"] += 1

    else:
        siguiente = "capilla"
        jugador["turno"] += 1

    return siguiente