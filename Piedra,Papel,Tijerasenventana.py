import tkinter as tk
import random


def jugar(eleccion_usuario):
    opciones = ["piedra", "papel", "tijeras"]
    computadora = random.choice(opciones)
    
    # Determinar el resultado
    if eleccion_usuario == computadora:
        resultado = "¡Empate!"
        color_resultado = "gray"
    elif (eleccion_usuario == "piedra" and computadora == "tijeras") or \
         (eleccion_usuario == "papel" and computadora == "piedra") or \
         (eleccion_usuario == "tijeras" and computadora == "papel"):
        resultado = "¡Ganaste!"
        color_resultado = "green"
    else:
        resultado = "Perdiste... la máquina ganó"
        color_resultado = "red"
        
    
    lbl_usuario.config(text=f"Tú elegiste: {eleccion_usuario.capitalize()}")
    lbl_maquina.config(text=f"La máquina eligió: {computadora.capitalize()}")
    lbl_resultado.config(text=resultado, fg=color_resultado)


ventana = tk.Tk()
ventana.title("Piedra, Papel o Tijeras - GUI")
ventana.geometry("400x350")


titulo = tk.Label(ventana, text="Piedra, Papel o Tijeras", font=("Arial", 18, "bold"))
titulo.pack(pady=20)


instruccion = tk.Label(ventana, text="Haz clic en tu jugada:", font=("Arial", 12))
instruccion.pack(pady=5)


frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

btn_piedra = tk.Button(frame_botones, text="Piedra", width=10, command=lambda: jugar("piedra"))
btn_piedra.pack(side=tk.LEFT, padx=5)

btn_papel = tk.Button(frame_botones, text="Papel", width=10, command=lambda: jugar("papel"))
btn_papel.pack(side=tk.LEFT, padx=5)

btn_tijeras = tk.Button(frame_botones, text="Tijeras", width=10, command=lambda: jugar("tijeras"))
btn_tijeras.pack(side=tk.LEFT, padx=5)

# --- 4. ETIQUETAS DE RESULTADO ---
lbl_usuario = tk.Label(ventana, text="", font=("Arial", 11))
lbl_usuario.pack(pady=5)

lbl_maquina = tk.Label(ventana, text="", font=("Arial", 11))
lbl_maquina.pack(pady=5)

lbl_resultado = tk.Label(ventana, text="", font=("Arial", 14, "bold"))
lbl_resultado.pack(pady=15)

# Iniciar el bucle de la ventana
ventana.mainloop()