import random
import tkinter as tk

window = tk.Tk()

def handle_keypress(event):
    """Print the character associated to the key pressed"""
    print(event.char)

# Bind keypress event to handle_keypress()
window.bind("<Key>", handle_keypress)

def roll_dice():
    #rolls dice the reports result
    result = random.randint(1, 6)
    result_lbl["text"] = f"You rolled a {result}!"

roll_btn = tk.Button(window, text="Roll the dice", command=roll_dice)

result_lbl = tk.Label(window, text="")

roll_btn.grid(row=0, column=0, sticky="nsew")
result_lbl.grid(row=1, column=0)

window.mainloop()