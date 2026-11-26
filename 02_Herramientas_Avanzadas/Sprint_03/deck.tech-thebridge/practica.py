alumnos_aidone = {
    "Rodrigo": [5, 4],
    'Lucia': [2, -3],
    'Alejandro': [3, 5],
    'Valeria': [-5, 4],
    'Javier': [0, -1],
    'Camila': [3, 2],
    'Diego': [-1, 1],
    'Gabriela': [5, -2],
    'Mateo': [-5, 3],
    'Sofía': [-5, 1]
}

def add_alumno(nombre, volar, comer, diccionario):
    if nombre not in diccionario:
        diccionario[nombre] = [volar, comer]
    return diccionario

add_alumno("Teresa", -2, -5, alumnos_aidone)
add_alumno("Udo", 0, 4, alumnos_aidone)

# Ejercicio 2
#Recorre, usando el método items, todo el diccionario y crea dos listas: voladores, con los alumnos a los que más les gusta volar (puntuación 5), y comedores, con los que más les gusta comer (puntuación 5).
#Para que puedas comprobar tu código: voladores ['Rodrigo', 'Gabriela'] y comedores ['Alejandro'].

voladores = []
comedores = []

for nombre, puntuaciones in alumnos_aidone.items():
    volar, comer = puntuaciones
    if volar == 5:
        voladores.append(nombre)
    if comer == 5:
        comedores.append(nombre)

print("voladores", voladores)
print("comedores", comedores)

# Ejercicio 3
# Clasificación por distancia euclídea al alumno de referencia más cercano
import math

referencias = ["Rodrigo", "Gabriela", "Mateo"]
clases = {"Rodrigo": "cine con IA", "Gabriela": "escalada con robots", "Mateo": "cocina"}

def distancia(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

def distancias_a_referencias(nombre):
    return [distancia(alumnos_aidone[nombre], alumnos_aidone[ref]) for ref in referencias]

distancias_teresa = distancias_a_referencias("Teresa")
distancias_udo = distancias_a_referencias("Udo")

clase_teresa = referencias[distancias_teresa.index(min(distancias_teresa))]
clase_udo = referencias[distancias_udo.index(min(distancias_udo))]

print("distancias_teresa", distancias_teresa)
print("distancias_udo", distancias_udo)
print("clase_teresa", clase_teresa, "->", clases[clase_teresa])
print("clase_udo", clase_udo, "->", clases[clase_udo])
