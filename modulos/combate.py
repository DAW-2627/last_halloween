"""Bestiario y resolución determinista o aleatoria de combates por turnos.

Nombre: Ali El Ghannay
"""

from modulos import jugador as mod_jugador
from modulos import utils


def crear_monstruo(tipo: str) -> dict:
    """Crea una copia de los atributos base de una criatura.

    Args:
        tipo: Identificador de la criatura.

    Returns:
        Diccionario independiente con vida, ataque, debilidad y huida.
    """
    bestiario = {
        "cuervo_sombrio": (40, 6, 12, "linterna", 50),
        "espectro": (55, 8, 16, "vela_negra", 35),
        "doctor_plaga": (75, 12, 20, "amuleto", 20),
        "dama_del_velo": (95, 15, 25, "bisturi", 10),
    }
    nombre = str(tipo).strip().lower()
    if nombre not in bestiario:
        nombre = "cuervo_sombrio"
    vida, ataque_min, ataque_max, debilidad, probabilidad_huida = bestiario[nombre]
    return {
        "nombre": nombre,
        "vida": vida,
        "vida_max": vida,
        "ataque_min": ataque_min,
        "ataque_max": ataque_max,
        "debilidad": debilidad,
        "probabilidad_huida": probabilidad_huida,
    }


def calcular_dano_jugador(
    jugador: dict, monstruo: dict, dados_manuales: int = None
) -> tuple:
    """Calcula el ataque del jugador y el crítico por debilidad.

    Args:
        jugador: Ficha del atacante.
        monstruo: Criatura atacada.
        dados_manuales: Suma forzada de los dos dados, si se indica.

    Returns:
        Tupla (daño total, indicador de crítico).
    """
    dano_base = utils.tirar_dados(6, 2, valor_forzado=dados_manuales)
    es_critico = mod_jugador.tiene_item(jugador, monstruo["debilidad"])
    return (dano_base + (10 if es_critico else 0), es_critico)


def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    """Genera el daño enemigo dentro del intervalo de ataque del monstruo.

    Args:
        monstruo: Criatura que ataca.
        dado_manual: Daño determinista opcional para pruebas.

    Returns:
        Daño entero acotado entre ataque_min y ataque_max.
    """
    minimo = monstruo["ataque_min"]
    maximo = monstruo["ataque_max"]
    if dado_manual is not None:
        return max(minimo, min(maximo, dado_manual))
    return utils.random.randint(minimo, maximo)


def resolver_turno_combate(
    jugador: dict,
    monstruo: dict,
    accion: str,
    objeto: str = "",
    tirada_huida: int = None,
    dano_jugador_manual: int = None,
    dano_monstruo_manual: int = None,
) -> dict:
    """Resuelve una acción de combate y actualiza las dos fichas.

    Args:
        jugador: Ficha del personaje.
        monstruo: Ficha de la criatura, modificada si recibe un ataque.
        accion: atacar, huir, calmarse o usar_item.
        objeto: Objeto consumible que se intenta usar.
        tirada_huida: Tirada determinista de 1 a 100 para huir.
        dano_jugador_manual: Daño determinista del jugador.
        dano_monstruo_manual: Daño determinista del monstruo.

    Returns:
        Diccionario con resultado de huida, daños, cambio de cordura,
        derrota del monstruo y mensaje del turno.
    """
    accion = str(accion).strip().lower()
    resultado = {
        "huida_exitosa": False,
        "dano_monstruo_recibido": 0,
        "dano_jugador_recibido": 0,
        "cordura_cambio": 0,
        "monstruo_derrotado": monstruo["vida"] <= 0,
        "mensaje": "",
    }

    if accion not in {"huir", "atacar", "calmarse", "usar_item"}:
        resultado["mensaje"] = "Acción de combate no válida."
        return resultado
    if resultado["monstruo_derrotado"]:
        resultado["mensaje"] = f"{monstruo['nombre']} ya ha sido derrotado."
        return resultado

    if accion == "huir":
        huida = utils.comprobar_probabilidad(
            monstruo["probabilidad_huida"], valor_azar=tirada_huida
        )
        resultado["huida_exitosa"] = huida
        if huida:
            resultado["mensaje"] = "Has logrado escapar del combate."
            return resultado
        resultado["mensaje"] = "No has podido huir."

    elif accion == "atacar":
        dano, es_critico = calcular_dano_jugador(
            jugador, monstruo, dados_manuales=dano_jugador_manual
        )
        monstruo["vida"] -= dano
        resultado["dano_jugador_recibido"] = dano
        resultado["monstruo_derrotado"] = monstruo["vida"] <= 0
        resultado["mensaje"] = (
            f"Golpe crítico: {dano} puntos de daño."
            if es_critico
            else f"Has infligido {dano} puntos de daño."
        )
        if resultado["monstruo_derrotado"]:
            resultado["mensaje"] += f" {monstruo['nombre']} ha sido derrotado."
            return resultado

    elif accion == "calmarse":
        cordura_antes = jugador["cordura"]
        mod_jugador.modificar_cordura(jugador, 15)
        resultado["cordura_cambio"] = jugador["cordura"] - cordura_antes
        resultado["mensaje"] = "Respiras hondo y recuperas cordura."

    else:  # usar_item
        cordura_antes = jugador["cordura"]
        mensaje_item = mod_jugador.usar_item(jugador, objeto)
        resultado["cordura_cambio"] = jugador["cordura"] - cordura_antes
        resultado["mensaje"] = mensaje_item
        if mensaje_item.startswith("No tienes ") or "no es un objeto consumible" in mensaje_item:
            return resultado

    dano_recibido = calcular_dano_monstruo(
        monstruo, dado_manual=dano_monstruo_manual
    )
    if accion == "calmarse":
        dano_recibido //= 2
    mod_jugador.modificar_vida(jugador, -dano_recibido)
    resultado["dano_monstruo_recibido"] = dano_recibido
    if accion == "huir":
        resultado["mensaje"] += f" La criatura te inflige {dano_recibido} puntos de daño."
    else:
        resultado["mensaje"] += f" La criatura contraataca e inflige {dano_recibido} puntos de daño."
    return resultado
