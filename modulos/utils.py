def leer_entero(mensaje:str,minimo:int,maximo:int)->int:
    '''
    Pedir un numero al usuario que tiene que ser dentro de [minimo,maxixmo],
    y hacimos un bucle donde se muestra un error si no es un numero y otro que repete
      la pregunta hasta que el usuario introduzca un entero que esta dendto de ese interval
    '''
    while True:
        try:
            num=int(input(f"{mensaje} entre {minimo} y {maximo}"))
            if minimo <= num <= maximo:
             break
        except ValueError:
            print("Debes que introducir un numero valide")
    return num
      




def leer_texto(mensaje:str,opciones_validas:list=None , permitir_vacio:bool=False)->str:
   '''
   Pedir al usaurio que escribe un mensage, leer y eliminar los espacios externos , 
   pasar de majescula a miniscula, repitir la pregunta si el mensage esta vacio,
   y verificar si el mensage esta en la lista de opciones válidas

   '''
   while True:
      cadena=input(mensaje)
      cadena=cadena.strip().lower()
    
      if permitir_vacio==False and cadena =="":
            print("No se puede dejar el texto vacio")
      elif opciones_validas!=None and cadena not in opciones_validas:
             print (" Texto no valido")
      else:
        return cadena
        


def tirar_dados(caras:int=6,cantidad:int=1,valor_forzado:int=None) ->int:
    '''
    Devuelve la suma total apartir de simular el lanzamiento ,
    si ya exeste el valor forzando lo devolvemos y asiguramos que numero de caras
    sea 2 o mas, tambien  si numero de cantidad de lanzamiento  es menos o igual a 0 devuelve 0
    '''
    import random
    total=0
    if valor_forzado != None:
        total= valor_forzado
    elif cantidad >0:
        if caras < 2 :
            caras = 2

        i=0
        while i < cantidad:
            num=random.randint(1,caras)
            total += num
            i+=1
    return total
def comprobar_probabilidad(porcentaje:int,valor_azar:int=None)-> bool:
   '''
   Determinar si un evento con probabildad de porcentaje de 0 a 100 ocurr,si el porcentage es 0 menor
     devuelve 0 , si es 100 o mayor devuelve true,si nel valor azar es none llamamos a un numero aleatorio 
     entre 1 y 100,despues comparamos el numero aleatorio con  el porcentage
   '''
   import random
   comprobar=False
   if porcentaje <=0 :
        comprobar= False
   elif porcentaje >= 100:
        comprobar=True
   else:
        if valor_azar == None:
            valor_azar= random.randint(1,100)
        if valor_azar <= porcentaje:
            comprobar=True
        else:
         comprobar= False
   return comprobar
    