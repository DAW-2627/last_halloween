#!/usr/bin/env python3
"""Punto de entrada para jugar en consola a El Último Halloween.

Nombre: Ali El Ghannay
"""

from modulos import jugador
from modulos import narrativa
from modulos import utils


def main() -> None:
    """Crea al investigador, recorre la mansión y muestra el desenlace."""
    print("=" * 60)
    print("  EL ÚLTIMO HALLOWEEN: LA MANSIÓN DEL CUERVO (1924)")
    print("=" * 60)
    print("\nBienvenido/a a la última noche de noviembre.")

    nombre = utils.leer_texto("Nombre del personaje: ")
    print("\nElige tu arquetipo:")
    print("1) Detective, resistente y equipado con una linterna")
    print("2) Ocultista, experto en lo arcano y equipado con un amuleto")
    print("3) Médico, equilibrado y equipado con un botiquín")
    opcion = utils.leer_entero("Arquetipo", 1, 3)
    arquetipos = {1: "detective", 2: "ocultista", 3: "medico"}
    personaje = jugador.crear_jugador(nombre, arquetipos[opcion])
    print(f"\nLa verja se cierra a tus espaldas, {personaje['nombre']}.")

    escenas = {
        "vestibulo": narrativa.escena_vestibulo,
        "biblioteca": narrativa.escena_biblioteca,
        "botica": narrativa.escena_botica,
        "sotano": narrativa.escena_sotano,
        "capilla": narrativa.escena_capilla,
        "desvan_ritual": narrativa.escena_desvan_ritual,
    }
    escapo = False
    pacto = False

    while jugador.esta_vivo(personaje):
        sala = personaje["habitacion_actual"]
        if sala not in escenas:
            break
        print("\n" + jugador.obtener_estado_formateado(personaje))
        personaje["habitacion_actual"] = escenas[sala](personaje)
        destino = personaje["habitacion_actual"]
        if destino == "victoria":
            escapo = True
            break
        if destino == "pacto":
            pacto = True
            break
        if personaje["turno"] > 12:
            print("\nLas doce campanadas resuenan. La niebla cierra la mansión.")
            break

    codigo, descripcion = narrativa.determinar_final(personaje, escapo, pacto)
    print("\n" + "=" * 60)
    print(f"DESENLACE: {codigo.upper()}")
    print("=" * 60)
    print(descripcion)


if __name__ == "__main__":
    main()
