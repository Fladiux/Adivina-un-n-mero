import random
def jugar():
    opciones = ["piedra", "papel", "tijeras"]
    print("¡Bienvenido al juego de Piedra, Papel o Tijeras!")

    while True:
        jugador = input("Elige piedra, papel o tijeras (o 'salir' para terminar): ").lower()
        if jugador == "salir":
            print("¡Gracias por jugar! ¡Hasta luego!")
            break
        if jugador not in opciones:
            print("Opción no válida. Por favor, elige piedra, papel o tijeras.")
            continue

        computadora = random.choice(opciones)
        print(f"La computadora eligió: {computadora}")

        if jugador == computadora:
            print("¡Empate!")
        elif (jugador == "piedra" and computadora == "tijeras") or \
             (jugador == "papel" and computadora == "piedra") or    \
             (jugador == "tijeras" and computadora == "papel"):
            print("¡Ganaste!")
        else:
            print("¡Perdiste!")
if __name__ == "__main__":    jugar()