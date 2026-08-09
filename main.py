import math

from kivy.app import App
from kivy.metrics import dp, sp
from kivy.graphics import Color, Line
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.core.window import Window


# =========================================================
# WINDOW
# =========================================================

Window.clearcolor = (
    0.969,
    0.969,
    0.976,
    1
)


# =========================================================
# COLORS
# =========================================================

BG = (
    0.969,
    0.969,
    0.976,
    1
)

GRAY = (
    0.906,
    0.910,
    0.925,
    1
)

WHITE = (
    1,
    1,
    1,
    1
)

BLACK = (
    0,
    0,
    0,
    1
)

DARK_GRAY = (
    0.47,
    0.47,
    0.47,
    1
)

ORANGE = (
    1,
    0.475,
    0,
    1
)


# =========================================================
# CALCULATOR
# =========================================================

class ScientificCalculator(BoxLayout):

    def __init__(self, **kwargs):

        super().__init__(
            orientation="vertical",
            spacing=dp(3),
            padding=[
                dp(5),
                dp(25),
                dp(5),
                dp(5)
            ],
            **kwargs
        )

        self.last_result = False
        self.scientific_open = False
        self.angle_mode = "DEG"

        # =================================================
        # TOP BAR
        # =================================================

        top_frame = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(50),
            padding=[
                dp(5),
                0
            ]
        )

        top_frame.add_widget(
            Widget()
        )


        # =================================================
        # MENU BUTTON
        # =================================================

        self.menu_button = Button(
            text="",
            size_hint=(None, None),
            size=(
                dp(55),
                dp(50)
            ),
            background_normal="",
            background_color=GRAY
        )

        self.menu_button.bind(
            on_release=self.toggle_scientific
        )

        self.menu_icon = "menu"

        self.menu_button.bind(
            pos=self.update_menu_icon,
            size=self.update_menu_icon
        )

        top_frame.add_widget(
            self.menu_button
        )

        self.add_widget(
            top_frame
        )

        # Draw menu icon
        self.update_menu_icon()


        # =================================================
        # DISPLAY
        # =================================================

        display_frame = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(125),
            padding=[
                dp(10),
                0
            ]
        )


        # Expression
        self.expression_label = Label(
            text="",
            font_size=sp(22),
            color=DARK_GRAY,
            halign="right",
            valign="middle",
            size_hint_y=None,
            height=dp(45)
        )

        self.expression_label.bind(
            size=self.update_expression_text_size
        )

        display_frame.add_widget(
            self.expression_label
        )


        # Answer
        self.answer_label = Label(
            text="",
            font_size=sp(40),
            color=BLACK,
            halign="right",
            valign="middle",
            size_hint_y=None,
            height=dp(70)
        )

        self.answer_label.bind(
            size=self.update_answer_text_size
        )

        display_frame.add_widget(
            self.answer_label
        )

        self.add_widget(
            display_frame
        )


        # =================================================
        # SCIENTIFIC FRAME
        # =================================================

        self.scientific_frame = GridLayout(
            cols=4,
            rows=4,
            spacing=dp(2),
            padding=dp(2),
            size_hint_y=None,
            height=0,
            opacity=0,
            disabled=True
        )


        # =================================================
        # SCIENTIFIC BUTTONS
        # =================================================

        self.add_scientific_button(
            "√",
            self.square_root
        )

        self.add_scientific_button(
            "x²",
            self.square
        )

        self.add_scientific_button(
            "xʸ",
            self.power
        )

        self.add_scientific_button(
            "³√",
            self.cube_root
        )


        self.add_scientific_button(
            "1/x",
            self.reciprocal
        )

        self.add_scientific_button(
            "log",
            lambda instance:
            self.logarithm("log")
        )

        self.add_scientific_button(
            "ln",
            lambda instance:
            self.logarithm("ln")
        )

        self.add_scientific_button(
            "sin",
            lambda instance:
            self.trig("sin")
        )


        self.add_scientific_button(
            "π",
            self.insert_pi
        )

        self.add_scientific_button(
            "(",
            lambda instance:
            self.bracket("(")
        )

        self.add_scientific_button(
            ")",
            lambda instance:
            self.bracket(")")
        )

        self.add_scientific_button(
            "cos",
            lambda instance:
            self.trig("cos")
        )


        self.add_scientific_button(
            "!",
            self.factorial
        )

        self.add_scientific_button(
            "±",
            self.plus_minus
        )

        self.add_scientific_button(
            "tan",
            lambda instance:
            self.trig("tan")
        )

        self.angle_button = (
            self.add_scientific_button(
                "DEG",
                self.change_angle
            )
        )


        self.add_widget(
            self.scientific_frame
        )


        # =================================================
        # NORMAL BUTTON FRAME
        # =================================================

        self.button_frame = GridLayout(
            cols=4,
            rows=5,
            spacing=dp(3),
            padding=dp(2)
        )


        # =================================================
        # NORMAL BUTTONS
        # =================================================

        self.add_normal_button(
            "AC",
            self.clear,
            GRAY
        )

        self.add_normal_button(
            "%",
            self.percent,
            GRAY
        )

        self.add_normal_button(
            "⌫",
            self.backspace,
            GRAY
        )

        self.add_normal_button(
            "÷",
            lambda instance:
            self.operator("÷"),
            GRAY
        )


        self.add_normal_button(
            "7",
            lambda instance:
            self.number("7")
        )

        self.add_normal_button(
            "8",
            lambda instance:
            self.number("8")
        )

        self.add_normal_button(
            "9",
            lambda instance:
            self.number("9")
        )

        self.add_normal_button(
            "×",
            lambda instance:
            self.operator("×"),
            GRAY
        )


        self.add_normal_button(
            "4",
            lambda instance:
            self.number("4")
        )

        self.add_normal_button(
            "5",
            lambda instance:
            self.number("5")
        )

        self.add_normal_button(
            "6",
            lambda instance:
            self.number("6")
        )

        self.add_normal_button(
            "-",
            lambda instance:
            self.operator("-"),
            GRAY
        )


        self.add_normal_button(
            "1",
            lambda instance:
            self.number("1")
        )

        self.add_normal_button(
            "2",
            lambda instance:
            self.number("2")
        )

        self.add_normal_button(
            "3",
            lambda instance:
            self.number("3")
        )

        self.add_normal_button(
            "+",
            lambda instance:
            self.operator("+"),
            GRAY
        )


        self.add_normal_button(
            "00",
            lambda instance:
            self.number("00")
        )

        self.add_normal_button(
            "0",
            lambda instance:
            self.number("0")
        )

        self.add_normal_button(
            ".",
            lambda instance:
            self.number(".")
        )

        self.add_normal_button(
            "=",
            self.calculate,
            ORANGE,
            WHITE
        )


        self.add_widget(
            self.button_frame
        )


    # =====================================================
    # MENU ICON DRAWING
    # =====================================================

    def update_menu_icon(
        self,
        *args
    ):

        self.menu_button.canvas.after.clear()

        with self.menu_button.canvas.after:

            Color(
                0,
                0,
                0,
                1
            )

            if self.menu_icon == "menu":

                # Three horizontal lines

                for y in (
                    dp(17),
                    dp(25),
                    dp(33)
                ):

                    Line(
                        points=[
                            self.menu_button.x + dp(15),
                            self.menu_button.y + y,

                            self.menu_button.x + dp(40),
                            self.menu_button.y + y
                        ],
                        width=2.5
                    )

            else:

                # X icon

                Line(
                    points=[
                        self.menu_button.x + dp(17),
                        self.menu_button.y + dp(17),

                        self.menu_button.x + dp(38),
                        self.menu_button.y + dp(38)
                    ],
                    width=2.5
                )

                Line(
                    points=[
                        self.menu_button.x + dp(38),
                        self.menu_button.y + dp(17),

                        self.menu_button.x + dp(17),
                        self.menu_button.y + dp(38)
                    ],
                    width=2.5
                )


    # =====================================================
    # LABEL TEXT SIZE
    # =====================================================

    def update_expression_text_size(
        self,
        instance,
        size
    ):

        instance.text_size = size


    def update_answer_text_size(
        self,
        instance,
        size
    ):

        instance.text_size = size


    # =====================================================
    # BUTTON CREATORS
    # =====================================================

    def add_scientific_button(
        self,
        text,
        command
    ):

        button = Button(
            text=text,
            font_size=sp(15),
            background_normal="",
            background_color=GRAY,
            color=BLACK
        )

        button.bind(
            on_release=command
        )

        self.scientific_frame.add_widget(
            button
        )

        return button


    def add_normal_button(
        self,
        text,
        command,
        bg=WHITE,
        fg=BLACK
    ):

        button = Button(
            text=text,
            font_size=sp(20),
            background_normal="",
            background_color=bg,
            color=fg
        )

        button.bind(
            on_release=command
        )

        self.button_frame.add_widget(
            button
        )


    # =====================================================
    # CALCULATION
    # =====================================================

    def format_result(
        self,
        result
    ):

        if isinstance(
            result,
            float
        ):

            if (
                math.isfinite(result)
                and result.is_integer()
            ):

                return str(
                    int(result)
                )

            return f"{result:.12g}"

        return str(result)


    def evaluate_expression(
        self,
        expression
    ):

        expression = expression.replace(
            "×",
            "*"
        )

        expression = expression.replace(
            "÷",
            "/"
        )

        expression = expression.replace(
            "^",
            "**"
        )

        return eval(
            expression,
            {"__builtins__": {}},
            {
                "pi": math.pi,
                "e": math.e
            }
        )


    def get_result(self):

        expression = (
            self.expression_label.text
        )

        if not expression:
            return None

        try:

            if expression[-1] in "+-×÷^.":
                return None

            if (
                expression.count("(")
                != expression.count(")")
            ):

                return None

            return self.evaluate_expression(
                expression
            )

        except:

            return None


    def update_answer(self):

        result = self.get_result()

        if result is None:

            self.answer_label.text = ""

        else:

            self.answer_label.text = (
                self.format_result(result)
            )


    # =====================================================
    # BASIC FUNCTIONS
    # =====================================================

    def number(
        self,
        n
    ):

        if self.last_result:

            self.expression_label.text = ""
            self.answer_label.text = ""

            self.last_result = False

        current = (
            self.expression_label.text
        )

        self.expression_label.text = (
            current + n
        )

        self.update_answer()


    def operator(
        self,
        op
    ):

        if self.last_result:

            result = (
                self.expression_label.text
            )

            self.expression_label.text = (
                result + op
            )

            self.answer_label.text = ""

            self.last_result = False

            return

        current = (
            self.expression_label.text
        )

        if (
            current
            and current[-1] in "+-×÷^"
        ):

            current = current[:-1]

        self.expression_label.text = (
            current + op
        )

        self.update_answer()


    def clear(
        self,
        instance=None
    ):

        self.expression_label.text = ""
        self.answer_label.text = ""

        self.last_result = False


    def backspace(
        self,
        instance=None
    ):

        if self.last_result:
            return

        current = (
            self.expression_label.text
        )

        self.expression_label.text = (
            current[:-1]
        )

        self.update_answer()


    def calculate(
        self,
        instance=None
    ):

        result = self.get_result()

        if result is None:
            return

        self.expression_label.text = (
            self.format_result(result)
        )

        self.answer_label.text = ""

        self.last_result = True


    # =====================================================
    # SCIENTIFIC FUNCTIONS
    # =====================================================

    def scientific_result(
        self,
        function
    ):

        try:

            result = self.get_result()

            if result is None:
                return

            result = function(result)

            self.expression_label.text = (
                self.format_result(result)
            )

            self.answer_label.text = ""

            self.last_result = True

        except:

            self.answer_label.text = "Error"


    def square_root(
        self,
        instance=None
    ):

        self.scientific_result(
            math.sqrt
        )


    def square(
        self,
        instance=None
    ):

        self.scientific_result(
            lambda x: x ** 2
        )


    def cube_root(
        self,
        instance=None
    ):

        def root(x):

            if x >= 0:
                return x ** (1 / 3)

            return -(
                (-x) ** (1 / 3)
            )

        self.scientific_result(
            root
        )


    def reciprocal(
        self,
        instance=None
    ):

        def inverse(x):

            if x == 0:
                raise ValueError

            return 1 / x

        self.scientific_result(
            inverse
        )


    def plus_minus(
        self,
        instance=None
    ):

        self.scientific_result(
            lambda x: -x
        )


    def factorial(
        self,
        instance=None
    ):

        def fact(x):

            if (
                x < 0
                or not float(x).is_integer()
            ):

                raise ValueError

            return math.factorial(
                int(x)
            )

        self.scientific_result(
            fact
        )


    def percent(
        self,
        instance=None
    ):

        self.scientific_result(
            lambda x: x / 100
        )


    def trig(
        self,
        name
    ):

        def calculate_trig(x):

            if name == "sin":

                value = math.sin(
                    math.radians(x)
                    if self.angle_mode == "DEG"
                    else x
                )

            elif name == "cos":

                value = math.cos(
                    math.radians(x)
                    if self.angle_mode == "DEG"
                    else x
                )

            else:

                value = math.tan(
                    math.radians(x)
                    if self.angle_mode == "DEG"
                    else x
                )

            if abs(value) < 1e-12:

                value = 0

            return value


        self.scientific_result(
            calculate_trig
        )


    def logarithm(
        self,
        name
    ):

        if name == "log":

            self.scientific_result(
                math.log10
            )

        else:

            self.scientific_result(
                math.log
            )


    def insert_pi(
        self,
        instance=None
    ):

        if self.last_result:

            self.expression_label.text = ""
            self.answer_label.text = ""

            self.last_result = False

        current = (
            self.expression_label.text
        )

        self.expression_label.text = (
            current + "pi"
        )

        self.update_answer()


    def bracket(
        self,
        value
    ):

        if self.last_result:

            self.expression_label.text = ""
            self.answer_label.text = ""

            self.last_result = False

        current = (
            self.expression_label.text
        )

        self.expression_label.text = (
            current + value
        )

        self.update_answer()


    def power(
        self,
        instance=None
    ):

        self.operator("^")


    def change_angle(
        self,
        instance=None
    ):

        if self.angle_mode == "DEG":

            self.angle_mode = "RAD"

            self.angle_button.text = "RAD"

        else:

            self.angle_mode = "DEG"

            self.angle_button.text = "DEG"


    # =====================================================
    # SHOW / HIDE SCIENTIFIC BUTTONS
    # =====================================================

    def toggle_scientific(
        self,
        instance=None
    ):

        if self.scientific_open:

            # CLOSE

            self.scientific_frame.height = 0

            self.scientific_frame.opacity = 0

            self.scientific_frame.disabled = True

            self.menu_icon = "menu"

            self.update_menu_icon()

            self.scientific_open = False

        else:

            # OPEN

            self.scientific_frame.height = dp(180)

            self.scientific_frame.opacity = 1

            self.scientific_frame.disabled = False

            self.menu_icon = "close"

            self.update_menu_icon()

            self.scientific_open = True


# =========================================================
# APP
# =========================================================

class ScientificCalculatorApp(
    App
):

    def build(self):

        self.title = (
            "Scientific Calculator"
        )

        return ScientificCalculator()


# =========================================================
# START
# =========================================================

ScientificCalculatorApp().run()
