import tkinter as tk
import random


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

pregunta_actual = ""
respuesta_correcta = ""


def lanzar_pregunta():
    global pregunta_actual, respuesta_correcta
    
    pregunta_actual = random.choice(preguntas)
    respuesta_correcta = respuestas[preguntas.index(pregunta_actual)]
    
    # Restablece la interfaz para una nueva ronda
    lbl_pregunta.config(text=pregunta_actual)
    lbl_feedback.config(text="")
    entry_respuesta.config(state="normal")
    entry_respuesta.delete(0, tk.END) # Limpia el cuadro de texto
    btn_accion.config(text="Enviar Respuesta")

def verificar_respuesta():
    entrada_usuario = entry_respuesta.get().strip().lower()
    
    
    if entrada_usuario == respuesta_correcta:
        lbl_feedback.config(text="¡Correcto! ¡Bien hecho!", fg="green")
    else:
        lbl_feedback.config(text=f"Incorrecto. La respuesta era: {respuesta_correcta}", fg="red")
    
    
    entry_respuesta.config(state="disabled")
    btn_accion.config(text="Siguiente Pregunta")

def manejar_clic():
    
    if btn_accion.cget("text") == "Enviar Respuesta":
        
        if not entry_respuesta.get().strip():
            lbl_feedback.config(text="Por favor, escribe una respuesta.", fg="orange")
            return
        verificar_respuesta()
    else:
        lanzar_pregunta()


ventana = tk.Tk()
ventana.title("Juego de Pedro Pregunta")
ventana.geometry("450x300")

# Cabecera que indica el inicio del juego (Igual que en consola)
lbl_cabecera = tk.Label(ventana, text="Pedro pregunta:", font=("Arial", 14, "bold"), fg="purple")
lbl_cabecera.pack(pady=(20, 5))

# Etiqueta donde se muestra la pregunta activa
lbl_pregunta = tk.Label(ventana, text="", font=("Arial", 12), wraplength=400, justify="center")
lbl_pregunta.pack(pady=10)

# Entrada de texto para escribir la respuesta
entry_respuesta = tk.Entry(ventana, font=("Arial", 12), width=30, justify="center")
entry_respuesta.pack(pady=10)

# Permite enviar la respuesta presionando la tecla "Enter" del teclado físico
entry_respuesta.bind("<Return>", lambda event: manejar_clic())

# Botón interactivo principal
btn_accion = tk.Button(ventana, text="Enviar Respuesta", font=("Arial", 11, "bold"), command=manejar_clic, width=20)
btn_accion.pack(pady=10)

# Mensaje de retroalimentación (Correcto/Incorrecto)
lbl_feedback = tk.Label(ventana, text="", font=("Arial", 11, "italic"))
lbl_feedback.pack(pady=10)

# Cargar la primera pregunta automáticamente al abrir
lanzar_pregunta()

ventana.mainloop()