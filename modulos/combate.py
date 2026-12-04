import random
from modulos.utils import tirar_dados, comprobar_probabilidad
from modulos.jugador import tiene_item, modificar_vida, modificar_cordura, usar_item



def crear_monstruo(tipo: str) -> dict:
    """
    Esta funcion es muy parecida a la de crear_jugador, y se usa para crear las fichas 
    que contienen los datos de los monstruos. A nivel de lógica es muy simple, y su tamaño 
    se debe a la cantidad de datos ya preestablecidos.
    """

    tipo_limpio = tipo.strip().lower()
    if tipo_limpio == "cuervo_sombrio":
        nombre = "cuervo_sombrio"
        vida = 40
        vida_max = 40
        ataque_min = 6
        ataque_max = 12
        debilidad = "linterna"
        probabilidad_huida = 50
    elif tipo_limpio == "espectro":
        nombre = "espectro"
        vida = 55
        vida_max = 55
        ataque_min = 8
        ataque_max = 16
        debilidad = "vela_negra"
        probabilidad_huida = 35
    elif tipo_limpio == "doctor_plaga":
        nombre = "doctor_plaga"
        vida = 75
        vida_max = 75
        ataque_min = 12
        ataque_max = 20
        debilidad = "amuleto"
        probabilidad_huida = 20
    elif tipo_limpio == "dama_del_velo":
        nombre = "dama_del_velo"
        vida = 95
        vida_max = 95
        ataque_min = 15
        ataque_max = 25
        debilidad = "bisturi"
        probabilidad_huida = 10
    else:
        nombre = "cuervo_sombrio"
        vida = 40
        vida_max = 40
        ataque_min = 6
        ataque_max = 12
        debilidad = "linterna"
        probabilidad_huida = 50


    return {
        "nombre": nombre,
        "vida": vida,
        "vida_max": vida_max,
        "ataque_min": ataque_min,
        "ataque_max": ataque_max,
        "debilidad": debilidad,
        "probabilidad_huida": probabilidad_huida
    }






def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    """
    Esta función sirve para calcular directamente el daño que inflige el jugador a los monstruos.
    La función esta pensada para devolver una tupla, así que en caso de solo necesitar el daño (sin el segundo dato)
    se puede acceder a la primera posicion de la tupla con la indexacion [0].
    """

    resultado = (0, 0)
    es_critico = False

    dano_base = tirar_dados(6, 2, dados_manuales)
    if tiene_item(jugador, monstruo["debilidad"]) == True:
        dano_total = dano_base + 10
        es_critico = True
        resultado = (dano_total, es_critico)
    else:
        dano_total = dano_base
        resultado = (dano_total, es_critico)
    return resultado






def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    """
    Esta función sirve para calcular el daño que inflige el monstruo al jugador. 
    El calculo en sí es una sola linea, pero hay que tener en cuenta el parámetro opcional "dado_manual", 
    que en los test puede ser un valor fijo creo, por lo tanto he creado el camino directo para que ese valor se devuelva.
    """

    resultado = 0

    if dado_manual != None:
        resultado = dado_manual
    else:
        dano_monstruo = random.randint(monstruo["ataque_min"], monstruo["ataque_max"])
        resultado = dano_monstruo
    return resultado




def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    """
    Esta es la función mas larga y compleja de todo el proyecto. 
    Básicamente es el motor principal del RPG, y junta muchas funciones anteriores para devolver 
    un diccionario segun las acciones que elija el usuario. 
    Hay cierta complejidad en similtud de los nombres de las variables y las funciones.
    """
    
    huida_exitosa = False
    dano_monstruo_recibido = 0
    dano_jugador_recibido = 0
    cordura_cambio = 0
    monstruo_derrotado = False
    mensaje = ""

    accion_limpia = accion.strip().lower()

    if accion_limpia == "huir":
        huida = comprobar_probabilidad(monstruo["probabilidad_huida"], tirada_huida)
        if huida == True:
            huida_exitosa = True
            mensaje = "Has huido del combate"
        else:
            dano_monstruo_recibido = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            modificar_vida(jugador, -dano_monstruo_recibido)
            mensaje = f'No has logrado huir del combate. El monstruo te ha quitado {dano_monstruo_recibido} puntos de vida'


    
    elif accion_limpia == "atacar":
        resultado_ataque = calcular_dano_jugador(jugador, monstruo, dano_jugador_manual)
        dano_jugador_recibido = resultado_ataque[0]
        monstruo["vida"] = monstruo["vida"] - dano_jugador_recibido
        if monstruo["vida"] <= 0:
            monstruo_derrotado = True
            mensaje = "Has derrotado al enemigo"
            dano_monstruo_recibido = 0
        else:
            dano_monstruo_recibido = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            jugador["vida"] = modificar_vida(jugador, -dano_monstruo_recibido)
            mensaje = f'Atacas al monstruo y le haces {dano_jugador_recibido} puntos de daño. El monstruo contraataca y te hace {dano_monstruo_recibido} puntos de daño'



    
    elif accion_limpia == "calmarse":
        jugador["cordura"] = modificar_cordura(jugador, 15)
        cordura_cambio = 15
        dano_monstruo_recibido = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
        dano_monstruo_recibido = (dano_monstruo_recibido//2)
        modificar_vida(jugador, -dano_monstruo_recibido)
        mensaje = f'Te has calmado y has recuperado cordura. El monstruo te ha atacado pero solo te ha hecho {dano_monstruo_recibido} puntos de daño.'

        
    elif accion_limpia == "usar_item":
        mensaje = usar_item(jugador, objeto)
        dano_monstruo_recibido = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
        jugador["vida"] = modificar_vida(jugador, -dano_monstruo_recibido)
        mensaje = mensaje + f' El monstruo ha contraatacado y te ha quitado {dano_monstruo_recibido} puntos de daño.'

    
    else:
        mensaje = "Accion no valida."
        



    return {
        "huida_exitosa": huida_exitosa,
        "dano_monstruo_recibido": dano_monstruo_recibido,
        "dano_jugador_recibido": dano_jugador_recibido,
        "cordura_cambio": cordura_cambio,
        "monstruo_derrotado": monstruo_derrotado,
        "mensaje": mensaje 
    }