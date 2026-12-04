"""Escenas de la mansión, avance entre estancias y desenlaces.

Nombre: Ali El Ghannay
"""

from modulos import combate
from modulos import jugador as mod_jugador
from modulos import puzles
from modulos import utils


def _avanzar(jugador: dict, destino: str) -> str:
    """Actualiza la habitación y consume un turno de exploración.

    Args:
        jugador: Ficha que se desplaza.
        destino: Identificador de la siguiente estancia o desenlace.

    Returns:
        El identificador de destino, para asignarlo también desde main.
    """
    jugador["turno"] += 1
    jugador["habitacion_actual"] = destino
    return destino


def _ganar_reliquia(jugador: dict, objeto: str = "reliquia") -> None:
    """Registra una reliquia y, si cabe, su objeto asociado en la mochila.

    Args:
        jugador: Ficha que recibe la recompensa.
        objeto: Objeto temático que acompaña a la reliquia.

    Returns:
        None.
    """
    jugador["reliquias"] += 1
    if objeto and not mod_jugador.tiene_item(jugador, objeto):
        mod_jugador.agregar_item(jugador, objeto)


def _combatir(jugador: dict, tipo: str) -> bool:
    """Gestiona un combate por turnos hasta huir, vencer o caer.

    Args:
        jugador: Ficha del personaje, que se modifica durante el combate.
        tipo: Tipo de criatura del bestiario.

    Returns:
        True si el personaje venció o escapó; False si cayó en combate.
    """
    monstruo = combate.crear_monstruo(tipo)
    print(f"\nUn/a {monstruo['nombre'].replace('_', ' ')} te corta el paso.")
    while mod_jugador.esta_vivo(jugador) and monstruo["vida"] > 0:
        accion = utils.leer_texto(
            "Acción (atacar, huir, calmarse, usar_item): ",
            opciones_validas=["atacar", "huir", "calmarse", "usar_item"],
        )
        objeto = ""
        if accion == "usar_item":
            if not jugador["inventario"]:
                print("No tienes objetos en la mochila.")
                continue
            objeto = utils.leer_texto(
                f"Objeto ({', '.join(jugador['inventario'])}): ",
                opciones_validas=jugador["inventario"],
            )
        resultado = combate.resolver_turno_combate(
            jugador,
            monstruo,
            accion,
            objeto=objeto,
        )
        print(resultado["mensaje"])
        if resultado["huida_exitosa"]:
            return True
    return mod_jugador.esta_vivo(jugador)


def escena_vestibulo(jugador: dict) -> str:
    """Presenta el reloj del vestíbulo y permite elegir la primera ruta.

    Args:
        jugador: Ficha del personaje.

    Returns:
        Identificador de la siguiente estancia.
    """
    print("\nVestíbulo: un reloj detenido señala las once. Una inscripción dice: «Tres horas».")
    respuesta = utils.leer_entero("¿Qué hora marcará después?", 1, 12)
    if puzles.calcular_hora_reloj(11, 3) == respuesta:
        print("El reloj da tres campanadas y revela una reliquia.")
        _ganar_reliquia(jugador)
    else:
        print("El mecanismo no cede, pero descubres el paso a la biblioteca.")
    print("Dos puertas llevan a la biblioteca o a la botica.")
    destino = utils.leer_texto(
        "¿Adónde vas? (biblioteca/botica): ",
        opciones_validas=["biblioteca", "botica"],
    )
    return _avanzar(jugador, destino)


def escena_biblioteca(jugador: dict) -> str:
    """Plantea el código de la caja fuerte y abre el acceso al ala este.

    Args:
        jugador: Ficha del personaje.

    Returns:
        Identificador de la siguiente estancia.
    """
    print("\nBiblioteca: sobre una caja fuerte hay tres ruedas y una nota: 382.")
    for intento_num in range(1, 4):
        intento = str(utils.leer_entero("Introduce el código de tres cifras:", 100, 999))
        aciertos, desplazados = puzles.evaluar_codigo_caja_fuerte(intento, "382")
        if aciertos == 3:
            print("La caja se abre; encuentras una reliquia.")
            _ganar_reliquia(jugador)
            break
        if intento_num < 3:
            print(f"Coinciden {aciertos} cifras en su lugar y {desplazados} en otra posición.")
    else:
        print("La caja permanece cerrada.")

    destino = utils.leer_texto(
        "El pasillo conduce a botica o sótano (botica/sotano): ",
        opciones_validas=["botica", "sotano"],
    )
    return _avanzar(jugador, destino)


def escena_botica(jugador: dict) -> str:
    """Permite recoger un tónico y escoger el siguiente pasaje.

    Args:
        jugador: Ficha del personaje.

    Returns:
        Identificador de la siguiente estancia.
    """
    print("\nBotica: entre frascos rotos encuentras un tónico sin etiqueta.")
    if mod_jugador.agregar_item(jugador, "tonico"):
        print("Guardas el tónico en la mochila.")
    else:
        print("La mochila está llena o ya llevas un tónico.")
    destino = utils.leer_texto(
        "Puedes ir al sótano o a la capilla (sotano/capilla): ",
        opciones_validas=["sotano", "capilla"],
    )
    return _avanzar(jugador, destino)


def escena_sotano(jugador: dict) -> str:
    """Enfrenta al jugador con el cuervo sombrío del sótano.

    Args:
        jugador: Ficha del personaje.

    Returns:
        capilla si sobrevive o huye; fin si cae.
    """
    print("\nSótano: un cuervo sombrío custodia las escaleras de salida.")
    if not _combatir(jugador, "cuervo_sombrio"):
        return _avanzar(jugador, "fin")
    return _avanzar(jugador, "capilla")


def escena_capilla(jugador: dict) -> str:
    """Ofrece desactivar un mecanismo y elegir entre huir o seguir.

    Args:
        jugador: Ficha del personaje.

    Returns:
        desvan_ritual o victoria, según la elección.
    """
    print("\nCapilla: tres palancas llevan marcas rojas, azules y negras.")
    palanca = utils.leer_texto(
        "¿Qué palanca accionas? (roja/azul/negra): ",
        opciones_validas=["roja", "azul", "negra"],
    )
    if puzles.desactivar_mecanismo(palanca, ["azul", "engranaje"]):
        print("La palanca azul detiene el mecanismo y libera una reliquia.")
        _ganar_reliquia(jugador)
    opcion = utils.leer_texto(
        "¿Huyes por la puerta lateral o subes al desván? (huir/seguir): ",
        opciones_validas=["huir", "seguir"],
    )
    destino = "victoria" if opcion == "huir" else "desvan_ritual"
    return _avanzar(jugador, destino)


def escena_desvan_ritual(jugador: dict) -> str:
    """Resuelve el encuentro final y permite romper el sello o pactar.

    Args:
        jugador: Ficha del personaje.

    Returns:
        victoria, pacto o fin según el resultado de la escena.
    """
    print("\nDesván ritual: el doctor de la plaga protege el sello de la mansión.")
    if not _combatir(jugador, "doctor_plaga"):
        return _avanzar(jugador, "fin")
    if not mod_jugador.esta_vivo(jugador):
        return _avanzar(jugador, "fin")

    opcion = utils.leer_texto(
        "El sello ofrece poder a cambio de tu voluntad. ¿Romperlo o pactar? (romper/pactar): ",
        opciones_validas=["romper", "pactar"],
    )
    if opcion == "pactar":
        return _avanzar(jugador, "pacto")

    palabra = utils.leer_texto("Pronuncia la palabra que abre el alba: ")
    if puzles.verificar_palabra_clave(palabra, "alba"):
        print("La luz del amanecer rompe el sello.")
        return _avanzar(jugador, "victoria")
    print("El sello resiste y la niebla te atrapa.")
    return _avanzar(jugador, "fin")


def determinar_final(
    jugador: dict,
    escapo_con_exito: bool,
    pacto_aceptado: bool = False,
) -> tuple:
    """Selecciona el desenlace respetando el orden de prioridad del contrato.

    Args:
        jugador: Estado final del personaje.
        escapo_con_exito: Indica si salió de la mansión con vida.
        pacto_aceptado: Indica si aceptó el pacto oscuro.

    Returns:
        Tupla con el código del desenlace y su descripción.
    """
    if jugador["vida"] <= 0:
        return ("colapso_fisico", "La mansión vence tu cuerpo y te desplomas entre la niebla.")
    if jugador["cordura"] <= 0:
        return ("locura_eterna", "Tu mente queda atrapada para siempre en los pasillos del caserón.")
    if pacto_aceptado:
        return ("pacto_sombrio", "El poder del doctor te acompaña, pero la mansión reclama tu voluntad.")
    if (
        escapo_con_exito
        and jugador["reliquias"] >= 2
        and jugador["vida"] >= 50
        and jugador["cordura"] >= 50
    ):
        return ("victoria_legendaria", "Escapas con las reliquias y conservas cuerpo y mente. El alba rompe la maldición.")
    if escapo_con_exito and jugador["reliquias"] >= 1:
        return ("victoria_agonica", "Logras escapar con una reliquia, aunque la mansión deja profundas heridas.")
    if escapo_con_exito and jugador["reliquias"] == 0:
        return ("huida_cobarde", "Escapas con vida, pero sin pruebas ni reliquias que expliquen el misterio.")
    return ("atrapado_en_la_niebla", "La niebla vuelve a cerrar las puertas y la mansión te retiene.")
