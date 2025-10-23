import pyautogui
import time
import random

# Lista de frases que quieres enviar
frases = [
    "Hola",
    "esto",
    "son",
    "muchos"
    "mensajes",
]

# Número total de mensajes que quieres enviar
cantidad_mensajes = 100

# Tiempo para que te posiciones en el cuadro de texto del chat
print("Tienes 5 segundos para poner el cursor en el cuadro de texto del chat de WhatsApp Web...")
time.sleep(5)

# Envío de mensajes
for i in range(cantidad_mensajes):
    frase = random.choice(frases)  # Escoge una frase aleatoria
    pyautogui.write(frase)         # Escribe la frase
    pyautogui.press("enter")       # Pulsa Enter para enviarla
    time.sleep(1)                  # Espera 1 segundo antes de enviar el siguiente

print("Mensajes enviados.")
