from . import utils
from . import puzles
def escena_vestibulo(jugador:dict)-> str:
  """Escena del vestibulo."""
  print("----VESTÍBULO---")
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
  print("----BIBLIOTECA----")
  print("Estas en un biblioteca antigua")
  print("Hay libros en todos lados ")
  print("Encuentras una caja cerrada con un acrtijo") 
  print("Tienes que resolver ese acertijo")
  print("¿Que tiene agujas,pero no cose?")
  respuesta= input("tu respuesta:").lower().strip()
  if respuesta == "reloj":
    print("Correcto")
    print("la caja se abre")
    print("hay un llave dentro")
    jugador["inventario"].append("llave")
  else:
    print("Respuesta incorrecta")
    print("Tienes que abondonar la bibliotica ante que te matan")
    jugador["cordura"] -=2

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
def escena_botica(jugador:dict):
  """Escena de la botica"""
  print("---BOTICA---")
  print("AHORA ESTAS EN UNA BoTICA ANTIGUA")
  print("Encema de la mesa hay una nota")
  print("Hay un armario cerrado")
  print("Hay un cuaderno y varios cajones")
  print("¿Que quieres hacer?")
  print("1.Leer la nota")
  print("2.Abrir el armario")
  print("3.Buscar en los cajones")
  opcione=utils.leer_entero("Elige una accion:",1,3)
  if opcione==1:
    print("la nota dice:")
    print("Ellos de ven pero tu no ,tienes que cuedarte")
  elif opcione==2:
    if "llave" in jugador["inventario"]:
      print("El armario se abre y dento hay un documento antiguo")
      jugador["inventario"].append("documento")
    else:
      print("el armario estáa cerrado")
      print("Necesitas la llave que esta en la caja en la biblioteca para abrirlo")
  else:
    print("Buscas entre los cajones")
    print("Encuentras un foto antigua de la mansión en 1924")
    print("Detras de este foto hay una letra que dice no hagas mucho reudo pourque te puedes huire")

  print("¿A dónde quieres ir?")
  print("1. Ir al sótano")
  print("2. Ir a la capilla")
  print("3. Volver a la biblioteca")

  opcione= utils.leer_entero("Elige una opción: ", 1, 3)

  jugador["turno"] += 1

  if opcione== 1:
    destino = "sotano"
  elif opcione == 2:
    destino = "capilla"
  else:
    destino = "biblioteca"

  return destino
def escena_sotano(jugador:dict):
  '''Escena del sotano'''
  print("---SOTANO---")
  print("Estas en sotano ahora")
  print("Hay unan puerta cerrada al fondo")
  print("la puerta tiene un teclado para introducir un codigo secrito")
  print("Ariba de la puerta hay una frase:")
  print("'El año en que la mension guardo su secreto'")
  codigo= utils.leer_entero("Introduce el codigo secrito:")
  codigo_secreto="1924"
  aciertos_posicion, aciertos_fuera_posicion = puzles.evaluar_codigo_caja_fuerte(codigo, codigo_secreto)
  if aciertos_posicion == len(codigo_secreto):
    print("Codigo correcto")
    print("la puerta se abre")
    print("Hay un gran pieza antigua")
    jugador["inentario"].append("pieza_antegua")
  else:
    print("Codigo incorrecto.")
    print("Numeros en posicion correcta:", aciertos_posicion)
    print("Numeros en otra posicion:", aciertos_fuera_posicion)
    jugador["cordura"] -= 2
    print("¿A donde quieres ir?")
    print("1. Ir a la capilla")
    print("2. Ir al desvan del ritual")
    print("3. Volver a la botica")

    opcion = utils.leer_entero("Elige una opcion: ", 1, 2)

    jugador["turno"] += 1

    if opcion == 1:
        destino = "capilla"
    elif opcion ==2:
        destino = "desvan_ritual"
    else:
      destino = "botica"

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
    
