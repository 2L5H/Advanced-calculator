from operators import OPERATORS


class Tokenizer:
    def __init__(self, equation: str, operatros: dict = OPERATORS):
        self.equation = equation.strip()
        self.valid_symbols = set("0123456789.() \t")
        self.operators = operatros

    @staticmethod
    def _get_num(num_str: str) -> float:
        try:
            return float(num_str)
        except ValueError:
            raise ValueError("invalid number")

    def _scan_raw(self, it_equation, in_params: bool = False) -> list:
        raw_tokens = []
        num_str = ""
        for char in it_equation:
            if char == ' ' or char == '\t':
                if num_str != "":
                    raw_tokens.append(self._get_num(num_str))
                    num_str = ""
                continue
            if char not in self.operators and char not in self.valid_symbols:
                raise ValueError("invalid character in equation")

            if char == '(':
                if num_str != "":
                    raw_tokens.append(self._get_num(num_str))
                    num_str = ""
                raw_tokens.append(self._scan_raw(it_equation, True))
            elif char == ')':
                if not in_params:
                    raise ValueError("uneven params")
                if num_str != "":
                    raw_tokens.append(self._get_num(num_str))
                return raw_tokens
            elif '0' <= char <= '9':
                num_str += char
            elif char == ".":
                if "." in num_str:
                    raise ValueError("number has more than 1 dots")
                num_str += char

            elif char in self.operators:
                if num_str != "":
                    raw_tokens.append(self._get_num(num_str))
                    num_str = ""
                raw_tokens.append(char)

        if in_params:
            raise ValueError("uneven params")
        if num_str != "":
            raw_tokens.append(self._get_num(num_str))
        return raw_tokens

    # def get_tokens(self) -> list:
    #     tokens = []
    #     is_start = True
    #     num_str = ""
    #     prev_is_spacing = False
    #     prev = None
    #
    #     for char in self.equation:
    #         appended = False
    #         if char == ' ' or char == '\t':
    #             prev_is_spacing = True
    #             continue
    #         if char not in OPERATORS and not char.isdigit() and char != '.':
    #             raise ValueError("invalid character in equation")
    #
    #         if char == '-' and is_start:
    #             appended = True
    #             tokens.append('u-')
    #
    #         if char == '-' and prev in OPERATORS and not is_start and prev != '!':
    #             appended = True
    #             tokens.append('s-')
    #
    #         if char in OPERATORS and not appended:
    #             if is_start:
    #                 raise ValueError("cant have oper")
    #             try:
    #                 tokens.append(float(num_str))
    #                 num_str = ""
    #                 if not appended:
    #                     tokens.append(char)
    #             except ValueError:
    #                 if not appended:
    #                     tokens.append(char)
    #
    #         if char.isdigit():
    #             is_start = False
    #             num_str += char
    #         if char == ".":
    #             is_start = False
    #             if "." in num_str:
    #                 raise ValueError("Invalid number format")
    #             num_str += char
    #         prev = char
    #
    #     if num_str != "":
    #         tokens.append(float(num_str))
    #     return tokens