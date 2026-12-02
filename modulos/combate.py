# Enfrentamientos por Turnos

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

