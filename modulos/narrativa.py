from modulos.utils import leer_entero
def escena_vestibulo(personaje):
    personaje["turno"]+=1
    guion=leer_entero('''
Te encuentras en el vestíbulo de la casa.
Aun se escucha el viento dentras de la puerta por la que entraste y solo ves una puerta delante de ti.
1) Puerta al exterior   2) Biblioteca
Donde quieres ir? 
    ''', 1, 2)
    if guion==1:
        personaje["habitacion_actual"]="fuera"
    else:
        personaje["habitacion_actual"]="biblioteca"
    return personaje["habitacion_actual"]

def escena_biblioteca(personaje):
    guion=leer_entero('''
Te encuentras en la biblioteca de la casa.
Aun se escucha el viento dentras de la puerta por la que entraste y solo ves una puerta delante de ti.
1) Vestibulo   2) Sotano   3) Desván   4) Capilla
Donde quieres ir? 
    ''', 1, 4)
    if guion==1:
        personaje["habitacion_actual"]="vestibulo"
        personaje["turno"]+=1
    elif guion==2:
        personaje["habitacion_actual"]="sotano"
        personaje["turno"]+=1
    elif guion==3:
        if escalera in personaje["inventario"]:
            personaje["turno"]+=1
            personaje["habitacion_actual"]="desvan"
        else:
            print("No puedes acceder al desván, necesitas una escalera.")
            personaje["habitacion_actual"]="biblioteca"
    else:
        personaje["habitacion_actual"]="capilla"
        personaje["turno"]+=1
    return personaje["habitacion_actual"]

def escena_botica(personaje):
    return None

def escena_sotano(personaje):
    return None 

def escena_capilla(personaje):
    return None

def escena_desvan_ritual(personaje):
    return None
