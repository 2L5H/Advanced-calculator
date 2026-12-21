from abc import ABC, abstractmethod


class Operator(ABC):
    def __init__(self, symbol, priority):
        self.symbol = symbol
        self.priority = priority


class BinaryOperator(Operator):
    def __init__(self, symbol, priority):
        super().__init__(symbol, priority)

    @staticmethod
    @abstractmethod
    def calculate(a, b):
        pass


class UnaryOperator(Operator):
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
    def __init__(self):
        super().__init__("-", 7, "left")

    @staticmethod
    def calculate(a):
        return -1 * a


class UnaryMinus(UnaryOperator):
    def __init__(self):
        super().__init__("-", 2.5, "left")

    @staticmethod
    def calculate(a):
        return -1 * a


class DigitsSum(UnaryOperator):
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
