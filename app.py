import math
import re

from flask import Flask, render_template, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

MAX_INTEGER_DIGITS = 256
MAX_EULER_INPUT = 1_000_000_000_000


class CalculationInputError(ValueError):
    pass


def read_integer(name, label):
    value = request.form.get(name, "").strip()
    if not re.fullmatch(r"[+-]?[0-9]+", value):
        raise CalculationInputError(f"Unesite ceo broj za polje „{label}“.")

    digits = value.lstrip("+-")
    if len(digits) > MAX_INTEGER_DIGITS:
        raise CalculationInputError(
            f"Broj u polju „{label}“ može imati najviše {MAX_INTEGER_DIGITS} cifara."
        )
    return int(value)


def read_modulus():
    modulus = read_integer("mod", "modul")
    if modulus <= 0:
        raise CalculationInputError("Modul mora biti pozitivan ceo broj.")
    return modulus


def render_calculation(tool, calculate):
    form_values = {
        name: request.form.get(name, "")
        for name in ("num1", "num2", "mod")
    }
    try:
        result = str(calculate())
        error = None
        status = 200
    except CalculationInputError as exc:
        result = None
        error = str(exc)
        status = 400

    return (
        render_template(
            "index.html",
            active_tool=tool,
            result=result,
            error=error,
            form_values=form_values,
        ),
        status,
    )


def euler_totient(n):
    result = n
    factor = 2
    remaining = n
    while factor * factor <= remaining:
        if remaining % factor == 0:
            while remaining % factor == 0:
                remaining //= factor
            result -= result // factor
        factor += 1
    if remaining > 1:
        result -= result // remaining
    return result


def solve_linear_congruence(a, b, modulus):
    divisor = math.gcd(a, modulus)
    if b % divisor:
        return "Nema rešenja za unete vrednosti."

    period = modulus // divisor
    if period == 1:
        return "Svaki ceo broj je rešenje."

    solution = (
        (b // divisor) * pow(a // divisor, -1, period)
    ) % period
    return f"x ≡ {solution} (mod {period})"


def extended_gcd(a, b):
    old_remainder, remainder = abs(a), abs(b)
    old_a, current_a = 1, 0
    old_b, current_b = 0, 1

    while remainder:
        quotient = old_remainder // remainder
        old_remainder, remainder = (
            remainder,
            old_remainder - quotient * remainder,
        )
        old_a, current_a = current_a, old_a - quotient * current_a
        old_b, current_b = current_b, old_b - quotient * current_b

    if a < 0:
        old_a = -old_a
    if b < 0:
        old_b = -old_b
    return old_remainder, old_a, old_b


@app.route("/")
def home():
    return render_template(
        "index.html",
        active_tool=None,
        result=None,
        error=None,
        form_values={},
    )


@app.route("/modadd", methods=["POST"])
def modadd():
    return render_calculation(
        "modadd",
        lambda: (read_integer("num1", "prvi broj")
                 + read_integer("num2", "drugi broj")) % read_modulus(),
    )


@app.route("/modsub", methods=["POST"])
def modsub():
    return render_calculation(
        "modsub",
        lambda: (read_integer("num1", "prvi broj")
                 - read_integer("num2", "drugi broj")) % read_modulus(),
    )


@app.route("/modmul", methods=["POST"])
def modmul():
    return render_calculation(
        "modmul",
        lambda: (read_integer("num1", "prvi broj")
                 * read_integer("num2", "drugi broj")) % read_modulus(),
    )


@app.route("/nzs", methods=["POST"])
def nzs():
    def calculate():
        first = read_integer("num1", "prvi broj")
        second = read_integer("num2", "drugi broj")
        if first == 0 or second == 0:
            return 0
        return abs(first // math.gcd(first, second) * second)

    return render_calculation("nzs", calculate)


@app.route("/nzd", methods=["POST"])
def nzd():
    return render_calculation(
        "nzd",
        lambda: math.gcd(
            read_integer("num1", "prvi broj"),
            read_integer("num2", "drugi broj"),
        ),
    )


@app.route("/euler", methods=["POST"])
def euler():
    def calculate():
        number = read_integer("num1", "n")
        if not 1 <= number <= MAX_EULER_INPUT:
            raise CalculationInputError(
                f"n mora biti između 1 i {MAX_EULER_INPUT:,}.".replace(",", ".")
            )
        return euler_totient(number)

    return render_calculation("euler", calculate)


@app.route("/inverse", methods=["POST"])
def inverse():
    def calculate():
        number = read_integer("num1", "broj")
        modulus = read_modulus()
        if modulus == 1:
            raise CalculationInputError("Modul inverznog elementa mora biti veći od 1.")
        if math.gcd(number, modulus) != 1:
            return "Broj nema inverzni element za ovaj modul (NZD nije 1)."
        return pow(number, -1, modulus)

    return render_calculation("inverse", calculate)


@app.route("/kongruencija", methods=["POST"])
def kongruencija():
    def calculate():
        coefficient = read_integer("num1", "A")
        value = read_integer("num2", "B")
        modulus = read_modulus()
        return solve_linear_congruence(coefficient, value, modulus)

    return render_calculation("kongruencija", calculate)


@app.route("/blankship", methods=["POST"])
def blankship():
    def calculate():
        first = read_integer("num1", "prvi broj")
        second = read_integer("num2", "drugi broj")
        divisor, first_coefficient, second_coefficient = extended_gcd(first, second)
        return (
            f"{divisor} = ({first_coefficient}) × {first} "
            f"+ ({second_coefficient}) × {second}"
        )

    return render_calculation("blankship", calculate)
