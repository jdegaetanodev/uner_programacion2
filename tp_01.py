from impresiones import declarar_comida_favorita


# TP 01 - PROGRAMACIÓN II
# GRUPO: ACUÑA SILVIA - DE GAETANO JORGE - ROSSI ALEJANDRO


'''
7.  Dado  el  siguiente  script,  escriba  una  función 

    declarar_comida_favorita(nombre_persona,  nombre_comida)  con  el  fin  de mejorar la legibilidad del mismo. 
    
    nombre = "Pablo" 
    comida_favorita = "pollo frito" 
    print("La comida favorita de " + nombre + " se llama: " + comida_favorita) 
    
    nombre = "Pedro" 
    comida_favorita = "canelones" 
    print("La comida favorita de " + nombre + " se llama: " + comida_favorita) 
    
    nombre = "Juan" 
    comida_favorita = "pizza" 
    print("La comida favorita de " + nombre + " se llama: " + comida_favorita) 

'''

#def declarar_comida_favorita(nombre_persona,  nombre_comida):
#    return "La comida favorita de " + nombre_persona + " se llama: " + nombre_comida 

#print(declarar_comida_favorita('Pedro','Canelones'))


'''

8 - Extraer la función del ejercicio 7 a un archivo impresiones.py, el cual debe ser importado para su utilización. 

'''

#print(declarar_comida_favorita('Pedro','Canelones'))

'''
9 - Escribir  una  función  cuenta_regresiva(entero_positivo)  que  imprima  números 
    enteros  empezando  por  el  valor  pasado  por  parámetro  y  llegando  hasta  0. 
    Asumir  que  el  número  pasado  por  parámetro  es  un  número  entero  positivo. 
    Utilizar recursividad para desarrollar la solución

'''
def cuenta_regresiva(entero_positivo):

    if entero_positivo == 0:
       print(0)
    else:        
        print(entero_positivo)
        cuenta_regresiva(entero_positivo - 1)
    
#cuenta_regresiva(5)

'''

10. Simplificar la siguiente expresión: (a and b) or True 

'''

# True 
# El resultado es True, porque no importa si (a and b) retorna V o F 
# ya que el or y el True siguiente va hacer que toda la expresión sea True

