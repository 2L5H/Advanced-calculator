from typing import Any

from .operators import OPERATORS, BinaryOperator, UnaryOperator


class Tokenizer:
    """Parses a raw math string into a list of tokens while also checking the equations validity."""

    def __init__(self, equation: str, operators: dict = OPERATORS):
        self.equation = equation.strip()
        self.valid_symbols = set("0123456789.() \t")
        self.operators = operators

    @staticmethod
    def _get_num(num_str: str) -> float:
        """Convert a number string into a float, raising ValueError if invalid."""
        try:
            return float(num_str)
        except ValueError:
            raise ValueError("invalid number")

    def _scan_raw(self, it_equation, in_params: bool = False) -> list:
        """Group characters into floats, operators, and lists (which are sub equations)."""
        raw_tokens: list[Any] = []
        num_str = ""
        for token in it_equation:
            if token == " " or token == "\t":
                if num_str != "":
                    raw_tokens.append(self._get_num(num_str))
                    num_str = ""
                continue
            if token not in self.operators and token not in self.valid_symbols:
                raise ValueError("invalid character in equation")

            if token == "(":
                if num_str != "":
                    raw_tokens.append(self._get_num(num_str))
                    num_str = ""
                raw_tokens.append(self._scan_raw(it_equation, True))
            elif token == ")":
                if not in_params:
                    raise ValueError("uneven params")
                if num_str != "":
                    raw_tokens.append(self._get_num(num_str))
                return raw_tokens
            elif "0" <= token <= "9":
                num_str += token
            elif token == ".":
                if "." in num_str:
                    raise ValueError("number has more than 1 dots")
                num_str += token

            elif token in self.operators:
                if num_str != "":
                    raw_tokens.append(self._get_num(num_str))
                    num_str = ""
                raw_tokens.append(token)

        if in_params:
            raise ValueError("uneven params")
        if num_str != "":
            raw_tokens.append(self._get_num(num_str))
        return raw_tokens

    def _classify_minuses(self, raw_tokens: list) -> list:
        """Replace each '-' with 'u-', 's-', or binary '-' based on their place."""
        is_start = True
        tokens: list[Any] = []
        for token in raw_tokens:
            if isinstance(token, list):
                is_start = False
                tokens.append(self._classify_minuses(token))
            elif token == "-":
                if is_start:
                    tokens.append("u-")
                else:
                    prev = tokens[-1]
                    if isinstance(prev, str) and prev in self.operators:
                        op = self.operators[prev]
                        if isinstance(op, BinaryOperator) or (
                            isinstance(op, UnaryOperator) and op.side == "left"
                        ):
                            tokens.append("s-")
                        else:
                            tokens.append("-")
                    else:
                        tokens.append("-")
            else:
                tokens.append(token)
                is_start = False
        return tokens

    def _validate(self, tokens: list) -> None:
        """Validate token sequence and syntax rules, raising ValueError on failure."""
        prev = None
        expect_operand = True

        if not tokens:
            raise ValueError("The equation or one of the params are empty")
        for token in tokens:
            is_operator = isinstance(token, str) and token in self.operators
            if expect_operand:
                if is_operator:
                    op = self.operators[token]
                    if isinstance(op, BinaryOperator) or (
                        isinstance(op, UnaryOperator) and op.side == "right"
                    ):
                        raise ValueError(
                            "Expected operand, got binary operator or right unary operator instead"
                        )
                    elif token == "~" and (prev == "~" or prev == "s-" or prev == "u-"):
                        raise ValueError(
                            "Theres a tilde after another tilde or a sign minus or a unary minus"
                        )

                else:
                    expect_operand = False
                    if isinstance(token, list):
                        self._validate(token)

            else:
                if is_operator:
                    op = self.operators[token]
                    if isinstance(op, UnaryOperator) and op.side == "left":
                        raise ValueError(
                            "Expected a binary or right unary operator got left unary operator instead"
                        )
                    elif isinstance(op, BinaryOperator):
                        expect_operand = True
                else:
                    raise ValueError(
                        "Expected a binary or right unary operator got opernad instead"
                    )
            prev = token
        if expect_operand:
            raise ValueError("Expected an operand at the end, got nothing instead")

    def get_tokens(self) -> list:
        """Scan, classify minuses, and validate the expression."""
        it_equation = iter(self.equation)
        tokens = self._scan_raw(it_equation)
        tokens = self._classify_minuses(tokens)
        self._validate(tokens)
        return tokens
