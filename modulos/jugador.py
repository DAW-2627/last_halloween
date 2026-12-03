
jugador = {"nombre": "", "arquetipo": "", "vida": 0, "vida_max": 0,
     "cordura": 0, "cordura_max": 0, "estado_mental": "", "inventario": [], "turno": 0,
      "reliquias": 0, "habitacion_actual": ""}

arquetipos = {
    "detective": {"vida_max": 110, "cordura_max": 90, "inventario": ["linterna", "cuaderno"]},
    "ocultistas": {"vida_max": 85, "cordura_max": 1120, "inventario": ["amuleto", "vela_negra"]},
    "medico": {"vida_max": 100, "cordura_max": 100, "inventario": ["botiquin", "bisturi"]},
}

if jugador["arquetipo"] not in arquetipos:
    jugador["arquetipo"] = "detective"

def calcular_estado_mental(cordura: int, vida: int) -> str:
   
   if cordura <= 0 or vida <= 0:
    estado_mental = "CATATONICO"

   elif cordura < 35 or cordura <50 and vida < 30:
       estado_mental = "PARANOICO"

   elif cordura <70 or vida<45:
       estado_mental = "INQUIETO"

   else: 
       estado_mental = "ESTABLE"
    
   return estado_mental


    
