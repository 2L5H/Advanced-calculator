from operators import Operator, OPERATORS


class PostfixCalculator:
    def __init__(self, tokens: list, operators: dict = OPERATORS):
        self.tokens = tokens
        self.operatotrs = operators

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
                while stack:
                    op = self.operatotrs[token]
                    if stack[-1].priority >= op.priority:
                        stack.pop()
                        postfix_tokens.append(op)
                    else:
                        stack.append(token)
                        break
        while stack:
            postfix_tokens.append(stack.pop())
        return postfix_tokens
    