import tkinter as tk
import math

# =========================================================
# WINDOW
# =========================================================

window = tk.Tk()
window.title("Scientific Calculator")
window.configure(bg="#f7f7f9")
window.geometry("400x700")

last_result = False
scientific_open = False
angle_mode = "DEG"


# =========================================================
# TOP BAR
# =========================================================

top_frame = tk.Frame(
    window,
    bg="#f7f7f9"
)

top_frame.pack(
    fill="x",
    padx=10,
    pady=(25, 0)
)


menu_button = tk.Button(
    top_frame,
    text="☰",
    font=("Arial", 20),
    bg="#e7e8ec",
    fg="black",
    bd=0,
    relief="flat",
    activebackground="#dcdde1"
)

menu_button.pack(side="right")


# =========================================================
# DISPLAY
# =========================================================

display_frame = tk.Frame(
    window,
    bg="#f7f7f9"
)

display_frame.pack(
    fill="x",
    padx=15,
    pady=(10, 10)
)


expression_label = tk.Label(
    display_frame,
    text="",
    font=("Arial", 22),
    bg="#f7f7f9",
    fg="#777777",
    anchor="e"
)

expression_label.pack(fill="x")


answer_label = tk.Label(
    display_frame,
    text="",
    font=("Arial", 40),
    bg="#f7f7f9",
    fg="black",
    anchor="e"
)

answer_label.pack(
    fill="x",
    pady=(3, 0)
)


# =========================================================
# CALCULATION
# =========================================================

def format_result(result):

    if isinstance(result, float):

        if math.isfinite(result) and result.is_integer():
            return str(int(result))

        return f"{result:.12g}"

    return str(result)


def evaluate_expression(expression):

    expression = expression.replace("×", "*")
    expression = expression.replace("÷", "/")
    expression = expression.replace("^", "**")

    return eval(
        expression,
        {"__builtins__": {}},
        {
            "pi": math.pi,
            "e": math.e
        }
    )


def get_result():

    expression = expression_label.cget("text")

    if not expression:
        return None

    try:

        if expression[-1] in "+-×÷^.":
            return None

        if expression.count("(") != expression.count(")"):
            return None

        return evaluate_expression(expression)

    except:

        return None


def update_answer():

    result = get_result()

    if result is None:
        answer_label.config(text="")
    else:
        answer_label.config(
            text=format_result(result)
        )


# =========================================================
# BASIC FUNCTIONS
# =========================================================

def number(n):

    global last_result

    if last_result:

        expression_label.config(text="")
        answer_label.config(text="")
        last_result = False

    current = expression_label.cget("text")

    expression_label.config(
        text=current + n
    )

    update_answer()


def operator(op):

    global last_result

    if last_result:

        result = expression_label.cget("text")

        expression_label.config(
            text=result + op
        )

        answer_label.config(text="")
        last_result = False

        return

    current = expression_label.cget("text")

    if current and current[-1] in "+-×÷^":
        current = current[:-1]

    expression_label.config(
        text=current + op
    )

    update_answer()


def clear():

    global last_result

    expression_label.config(text="")
    answer_label.config(text="")
    last_result = False


def backspace():

    global last_result

    if last_result:
        return

    current = expression_label.cget("text")

    expression_label.config(
        text=current[:-1]
    )

    update_answer()


def calculate():

    global last_result

    result = get_result()

    if result is None:
        return

    expression_label.config(
        text=format_result(result)
    )

    answer_label.config(text="")

    last_result = True


# =========================================================
# SCIENTIFIC FUNCTIONS
# =========================================================

def scientific_result(function):

    global last_result

    try:

        result = get_result()

        if result is None:
            return

        result = function(result)

        expression_label.config(
            text=format_result(result)
        )

        answer_label.config(text="")

        last_result = True

    except:

        answer_label.config(text="Error")


def square_root():
    scientific_result(math.sqrt)


def square():
    scientific_result(lambda x: x ** 2)


def cube_root():

    def root(x):

        if x >= 0:
            return x ** (1 / 3)

        return -((-x) ** (1 / 3))

    scientific_result(root)


def reciprocal():

    def inverse(x):

        if x == 0:
            raise ValueError

        return 1 / x

    scientific_result(inverse)


def plus_minus():
    scientific_result(lambda x: -x)


def factorial():

    def fact(x):

        if x < 0 or not float(x).is_integer():
            raise ValueError

        return math.factorial(int(x))

    scientific_result(fact)


def percent():
    scientific_result(lambda x: x / 100)


def trig(name):

    def calculate_trig(x):

        if name == "sin":

            value = math.sin(
                math.radians(x)
                if angle_mode == "DEG"
                else x
            )

        elif name == "cos":

            value = math.cos(
                math.radians(x)
                if angle_mode == "DEG"
                else x
            )

        else:

            value = math.tan(
                math.radians(x)
                if angle_mode == "DEG"
                else x
            )

        if abs(value) < 1e-12:
            value = 0

        return value

    scientific_result(calculate_trig)


def logarithm(name):

    if name == "log":
        scientific_result(math.log10)
    else:
        scientific_result(math.log)


def insert_pi():

    global last_result

    if last_result:

        expression_label.config(text="")
        answer_label.config(text="")
        last_result = False

    current = expression_label.cget("text")

    expression_label.config(
        text=current + "pi"
    )

    update_answer()


def bracket(value):

    global last_result

    if last_result:

        expression_label.config(text="")
        answer_label.config(text="")
        last_result = False

    current = expression_label.cget("text")

    expression_label.config(
        text=current + value
    )

    update_answer()


def power():
    operator("^")


def change_angle():

    global angle_mode

    if angle_mode == "DEG":

        angle_mode = "RAD"
        angle_button.config(text="RAD")

    else:

        angle_mode = "DEG"
        angle_button.config(text="DEG")


# =========================================================
# SCIENTIFIC FRAME
# =========================================================

scientific_frame = tk.Frame(
    window,
    bg="#f7f7f9"
)

for i in range(4):

    scientific_frame.columnconfigure(
        i,
        weight=1
    )


def scientific_button(
    text,
    command,
    row,
    column
):

    button = tk.Button(
        scientific_frame,
        text=text,
        command=command,
        font=("Arial", 15),
        bg="#e7e8ec",
        fg="black",
        bd=0,
        relief="flat",
        activebackground="#dcdde1"
    )

    button.grid(
        row=row,
        column=column,
        padx=2,
        pady=2,
        sticky="nsew"
    )

    return button


# =========================================================
# SCIENTIFIC BUTTONS
# =========================================================

scientific_button("√", square_root, 0, 0)
scientific_button("x²", square, 0, 1)
scientific_button("xʸ", power, 0, 2)
scientific_button("³√", cube_root, 0, 3)

scientific_button("1/x", reciprocal, 1, 0)
scientific_button("log", lambda: logarithm("log"), 1, 1)
scientific_button("ln", lambda: logarithm("ln"), 1, 2)
scientific_button("sin", lambda: trig("sin"), 1, 3)

scientific_button("π", insert_pi, 2, 0)
scientific_button("(", lambda: bracket("("), 2, 1)
scientific_button(")", lambda: bracket(")"), 2, 2)
scientific_button("cos", lambda: trig("cos"), 2, 3)

scientific_button("!", factorial, 3, 0)
scientific_button("±", plus_minus, 3, 1)
scientific_button("tan", lambda: trig("tan"), 3, 2)

angle_button = scientific_button(
    "DEG",
    change_angle,
    3, 3
)


# =========================================================
# NORMAL BUTTON FRAME
# =========================================================

button_frame = tk.Frame(
    window,
    bg="#f7f7f9"
)

button_frame.pack(
    expand=True,
    fill="both",
    padx=5,
    pady=3
)


for i in range(4):
    button_frame.columnconfigure(
        i,
        weight=1
    )

for i in range(5):
    button_frame.rowconfigure(
        i,
        weight=1
    )


# =========================================================
# NORMAL BUTTON CREATOR
# =========================================================

def normal_button(
    text,
    command,
    row,
    column,
    bg="#ffffff",
    fg="black"
):

    button = tk.Button(
        button_frame,
        text=text,
        command=command,
        font=("Arial", 20),
        bg=bg,
        fg=fg,
        bd=0,
        relief="flat",
        activebackground=bg,
        activeforeground=fg
    )

    button.grid(
        row=row,
        column=column,
        padx=2,
        pady=3,
        sticky="nsew"
    )


gray = "#e7e8ec"


# =========================================================
# NORMAL BUTTONS
# =========================================================

normal_button("AC", clear, 0, 0, gray)
normal_button("%", percent, 0, 1, gray)
normal_button("⌫", backspace, 0, 2, gray)
normal_button("÷", lambda: operator("÷"), 0, 3, gray)

normal_button("7", lambda: number("7"), 1, 0)
normal_button("8", lambda: number("8"), 1, 1)
normal_button("9", lambda: number("9"), 1, 2)
normal_button("×", lambda: operator("×"), 1, 3, gray)

normal_button("4", lambda: number("4"), 2, 0)
normal_button("5", lambda: number("5"), 2, 1)
normal_button("6", lambda: number("6"), 2, 2)
normal_button("-", lambda: operator("-"), 2, 3, gray)

normal_button("1", lambda: number("1"), 3, 0)
normal_button("2", lambda: number("2"), 3, 1)
normal_button("3", lambda: number("3"), 3, 2)
normal_button("+", lambda: operator("+"), 3, 3, gray)

normal_button("00", lambda: number("00"), 4, 0)
normal_button("0", lambda: number("0"), 4, 1)
normal_button(".", lambda: number("."), 4, 2)
normal_button("=", calculate, 4, 3, "#ff7900", "white")


# =========================================================
# SHOW / HIDE SCIENTIFIC BUTTONS
# =========================================================

def toggle_scientific():

    global scientific_open

    if scientific_open:

        scientific_frame.pack_forget()

        menu_button.config(
            text="☰"
        )

        scientific_open = False

    else:

        scientific_frame.pack(
            fill="x",
            padx=5,
            pady=(0, 3),
            before=button_frame
        )

        menu_button.config(
            text="✕"
        )

        scientific_open = True


menu_button.config(
    command=toggle_scientific
)


# =========================================================
# START
# =========================================================

window.mainloop()
