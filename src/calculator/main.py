from .postfix_calculator import PostfixCalculator
from .tokenizer import Tokenizer


def evaluate(equation: str) -> float:
    tokenizer = Tokenizer(equation)
    tokens = tokenizer.get_tokens()
    calculator = PostfixCalculator(tokens)
    return calculator.calculate_result()


def main() -> None:
    while True:
        try:
            equation = input("Enter an equation (or 'exit' to quit):\n")
            if equation.strip().lower() == "exit":
                break
            result = evaluate(equation)
            print(f"The result is: {result}")
        except (ValueError, ZeroDivisionError, OverflowError) as err:
            print(f"Error: {err}")
        except RecursionError:
            print("Error: Expression is too deeply nested")
        except (KeyboardInterrupt, EOFError):
            print("\nExiting...")
            break


if __name__ == "__main__":
    main()
