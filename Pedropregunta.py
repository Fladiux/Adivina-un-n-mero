import random

print("¡Bienvenido al juego de Pedro Pregunta!")

preguntas = [
    "¿Cuál es la capital de Francia?",
    "¿Cuántos continentes hay en el mundo?",
    "¿Quién escribió 'Cien años de soledad'?",
    "¿Cuál es el río más largo del mundo?",
    "¿En qué año se descubrió América?"
]

respuestas = [
    "paris",
    "7",
    "gabriel garcia marquez",
    "nilo",
    "1492"
]

while True:
    pregunta = random.choice(preguntas)
    respuesta_correcta = respuestas[preguntas.index(pregunta)]
    
    # Aquí agregamos el "Pedro pregunta:" antes de mostrar la trivia
    print("\nPedro pregunta:")
    print(pregunta)
    
    respuesta_usuario = input("Tu respuesta: ").lower()
    
    if respuesta_usuario == respuesta_correcta:
        print("¡Correcto! ¡Bien hecho!")
    else:
        print(f"Incorrecto. La respuesta correcta es: {respuesta_correcta}")
        
    jugar_otra_vez = input("\n¿Quieres jugar otra vez? (si/no): ").lower()
    if jugar_otra_vez != "si":
        print("¡Gracias por jugar! ¡Hasta luego!")
        break