from tkinter import *

from tkinter import Tk, Canvas

def diagram(canvas, note, num_measures=14, spacing=90):

    strings = ["mi", "Si", "Sol", "Re", "La", "Mi"]

    # Draw horizontal lines
    def draw_staff():
        for i, string in enumerate(strings):
            y = 40 + i * 60
            canvas.create_line(50, y, num_measures * spacing + 100, y, fill="#76ABAE")
            canvas.create_text(30, y, text=string, font=("Consolas", 16, "bold"), fill="#31363F")

    # Place fret number on a given string and position
    def place_note(string, position, fret):
        if string not in strings:
            return
        y = 40 + strings.index(string) * 60
        x = 50 + position * spacing
        canvas.create_text(x, y, text=str(fret), font=("Consolas", 14, "bold"), fill="#31363F")
 
    # Define note positions
    positions = {
        "Do": [8, 1, 5, 10, 3, 8],
        "Re": [10, 3, 7, 12, 5, 10],
        "Mi": [12, 5, 9, 2, 7, 12],
        "Fa": [1, 6, 10, 3, 8, 1],
        "Sol": [3, 8, 12, 5, 10, 3],
        "La": [5, 10, 2, 7, 12, 5],
        "Si": [7, 12, 4, 9, 2, 7],
    }

    draw_staff()

    def place_one_note(note):
        pos = positions[note]
        reversed_strings = list(reversed(strings))  # invertir orden de las cuerdas

        for i, string in enumerate(reversed_strings):
            fret = pos[len(strings) - 1 - i]
            place_note(string, i + 1, fret)

        offset = len(reversed_strings) + 1
        for j, string in enumerate(strings):
            fret = pos[j]
            place_note(string, offset + j, fret)


    place_one_note(note)
