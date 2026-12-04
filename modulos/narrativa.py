from . import utils
from . import puzles
def escena_vestibulo(jugador:dict)-> str:
  """Escena del vestibulo."""
  print("1.Ir a la bibliotica")
  print("2. Ir a la botica")
  opciones = utils.leer_entero("Elige el numero donde quieres ir:",1,2)
  jugador["turno"] +=1
  if opciones==1:
    return "biblioteca"
  else:
    return "botica"
def escena_biblioteca(jugador:dict):
  """Escena del biblioteca"""
  print("1.Ir a la botica")
  print("2.Ir a la sotano")
  print("3.Return a la vestibulo")
  opciones = utils.leer_entero("Elige el numero donde quieres ir [1.2. 3]:",1,3)
  jugador["turno"] +=1
  if opciones==1:
    destino= "botica"
  elif opciones==2:
    destino= "sotano"
  else:
    destino= "vestibulo"
  return destino

def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
 '''
 Comprobar como se termina la partida,tener en cuenta la vida.cordura,las reliquias y si el jugador 
 ha consegido de escapar,crear el grafo con las habitaciones y sus conexiones,devolver el codigo del final y su descripción
 '''
 grafo={
  "vestibulo":["biblioteca", "botica"],
  "biblioteca":["botica", "sotano"],
  "botica":["sotano", "capilla"],
  "sotano":["capilla", "desvan_ritual"],
  "capilla":["desvan_ritual","vestibulo"],
  "desvan_ritual":["capilla", "sotano"]
 }
  
 if jugador["vida"] <=0 :
   determinar_final="colapso_fisico"
   descripcion="Has perdido toda tu vida."
 elif  jugador["vida"] > 0 and jugador["cordura"] <=0:
   determinar_final="locura_eterna"
   descripcion="Has perdido la cordura y has quedado atrapado en la locura"
 elif pacto_aceptado ==True:
   determinar_final="pacto_sombrio"
   descripcion="Has aceptado el pacto oscuro "
 elif  jugador["vida"] > 0 and escapo_con_exito == True and  jugador["reliquias"]>= 2 and jugador["vida"]>=50  and jugador["cordura"]>=50:
   determinar_final="victoria_legendaria"
   descripcion="¡Has conseguido escapar con las reliquias y sobrevivir!"
 elif jugador["vida"] > 0  and escapo_con_exito== True and jugador["reliquias"] >=1 and (jugador["vida"]<50 or jugador["cordura"] < 50):
   determinar_final= "victoria_agonica"
   descripcion="Has conseguido escapar, pero estas muy debilitado"
 elif jugador["vida"] > 0 and escapo_con_exito== True and jugador["reliquias"] ==0:
   determinar_final="huida_cobarde"
   descripcion="Has conseguido escapar, pero sin ninguna reliquia"
 elif jugador["turno"] > 12 or escapo_con_exito==False:
   determinar_final="atrapado_en_la_niebla"
   descripcion="No has conseguido escapar y has quedado atrapado en la niebla"
 return determinar_final,descripcion
    
