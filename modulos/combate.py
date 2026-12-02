# Enfrentamientos por Turnos
from modulos.utils import tirar_dados
'''
Lista de las criaturas
'''
bestiario = {
    "cuervo_sombrio": {"nombre": "Cuervo Sombrío", "vida": 40, "ataque": (6, 12), "debilidad": "linterna", "huida": 50},
    "espectro": {"nombre": "Espectro", "vida": 55, "ataque": (8, 16), "debilidad": "vela_negra", "huida": 35},
    "doctor_palga": {"nombre": "Doctor Palga", "vida": 75, "ataque": (12, 20), "debilidad": "amuleto", "huida": 20},
    "dama_del_velo": {"nombre": "Dama del Velo", "vida": 95, "ataque": (15, 25), "debilidad": "bisturi", "huida": 10}
}

def crear_monstruo(tipo: str) -> dict:
    '''
    Tiene que devolver los datos de la criatura.
    Si no existe, genera "cuervo_sombrio".
    '''
    if tipo not in bestiario:
        tipo = "cuervo_sombrio"
    return dict(bestiario[tipo]) # Hace una copia para no modificar el original.

def calcular_dano_jugador(jugador: dict, mounstro: dict, dados_manuales: int = None) -> tuple:
    '''
    Tiene que calcular el danyo del jugador.
    El danyoo base: 2 dados de 6 caras (2 a 12).
    Si el jugador porta la debilidad del mounstruo en su inventario, suma +10 de danyo critico.
    Devuelve "dano_total", "es_critico"
    '''
    dano_base = tirar_dados(caras = 6, cantidad = 2, valor_forzado = dados_manuales)
    es_critico = False
    debilidad = mounstro.get("debilidad")
    inventario = jugador.get("inventario") or [] # En inventario o se guarda lo que tiene jugador en el inventario o una lista vacia.

    # Tiene que mirar si lleva la debilidad en el inventario
    if debilidad and debilidad in inventario:
        dano_base += 10
        es_critico = True
    return (dano_base, es_critico)