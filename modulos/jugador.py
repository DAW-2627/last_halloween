def calcular_estado_mental(cordura: int, vida: int) -> str:
    
    if cordura <= 0 or vida <= 0:
        return "CATATONICO"
    
    elif cordura < 35 or cordura < 50 and vida < 30:
        return "PARANOICO"

    elif cordura < 70 or vida < 45:
        return "INQUIETO"

    else:
        return "ESTABLE"