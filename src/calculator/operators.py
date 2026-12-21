from abc import ABC, abstractmethod


class Operator(ABC):
    """Base class for all calculator operators with a symbol and priority level."""

    def __init__(self, symbol, priority):
        self.symbol = symbol
        self.priority = priority


class BinaryOperator(Operator):
    """Abstract base class for operators that take two operands."""

    def __init__(self, symbol, priority):
        super().__init__(symbol, priority)

    @staticmethod
    @abstractmethod
    def calculate(a, b):
        pass


class UnaryOperator(Operator):
    """Abstract base class for operators that take one operand on a given side."""

    def __init__(self, symbol, priority, side):
        super().__init__(symbol, priority)
        self.side = side

    @staticmethod
    @abstractmethod
    def calculate(a):
        pass


class Add(BinaryOperator):
    def __init__(self):
        super().__init__("+", 1)

    @staticmethod
    def calculate(a, b):
        return a + b


class Substract(BinaryOperator):
    def __init__(self):
        super().__init__("-", 1)

    @staticmethod
    def calculate(a, b):
        return a - b


class Multiply(BinaryOperator):
    def __init__(self):
        super().__init__("*", 2)

    @staticmethod
    def calculate(a, b):
        return a * b


class Divide(BinaryOperator):
    def __init__(self):
        super().__init__("/", 2)

    @staticmethod
    def calculate(a, b):
        if b == 0:
            raise ZeroDivisionError("Cant divide by zero")
        return a / b


class Power(BinaryOperator):
    """If more than 1 power is used in a row, it reads left to right and not right to left, 0^0 returns 1."""

    def __init__(self):
        super().__init__("^", 3)

    @staticmethod
    def calculate(a, b):
        if a == 0 and b < 0:
            raise ZeroDivisionError("Cant raise zero to a negative power")
        result = pow(a, b)
        if isinstance(result, complex):
            raise ValueError("Result is not a real number")  # noqa: TRY004
        return result


class Modulu(BinaryOperator):
    def __init__(self):
        super().__init__("%", 4)

    @staticmethod
    def calculate(a, b):
        if b == 0:
            raise ZeroDivisionError("Cant divide by zero")
        return a % b


class Max(BinaryOperator):
    def __init__(self):
        super().__init__("$", 5)

    @staticmethod
    def calculate(a, b):
        return max(a, b)


class Min(BinaryOperator):
    def __init__(self):
        super().__init__("&", 5)

    @staticmethod
    def calculate(a, b):
        return min(a, b)


class Avarage(BinaryOperator):
    def __init__(self):
        super().__init__("@", 5)

    @staticmethod
    def calculate(a, b):
        return (a + b) / 2


class Negate(UnaryOperator):
    """Flips the sign of the expression, cannot have more than one negate on an expression or having sign/unary minuses before it."""

    def __init__(self):
        super().__init__("~", 6, "left")

    @staticmethod
    def calculate(a):
        return -1 * a


class Factorial(UnaryOperator):
    def __init__(self):
        super().__init__("!", 6, "right")

    @staticmethod
    def calculate(a):
        if a < 0:
            raise ValueError("Cant do factorial on a negative number")
        elif not float(a).is_integer():
            raise ValueError("Cant do factorial on a not whole number")

        result = 1
        for i in range(2, int(a) + 1):
            result *= i
        return result


class SignMinus(UnaryOperator):
    """Sign minus (-) after an operator, sticks tightly to its operand."""

    def __init__(self):
        super().__init__("-", 7, "left")

    @staticmethod
    def calculate(a):
        return -1 * a


class UnaryMinus(UnaryOperator):
    """a minus (or a couple of them) at the start of an expression or parentheses."""

    def __init__(self):
        # Priority 2.5 places it above */ (2) and below ^ (3), so -2^2 = -4.
        super().__init__("-", 2.5, "left")

    @staticmethod
    def calculate(a):
        return -1 * a


class DigitsSum(UnaryOperator):
    """sums up digits for non-negative numbers."""

    def __init__(self):
        super().__init__("#", 6, "right")

    @staticmethod
    def calculate(a):
        if a < 0:
            raise ValueError("Digits sum cant be used on negative numbers")
        total = 0
        number = str(a)
        for char in number:
            if char == "e" or char == "E":
                break
            if char != ".":
                total += int(char)
        return total


# "s-" and "u-" distinguish sign and unary minus from binary "-".
OPERATORS = {
    "+": Add(),
    "-": Substract(),
    "*": Multiply(),
    "/": Divide(),
    "^": Power(),
    "%": Modulu(),
    "$": Max(),
    "&": Min(),
    "@": Avarage(),
    "~": Negate(),
    "!": Factorial(),
    "s-": SignMinus(),
    "u-": UnaryMinus(),
    "#": DigitsSum(),
}
