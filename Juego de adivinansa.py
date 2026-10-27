'''

Nombre: Isaac González Cazares
Actividad: Proyecto #3
fecha: 26/10/26
Grupo: B

'''

import random

numero = random.randint(0, 100)

print("Adivina el número")
print()
print("Se generará automaticamente un número y deberas adivinarlo.")
print("La computadora te dará pistas")
print()

while True:
    
    eleccion = (int(input("Escribe tu respuesta: ")))
    
    if eleccion == numero:
        print()
        print("¡Número adivinado!")
        print(f"En número oculto era: {numero}")
        break 
    
    elif eleccion > numero:
        print()
        print("Incorrecto")
        print(f"El número es menor que {eleccion}")
        
    elif eleccion < numero:
        print("Incorrecto")
        print(f"El número es mayor que {eleccion}")
        print()