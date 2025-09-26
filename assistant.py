import random
from tkinter import *
from diagram import diagram
from metronome import Metronome

BUTTON_STYLE = {
    "width": 20, "height": 2,
    "bg": "#76ABAE", "fg": "#EEEEEE",
    "font": ("Helvetica", 20, "bold"),
    "activebackground": "#EEEEEE",
    "activeforeground": "#76ABAE",
    "relief": "flat", "bd": 0.5
}

SIDE_BUTTON_STYLE = {
    "width": 5, "height": 10,
    "bg": "#76ABAE", "fg": "#EEEEEE",
    "font": ("Helvetica", 20, "bold"),
    "activebackground": "#EEEEEE",
    "activeforeground": "#76ABAE",
    "relief": "flat", "bd": 0.5
}

class GuitarAssistant:
    def __init__(self):
        self.root = Tk()
        self.root.title("Guitar Learning Assistant")
        self.root.geometry("1800x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#EEEEEE")
        self.icon = PhotoImage(file="guitar-pick.png")
        self.root.iconphoto(False, self.icon)


        self.notes = ["Do", "Re", "Mi", "Fa", "Sol", "La", "Si"]
        self.mixed_notes = []
        self.index = 0

        self.setup_ui()
        self.root.mainloop()

    def setup_ui(self):
        self.root.grid_columnconfigure(0, weight=0)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        menu = Frame(self.root, padx=0, pady=10, bg="#EEEEEE")
        menu.grid(column=0, row=0, sticky="nsew")

        nav = Frame(self.root, padx=10, bg="#EEEEEE")
        nav.grid(column=1, row=0, sticky="nsew")
        nav.grid_columnconfigure(0, weight=0)
        nav.grid_columnconfigure(1, weight=1)
        nav.grid_columnconfigure(2, weight=0)
        nav.grid_rowconfigure(0, weight=1)

        self.button_back = Button(nav, text="<", command=self.prev_note, **SIDE_BUTTON_STYLE, cursor="hand2")
        self.button_back.grid(column=0, row=0, padx=5)

        self.canvas = Canvas(nav, width=800, height=400, bg="#EEEEEE", highlightthickness=0)
        self.canvas.grid(column=1, row=0, padx=15, pady=50, sticky="nsew")

        self.button_forward = Button(nav, text=">", command=self.next_note, **SIDE_BUTTON_STYLE, cursor="hand2")
        self.button_forward.grid(column=2, row=0, padx=5)

        button_one = Button(menu, text="START", command=self.start, **BUTTON_STYLE, cursor="hand2")
        button_one.grid(column=0, row=0, pady=5, padx=5)
        button_two = Button(menu, text="MIX NOTES", command=lambda: print("Step 2"), **BUTTON_STYLE, cursor="hand2")
        button_two.grid(column=0, row=1, pady=5, padx=5)
        button_three = Button(menu, text="40 BPM", command=self.start_metronome_40, **BUTTON_STYLE, cursor="hand2")
        button_three.grid(column=0, row=2, pady=5, padx=5)
        button_four = Button(menu, text="80 BPM", command=self.start_metronome_80, **BUTTON_STYLE, cursor="hand2")
        button_four.grid(column=0, row=3, pady=5, padx=5)
        button_five = Button(menu, text="STOP METRONOME", command=self.stop_metronome, **BUTTON_STYLE, cursor="hand2")
        button_five.grid(column=0, row=4, pady=5, padx=5)

    def start(self):
        self.mixed_notes = random.sample(self.notes, len(self.notes))
        self.index = 0
        self.show_note()

    def show_note(self):
        self.canvas.delete("all")
        Label(self.root, text=f"{self.mixed_notes[self.index]}", bg="#EEEEEE", fg="#31363F", font=("Helvetica", 16)).grid(column=1, row=0, sticky="n", pady=10)
        note = self.mixed_notes[self.index]
        diagram(self.canvas, note)  # dibuja la nota actual

    def next_note(self):
        if self.index < len(self.mixed_notes) - 1:
            self.index += 1
            self.show_note()

    def prev_note(self):
        if self.index > 0:
            self.index -= 1
            self.show_note()
    
    def start_metronome_40(self):
        if hasattr(self, 'metronome'):
            self.metronome.stop()
        self.metronome = Metronome(40)
        self.metronome.start()
    
    def start_metronome_80(self):
        if hasattr(self, 'metronome'):
            self.metronome.stop()
        self.metronome = Metronome(80)
        self.metronome.start()
    
    def stop_metronome(self):
        if hasattr(self, 'metronome'):
            self.metronome.stop()


if __name__ == "__main__":
    GuitarAssistant()