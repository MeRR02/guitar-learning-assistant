import random
from tkinter import *
from diagram import diagram

# NOTES = ["Do", "Re", "Mi", "Fa", "Sol", "La", "Si"]

BUTTON_STYLE = {
    "width": 20,
    "height": 3,
    "bg": "#76ABAE",
    "fg": "#EEEEEE",
    "font": ("Helvetica", 20, "bold"),
    "activebackground": "#EEEEEE",
    "activeforeground": "#76ABAE",
    "relief": "flat",
    "bd": 0.5}

SIDE_BUTTON_STYLE = {
    "width": 5,
    "height": 12,
    "bg": "#76ABAE",
    "fg": "#EEEEEE",
    "font": ("Helvetica", 20, "bold"),
    "activebackground": "#EEEEEE",
    "activeforeground": "#76ABAE",
    "relief": "flat",
    "bd": 0.5}

def start(canvas):
    canvas.delete("all")
    NOTES = ["Do", "Re", "Mi", "Fa", "Sol", "La", "Si"]
    mixed_notes = random.sample(NOTES, len(NOTES))
    #for note in mixed_notes:
    diagram(canvas, "La")

def assistant():
    root = Tk()
    icon = PhotoImage(file="guitar-pick.png")
    root.iconphoto(False, icon)
    root.title("Guitar Learning Assistant")
    root.geometry("1800x550")
    root.resizable(False, False)
    root.configure(bg="#EEEEEE")


    root.grid_columnconfigure(0, weight=0)  
    root.grid_columnconfigure(1, weight=1) 
    root.grid_rowconfigure(0, weight=1)     

    menu = Frame(root, padx=0, pady=10, bg="#EEEEEE")
    menu.grid(column=0, row=0,  sticky="nsew")

    nav = Frame(root, padx=10, bg="#EEEEEE")
    nav.grid(column=1, row=0, sticky="nsew")

    nav.grid_columnconfigure(0, weight=0)
    nav.grid_columnconfigure(1, weight=1)
    nav.grid_columnconfigure(2, weight=0)
    nav.grid_rowconfigure(0, weight=1)   

    button_back = Button(nav, text="<", command=lambda: print("<"), **SIDE_BUTTON_STYLE, cursor="hand2")
    button_back.grid(column=0, row=0, padx=5)

    canvas = Canvas(nav, width=1000, height=800, bg="#EEEEEE", highlightthickness=0)
    canvas.grid(column=1, row=0, padx=10, pady=10, sticky="nsew")

    button_forward = Button(nav, text=">", command=lambda: print(">"), **SIDE_BUTTON_STYLE, cursor="hand2")
    button_forward.grid(column=2, row=0, padx=5)

    button_one = Button(menu, text="START", command=lambda: start(canvas), **BUTTON_STYLE, cursor="hand2")
    button_one.grid(column=0, row=0, pady=5, padx=5)

    button_two = Button(menu, text="MIX NOTES", command=lambda: print("Step 2"), **BUTTON_STYLE, cursor="hand2")
    button_two.grid(column=0, row=1, pady=5, padx=5)

    button_three = Button(menu, text="40 BPM", command=lambda: print("Step 3"), **BUTTON_STYLE, cursor="hand2")
    button_three.grid(column=0, row=2, pady=5, padx=5)

    button_four = Button(menu, text="80 BPM", command=lambda: print("Step 4"), **BUTTON_STYLE, cursor="hand2")
    button_four.grid(column=0, row=3, pady=5, padx=5)

    root.mainloop()

if __name__ == "__main__":
    assistant()

