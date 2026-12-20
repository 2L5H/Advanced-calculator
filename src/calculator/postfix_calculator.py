from .operators import Operator, OPERATORS, UnaryOperator, Power


class PostfixCalculator:
    def __init__(self, tokens: list, operators: dict = OPERATORS):
        self.tokens = tokens
        self.operators = operators

    def _convert_to_postfix(self, tokens: list) -> list:
        stack: list[Operator] = []
        postfix_tokens = []
        for token in tokens:
            if isinstance(token, float):
                postfix_tokens.append(token)
            elif isinstance(token, list):
                eq_in_params = self._convert_to_postfix(token)
                for params_token in eq_in_params:
                    postfix_tokens.append(params_token)
            else:
                op = self.operators[token]
                if isinstance(op, UnaryOperator) and op.side == "left":
                    stack.append(op)
                else:
                    while stack:
                        if isinstance(op, Power):
                            if stack[-1].priority > op.priority:
                                postfix_tokens.append(stack.pop())
                            else:
                                break
                        else:
                            if stack[-1].priority >= op.priority:
                                postfix_tokens.append(stack.pop())
                            else:
                                break
                    stack.append(op)
        while stack:
            postfix_tokens.append(stack.pop())
        return postfix_tokens

    def calculate_result(self) -> float:
        postfix_tokens = self._convert_to_postfix(self.tokens)
        stack: list[float] = []
        for token in postfix_tokens:
            if isinstance(token, float):
                stack.append(token)
            else:
                right = stack.pop()
                if isinstance(token, UnaryOperator):
                    stack.append(token.calculate(right))
                else:
                    left = stack.pop()
                    stack.append(token.calculate(left, right))
        return stack.pop()