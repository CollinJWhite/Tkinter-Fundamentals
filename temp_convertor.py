import tkinter as tk

window = tk.Tk()

def is_number(value):
    try:
        float(value)  # Works for integers, floats, and scientific notation
        return True
    except ValueError:
        return False


def convert_to_fahrenheit():
    input = ent_temp.get()
    if(is_number(input)):
        temp_c = float(input)
        temp_f = temp_c * (9/5) + 32
        lbl_result["text"] = f"{temp_f}"
        lbl_valid["text"] = ""
    else:
        ent_temp.delete
        lbl_valid["text"] = "Enter a valid number!"

#set up frame
frm_input_output = tk.Frame(window)
frm_input_output.columnconfigure(0, minsize=100)
frm_input_output.columnconfigure(1, minsize=50)

ent_temp = tk.Entry(frm_input_output)
ent_temp.grid(row=0, column=0)
lbl_result = tk.Label(frm_input_output, text="")
lbl_result.grid(row=0, column=1)
btn_convert = tk.Button(window, text="Convert to Fahrenheit", command=convert_to_fahrenheit)
lbl_valid = tk.Label(window, text="")

#insert into frames and window
lbl_valid.grid(row=0, column=0, sticky="s")
frm_input_output.grid(row=1, column=0)
btn_convert.grid(row=2, column=0)

window.mainloop()