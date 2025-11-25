from tkinter import *
import math

# Initialize main window
root = Tk()
root.title("RAJBIR's Advanced Calculator")
root.configure(bg="#f0f0f0")
root.geometry("500x800")
root.minsize(400, 600) # Prevent it from getting too small

# global variable
expr = ""

# --- Functions ---

def display_set(value):
    entry.delete(0, END)
    entry.insert(END, value)

def press(val):
    global expr
    expr += str(val)
    display_set(expr)

def equal():
    global expr
    try:
        # Evaluate the string expression
        result = str(eval(expr))
        display_set(result)
        expr = result
    except:
        display_set("Error")
        expr = ""

def clear():
    global expr
    expr = ""
    display_set("0")

def backspace():
    global expr
    expr = expr[:-1]
    display_set(expr)

def scientific(func):
    global expr
    try:
        # Check if expr is empty, use 0 if so
        val = float(expr) if expr else 0
        
        if func == "sin":
            res = math.sin(math.radians(val))
        elif func == "cos":
            res = math.cos(math.radians(val))
        elif func == "tan":
            res = math.tan(math.radians(val))
        elif func == "log":
            res = math.log10(val)
        elif func == "ln":
            res = math.log(val)
        elif func == "sqrt":
            res = math.sqrt(val)
        elif func == "exp":
            res = math.exp(val)
        elif func == "x²":
            res = val ** 2
        elif func == "x³":
            res = val ** 3
        elif func == "x!":
            res = math.factorial(int(val))
        elif func == "1/x":
            res = 1 / val
        elif func == "pi":
            res = math.pi
        elif func == "e":
            res = math.e
            
        result = str(res)
        display_set(result)
        expr = result
    except:
        display_set("Error")
        expr = ""

# --- GUI Layout ---

# Configure grid weights so buttons expand to fill space
# We have roughly 12 rows (0 to 11) and 4 columns
for i in range(12):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

# Display Area (Row 0-1)
Label(root, text="RAJBIR's Advanced Calculator", font=("Arial", 14, "bold"), bg="#f0f0f0").grid(row=0, column=0, columnspan=4, sticky="nsew", pady=5)

entry = Entry(root, font=("Arial", 24), bd=0, relief=FLAT, justify=RIGHT, bg="#e6e6e6")
entry.grid(row=1, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)
entry.insert(END, "0")

# --- Buttons ---

# Helper to simplify button creation
def create_btn(txt, r, c, cmd, bg_color="#ffffff", text_color="#000000"):
    Button(root, text=txt, font=("Arial", 12, "bold"), bg=bg_color, fg=text_color, bd=1, relief=RAISED, command=cmd).grid(row=r, column=c, sticky="nsew", padx=2, pady=2)

# Standard Buttons Configuration
# (Text, Row, Col, Command_Type)
std_btns = [
    ('C', 2, 0, 'clr'), ('⌫', 2, 1, 'bck'), ('%', 2, 2, 'op'), ('/', 2, 3, 'op'),
    ('7', 3, 0, 'num'), ('8', 3, 1, 'num'), ('9', 3, 2, 'num'), ('*', 3, 3, 'op'),
    ('4', 4, 0, 'num'), ('5', 4, 1, 'num'), ('6', 4, 2, 'num'), ('-', 4, 3, 'op'),
    ('1', 5, 0, 'num'), ('2', 5, 1, 'num'), ('3', 5, 2, 'num'), ('+', 5, 3, 'op'),
    ('0', 6, 0, 'num'), ('.', 6, 1, 'op'),  ('=', 6, 2, 'eq'),  # '=' spans 2 cols usually, but keeping grid simple
]

# Create Standard Buttons
for txt, r, c, typ in std_btns:
    if typ == 'num':
        create_btn(txt, r, c, lambda t=txt: press(t), bg_color="#ffffff")
    elif typ == 'op':
        create_btn(txt, r, c, lambda t=txt: press(t), bg_color="#f0f0f0") # Light Gray
    elif typ == 'clr':
        create_btn(txt, r, c, clear, bg_color="#ffcccc") # Red tint
    elif typ == 'bck':
        create_btn(txt, r, c, backspace, bg_color="#ffcccc")
    elif typ == 'eq':
        Button(root, text=txt, font=("Arial", 12, "bold"), bg="#add8e6", command=equal).grid(row=r, column=c, columnspan=2, sticky="nsew", padx=2, pady=2)

# Scientific Buttons Configuration
sci_btns = [
    ('sin', 7, 0), ('cos', 7, 1), ('tan', 7, 2), ('log', 7, 3),
    ('ln', 8, 0),  ('sqrt', 8, 1), ('x²', 8, 2), ('x³', 8, 3),
    ('x!', 9, 0),  ('1/x', 9, 1), ('pi', 9, 2), ('e', 9, 3)
]

# Create Scientific Buttons
for txt, r, c in sci_btns:
    create_btn(txt, r, c, lambda t=txt: scientific(t), bg_color="#e6e6fa") # Lavender

# Keyboard Binding
def key_input(event):
    key = event.char
    if key in "0123456789.+-*/":
        press(key)
    elif key == "\r": # Enter key
        equal()
    elif key == "\x08": # Backspace
        backspace()
    elif key.lower() == "c":
        clear()

root.bind("<Key>", key_input)

root.mainloop()