import sys
from rich import print
from time import sleep
import time

def playsong():
    beat = 0.48
    lines = [
        ("i wanna da-", beat * 2),
        ("i wanna dance in the lights", beat * 4.2),
        ("i wanna ro-", beat * 2),
        ("i wanna rock your body", beat * 4.2),
        ("i wanna go-", beat * 2),
        ("i wanna go for a ride   ", beat * 4.25),
        ("hop in the music and", beat * 4),
        ("rock your body right", beat * 3.59),
        ("rock that body", beat * 1.7),
        ("come on come on", beat * 1.2),
        ("rock that body", beat * 1.6),
        ("(rock your body)", beat * 1.2),
        ("rock that body", beat * 1.7),
        ("come on come on", beat * 1.2),
        ("rock", beat * .65),
        ("that", beat *.7),
        ("bo", beat * .5),
        ("dy", beat * .5),
    ]





















    for text, delay in lines:
        line = ""
        for char in text:
            line += char
            print(line, end="\r", flush=True)
            sleep(delay / max(len(text), 1))
        print(line)  # Imprime la línea completa y pasa a la siguiente
        time.sleep(0.2)  # Pequeña pausa entre líneas

# Ejecutar si es script principal
if __name__ == "__main__":
    playsong()
