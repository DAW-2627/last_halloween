'''
Estados Mentales (calcular_estado_mental(cordura: int, vida: int) -> str):
    "CATATONICO": Si cordura <= 0 o vida <= 0.
    "PARANOICO": Si no está catatónico y cordura < 35, o 
    simultáneamente cordura < 50 y vida < 30.
    "INQUIETO": Si no cumple lo anterior y cordura < 70 o vida < 45.
    "ESTABLE": En cualquier otro caso.
'''

calcular_estado_mental(cordura: int, vida: int) -> str:
    if cordura <= 0 or vida <= 0:
        estado_mental = "CATATONICO"

    