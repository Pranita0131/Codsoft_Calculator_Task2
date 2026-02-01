import math
from typing import Callable, List, Tuple, Union

Number = float

# Core arithmetic operations

def add(a: Number, b: Number) -> Number:
    return a + b


def subtract(a: Number, b: Number) -> Number:
    return a - b


def multiply(a: Number, b: Number) -> Number:
    return a * b


def divide(a: Number, b: Number) -> Number:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def floor_divide(a: Number, b: Number) -> Number:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a // b


def modulus(a: Number, b: Number) -> Number:
    if b == 0:
        raise ZeroDivisionError("Cannot take modulus by zero")
    return a % b


def power(a: Number, b: Number) -> Number:
    return a ** b


def square_root(a: Number, b: Number = 0) -> Number:
    if a < 0:
        raise ValueError("Cannot take square root of negative number")
    return math.sqrt(a)


def log10(a: Number, b: Number = 0) -> Number:
    if a <= 0:
        raise ValueError("Logarithm undefined for non-positive numbers")
    return math.log10(a)


# Operation registry: (label, function, is_unary)
# is_unary indicates if the function only needs the first number
OPERATIONS = [
    ("Add (+)", add, False),
    ("Subtract (-)", subtract, False),
    ("Multiply (×)", multiply, False),
    ("Divide (÷)", divide, False),
    ("Floor Divide (//)", floor_divide, False),
    ("Modulus (%)", modulus, False),
    ("Power (^)", power, False),
    ("Square Root (√)", square_root, True),
    ("Log (log10)", log10, True),
]

OP_SYMBOLS = {
    "Add (+)": "+",
    "Subtract (-)": "-",
    "Multiply (×)": "×",
    "Divide (÷)": "÷",
    "Floor Divide (//)": "//",
    "Modulus (%)": "%",
    "Power (^)": "^",
    "Square Root (√)": "√",
    "Log (log10)": "log10",
}


def calculate(label: str, a: Number, b: Number) -> Number:
    for _label, fn, is_unary in OPERATIONS:
        if _label == label:
            if is_unary:
                return fn(a)
            return fn(a, b)
    raise ValueError(f"Unknown operation: {label}")
