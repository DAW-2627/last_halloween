# Estancias y Finales
from . import utils
from . import puzles
from . import combate
import random
'''
Bueno intente hacer el juego :), no esta del todo bien pero bueno, quedan algunas cosas como que en el combate se pueda utilizar los objetos pero bueno.
La ortografia si q esta mal, no se escribir. Lo intentare arreglar en proximas entregas <3.
'''


'''
El grafo de exploracion con las 6 estacias requeridas 
'''
estancias = [
    "vestibulo",
    "biblioteca",
    "botica",
    "sotano",
    "capilla",
    "desvan_ritual"
]

def escena_vestibulo(jugador: dict) -> str:
    '''
    Tiene que hacer la escena de la entrada principal.
    Aqui es donde estara el reloj del pendulo.
    calcular_hora_relog

    Logros q se conseguien aqui:
    - Cruzar el Umbral
    - Tiempo prestado
    - Cordura intacta (Este logro sera mientra avanza los turnos puede perderlo.)
    '''
    print("---- VESTIBULO ----")
    print("Cruzaste por el umbral de la mansion...")
    print("Delante tuyo tienes un viejo reloj de pendulo que marca las horas.")
    print("------------------")
    print("[1] Resolver el puzle del reloj de pendulo, luego vas directamente a al biblioteca.")
    print("[2] Ignorar el reloj y avanzar a la biblioteca.")
    print("[3] Bajar directamente al sotano.")
    opcion = utils.leer_entero("Elige tu opcion", 1, 3)
    estancia_siguiente = "biblioteca"
    jugador["turno"] = jugador.get("turno") + 1
    if opcion == 1:
        hora_reloj = utils.leer_entero("Que hora marca si sumas 4 horas a las 7?: ", 1, 12)
        if hora_reloj == puzles.calcular_hora_reloj(7, 4):
            print("Lo resolviste! Obtuviste una reliquia!")
            jugador["reliquias"] = jugador.get("reliquias") + 1
        else:
            print("El reloj no esta de acuerdo contigo..")
        estancia_siguiente = "biblioteca"
    elif opcion == 2:
        estancia_siguiente = "biblioteca"
    else:
        estancia_siguiente = "sotano"
    return estancia_siguiente

def escena_biblioteca(jugador: dict) -> str:
    '''
    Tiene que hacer la escena de como una sala de investigacion y pistas.
    Aqui presentara el acertijo del anagrama para el logro Grimorio de Raven.
    verificar_palabra_clave
    - Podria hacer que al descifrarlo el jugador pueda descubrioir la debilidad especifica de los enemigos que tenga.
    - Obtiene una reliquia.
    '''
    print("---- Biblioteca ----")
    print("Estas rodeado de estanterias llenas de polvos con libros demasiado antiguos en la oscuridad..")
    print("Ves un atril con un libro abierto y una luz brillante..")
    print("Lees un poco y te das cuenta que es un anagrama.. de Raven!")
    print("------------------")
    print("[1] Intentar descifrar el anagrama.")
    print("[2] Pasar del libro y mirar por las estanterias.")
    print("[3] Avanzar a la botica.")

    opcion = utils.leer_entero("Elige tu opcion", 1, 3)
    jugador["turno"] = jugador.get("turno") + 1
    estancia_siguiente = "botica"

    if opcion == 1:
        palabra = input("Introduce la plabra clave descifrada: ").strip()
        solucion_correcta = "raven"
        correcto = puzles.verificar_palabra_clave(palabra, solucion_correcta)

        if correcto:
            print("Has descifrado El Grimorio de Raven!")
            print("Conseguiste una reliquia!")
            jugador["reliquias"] = jugador.get("reliquias") + 1
        else:
            print("El anagrama no es correcto...se te va a acabar el tiempo..")
        estancia_siguiente = "botica"
    elif opcion == 2:
        print("Te pones a busacr entre estanterias y libros.. y nada..")
        estancia_siguiente = "botica"
    else:
        estancia_siguiente = "botica"
    return estancia_siguiente

def escena_botica(jugador: dict) -> str:
    '''
    Tiene que hacer la escena de como una sala de recursos y curacion.
    Aqui le dara la opcion al usuario de poder conseguir el "tonico": pero mediante un puzle.
    evaluar_codigo_caja_fuerte
    Si lo llega a lograr el jugador consigue:
    - El tonico en su mochila/inventario.
    - Activa el logro de Esencia Vital.
    - Si falla no le da nada, pero puede que le baje la cordura o la vida.
    '''
    print("---- Botica ----")
    print("Entraste a la botica, donde tienes delante estantes llenos de frascos raros y una caja fuerte.")
    print("Que abra dentro de la caja fuerte...")
    print("------------------")
    print("[1] Intentar abrir la caja fuerte.")
    print("[2] Buscar objetos rapido.")
    print("[3] Avanzar al sotano.")

    opcion = utils.leer_entero("Elige tu opcion", 1, 3)
    jugador["turno"] = jugador.get("turno") + 1
    estancia_siguiente = "sotano"

    if opcion == 1:
        codigo_usuario = input("Introduce el codigo secreto (0000): ").strip()
        codigo_secreto = "2468"
        # Comrpueba si acerto algun numero
        aciertos_posicion, aciertos_fuera_posicion = puzles.evaluar_codigo_caja_fuerte(codigo_usuario, codigo_secreto)
        print(f"Resultados = Aciertos exactos: {aciertos_posicion}, Fuera de posicion: {aciertos_fuera_posicion}")

        # Comprueba si a acertado todos los numeros
        if aciertos_posicion == len(codigo_secreto):
            print("Has abierto la caja fuerte! Conseguiste el tonico!")
            mochila = jugador.get("inventario", [])
            if "tonico" not in mochila:
                mochila.append("tonico")
                jugador["inventario"] = mochila
        else:
            print("El codigo que pusiste no es del todo correcto...")
            print("Perdiste un poco de cordura...")
            jugador["cordura"] = jugador.get("cordura") - 10
        estancia_siguiente = "sotano"

    return estancia_siguiente

def escena_sotano(jugador: dict) -> str:
    '''
    Tiene que hacer la escena de como una zona de peligro y trampa.
    El jugador se encuentra en la trampa de de calderas pero puede elejior si frenarla.
    desactivar_mecanismo
    Lo que logra:
    Logro de pulso de cirujano.
    '''
    print("---- Sotano ----")
    print("El sotano esta lleno de calderas que echan humo...puedes frenarlas..")
    print("Quieres?")
    print("------------------")
    print("[1] Intentar desactivar el mecanismo de las calderas.")
    print("[2] Huir desesperadamente..")
    opcion = utils.leer_entero("Elige tu opcion", 1, 2)
    jugador["turno"] = jugador.get("turno") + 1
    estancia_siguiente = "capilla"

    if opcion == 1:
        print("Analizas el panel de control de la caldera y ves que hay 5 valvulas..")
        opcion_manipular = utils.leer_entero("Eligue que valvula manipular [1-5]: ", 1, 5)
        opciones_seguras = ["2"] # Tiene que estar con "" ya que luego lo tiene que cojer como texto
        desactivar = puzles.desactivar_mecanismo(str(opcion_manipular), opciones_seguras) # str porque en la funcion en la parte de puzles dice que opcion_elegida es un string

        if desactivar:
            print("Enhorabuena! desactivaste la caldera...")
            jugador["logro_pulso_cirujano"] = True
        else:
            print("Fallaste a la hora de desactivarlo.. Encima te hiciste danyo..")
            jugador["vida"] = jugador.get("vida") - 40
        print("A donde quieres diriguirte ahora?")
        print("[1] Ir hacia la capilla.")
        print("[2] Subir al desvan")
        destino = utils.leer_entero("Eligue tu destino: ", 1, 2)

        if destino == 1:
            estancia_siguiente = "capilla"
        else:
            estancia_siguiente = "desvan_ritual"

    return estancia_siguiente

def escena_capilla(jugador: dict) -> str:
    '''
    Tiene que hacer la escena de como enfretammiento y tentacion.
    Abra un combate con el montruo, si el jugador usa el objeto que es para la debilidad de el oponente:
    - Ganara el logro de debilidad arcano.
    Despues del combate, lo que son las sombras le ofreceran al jugador un trato.
    - Si acepta Ganara el logro de suervo de la niebla.
    (combate + pacto)
    '''
    print("---- Capilla ----")
    print("Miras a la capilla y ves una presencia muy extranya tapandola..")
    print("------------------")
    print("[1] Te enfrentas al monstruo..?.")
    print("[2] Intentas evitar el combate.")
    opcion = utils.leer_entero("Elige tu opcion", 1, 2)
    jugador["turno"] = jugador.get("turno") + 1
    estancia_siguiente = "desvan_ritual"

    if opcion == 1:
        tipo = random.choice(list(combate.bestiario.keys())) # Saco del diccionario bestiario los nombres de los montruos
        monstruo = combate.crear_monstruo(tipo)
        print(f"Se dio la vuelta el {monstruo['nombre']} (Vida: {monstruo['vida']})!")
        combate_activo = True
        while combate_activo and monstruo["vida"] > 0 and jugador.get("vida") > 0:
            print(" [1] Atacar | [2] Calmarse | [3] Huir")
            # Me falta la opcion 4 de el objeto pero no me da mas la cabeza y el tiempo lo siento.
            accion = utils.leer_entero("Eligue que quieres hacer", 1, 3)

            if accion == 1:
                pelea = combate.resolver_turno_combate(jugador, monstruo, "atacar")
            elif accion == 2:
                pelea = combate.resolver_turno_combate(jugador, monstruo, "calmarse")
            elif accion == 3:
                pelea = combate.resolver_turno_combate(jugador, monstruo, "huir")

            print(pelea["mensaje"])
            jugador["vida"] = jugador.get("vida") - pelea["dano_monstruo_recibido"] # Dano_monstruo_recibido realmente es el danyo que hace
            jugador["cordura"] = jugador.get("cordura") + pelea["cordura_cambio"]

            if pelea["monstruo_derrotado"] or pelea ["huida_exitosa"]:
                combate_activo = False
        if jugador.get("vida") <= 0:
            if monstruo["vida"] <= 0:
                inventario  = jugador.get("inventario", []) # El [] es por si no pilla inventario el programa, entonces se guardan las cosas en una lista vacia.
                if monstruo.get("debilidad") in inventario:
                    print("Usaste su debilidad y ganaste el logro arcano!")
                    jugador["logro_debilidad_arcana"] = True
            print("Las sombras te ofrecen un pacto oscuro..")
            print("[1] Aceptar el pacto.")
            print("[2] Rechazarlo.")
            trato = utils.leer_entero("Que decides?: ", 1, 2)
            if trato == 1:
                print("Aceptar el trato. Logro Siervo de la Niebla conseguido!")
                jugador["logro_siervo_niebla"] = True
                jugador["pacto_aceptado"] = True
                estancia_siguiente = "pacto" # Por lo que vi en el main, pacto es para salir del bucle de exploracion ya que ya termino :)
        else:
            print("Has caido en la capilla... te quedaste en la osucaridad para siempre..")
    return estancia_siguiente

def escena_desvan_ritual(jugador: dict) -> str:
    '''
    Tiene que hacer la escena del climax final.
    Aqui comprovara cuantas reliquias para activar el logro de reliquias del cuervo y poder sellar el ritual.
    evaluar_proximidad_ritual
    '''
    print("---- Desvan_Ritual ----")
    print("Has llegado a lo mas alto de la mansion....")
    print("El circulo del ritual esta brillando con demasiada fuerza..")
    print("------------------")
    print("[1] Intentar sellar el ritual.")
    print("[2] Observar y esperar.")
    print("[3] Volver al vestibulo.")

    opcion = utils.leer_entero("Elige tu opcion", 1, 3)
    jugador["turno"] = jugador.get("turno") + 1

    estancia_siguiente = "vestibulo"
    if opcion == 1:
        reliquias = jugador.get("reliquias")
        if reliquias >= 1:
            print("Reunes los elementos necesarios y terminas sellando el ritual con exito!")
            jugador["logro_reliquias_cuervo"] = True
            estancia_siguiente = "victoria" # Por lo q vi en el main, para salir con exito es con esto.
        else:
            print("Necesitas mas... vuelve para vestibulo.") 
            estancia_siguiente = "vestibulo"
    else:
        print("El tiempo se te agota... vuelves al vestibulo.")
        estancia_siguiente = "vestibulo"
    return estancia_siguiente

def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    '''
    Tiene que evaluar el desenlace y devolver (codigo_final, descripcion) segun la prioridad:
    colpaso_fisico, locura_eterna, pacto_sombrio, victoria_legendaria, victoria_agonica, huida_cobarde, atrapado_en_la_niebla.
    '''
    vida = jugador.get("vida", 0)
    cordura = jugador.get("cordura", 0)
    reliquias = jugador.get("reliquias", 0)
    turno = jugador.get("turno", 1)

    # Las cosas que le puede pasar al jugador dependiendo su vida, cordura y ciertas cosas como pactos o si escapo. Tambien si se pasa de los turnos
    if vida <= 0:
        final = ("colapso_fisico", "Terminaste teniendo un colapso fisico.")
    elif cordura <= 0:
        final = ("locura_eterna", "Te volviste demasiado loco...")
    elif pacto_aceptado:
        final = ("pacto_sombrio", "Has sellado un pacto oscuro...solo por tu supervivencia.")
    elif escapo_con_exito and turno <= 12: 
        if escapo_con_exito and reliquias >= 2 and vida >= 50 and cordura >= 50:
            final = ("victoria_legendaria", "Has escapado con religuias y sin volverte chalao.")
        elif escapo_con_exito and reliquias >= 1 and (vida < 50 or cordura < 50):
            final = ("victoria_agonica", "Has podido salir con al menos 1 reliquia..pero tu vida y tu cordura es para mirarsela..")
        else:
            final = ("huida_cobarde", "Escapaste con vida pero sin nada..gallina.")
    else:
        final = ("atrapado_en_la_niebla", "Te termino comiendo la niebla..")
    return final