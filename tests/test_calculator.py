import pytest

from calculator.postfix_calculator import PostfixCalculator
from calculator.tokenizer import Tokenizer


# test bad syntax on equations checks
@pytest.mark.parametrize("bad_expr", ["4+~~7", "3--~9", "2~+3", "5~"])
def test_tilde_errors(bad_expr):
    with pytest.raises(ValueError):
        Tokenizer(bad_expr).get_tokens()


@pytest.mark.parametrize("bad_expr", ["", "     ", "   \t", "  \n", "()", "2 + ()"])
def test_empty_equation(bad_expr):
    with pytest.raises(ValueError):
        Tokenizer(bad_expr).get_tokens()


@pytest.mark.parametrize("bad_expr", ["!5-7", "5-!9"])
def test_right_unaries_on_left(bad_expr):
    with pytest.raises(ValueError):
        Tokenizer(bad_expr).get_tokens()


@pytest.mark.parametrize("bad_expr", ["2+-5!", "(2-7)!", "~--3!"])
def test_negative_factorial(bad_expr):
    with pytest.raises(ValueError):
        tokens = Tokenizer(bad_expr).get_tokens()
        PostfixCalculator(tokens).calculate_result()


@pytest.mark.parametrize("bad_expr", ["2/0", "2/(8-8)"])
def test_division_by_zero(bad_expr):
    with pytest.raises(ZeroDivisionError):
        tokens = Tokenizer(bad_expr).get_tokens()
        PostfixCalculator(tokens).calculate_result()


@pytest.mark.parametrize("bad_expr", ["2%0", "5%(2^0 - 1)"])
def test_modulu_by_zero(bad_expr):
    with pytest.raises(ZeroDivisionError):
        tokens = Tokenizer(bad_expr).get_tokens()
        PostfixCalculator(tokens).calculate_result()


@pytest.mark.parametrize("bad_expr", ["2^*3", "2++5"])
def test_two_binary_operators(bad_expr):
    with pytest.raises(ValueError):
        Tokenizer(bad_expr).get_tokens()


@pytest.mark.parametrize("bad_expr", ["3 6", "3~7", "4~@3", "3 (6+1)"])
def test_no_binary_operator(bad_expr):
    with pytest.raises(ValueError):
        Tokenizer(bad_expr).get_tokens()


@pytest.mark.parametrize("bad_expr", ["5+[1-9]", "3A1", "6*{2+6}", "4>2"])
def test_unrecognized_chars(bad_expr):
    with pytest.raises(ValueError):
        Tokenizer(bad_expr).get_tokens()


@pytest.mark.parametrize("bad_expr", ["3+(5", "5*2)", "5*(-13+9))", "4/3^(15-10))"])
def test_uneven_params(bad_expr):
    with pytest.raises(ValueError):
        Tokenizer(bad_expr).get_tokens()


@pytest.mark.parametrize("bad_expr", [" . ", "1.2.3", "3..2"])
def test_bad_decimal_dots(bad_expr):
    with pytest.raises(ValueError):
        Tokenizer(bad_expr).get_tokens()


@pytest.mark.parametrize("bad_expr", ["+3-2", "3+8/"])
def test_binary_operator_on_start_or_end(bad_expr):
    with pytest.raises(ValueError):
        Tokenizer(bad_expr).get_tokens()


@pytest.mark.parametrize("bad_expr", ["1+-5^0.5", "7/-4^1.8"])
def test_root_of_negative(bad_expr):
    with pytest.raises(ValueError):
        tokens = Tokenizer(bad_expr).get_tokens()
        PostfixCalculator(tokens).calculate_result()


@pytest.mark.parametrize("bad_expr", ["0^-7", "0^(5-9)"])
def test_0_power_negative(bad_expr):
    with pytest.raises(ZeroDivisionError):
        tokens = Tokenizer(bad_expr).get_tokens()
        PostfixCalculator(tokens).calculate_result()


@pytest.mark.parametrize("bad_expr", ["2.5!", "1-(4+8.6)!"])
def test_unwhole_factorial(bad_expr):
    with pytest.raises(ValueError):
        tokens = Tokenizer(bad_expr).get_tokens()
        PostfixCalculator(tokens).calculate_result()


def test_negative_sum_digits():
    with pytest.raises(ValueError):
        tokens = Tokenizer("(-123)#").get_tokens()
        PostfixCalculator(tokens).calculate_result()


# test operators working / basic equations
def eval_expr(expr: str) -> float:
    tokens = Tokenizer(expr).get_tokens()
    return PostfixCalculator(tokens).calculate_result()


@pytest.mark.parametrize(
    "expr, expected",
    [
        ("2+3", 5.0),
        ("7-4", 3.0),
        ("3*5", 15.0),
        ("10/4", 2.5),
        ("3^2", 9.0),
        ("10%3", 1.0),
        ("4$9", 9.0),
        ("4&9", 4.0),
        ("4@10", 7.0),
        ("~5", -5.0),
        ("4!", 24.0),
        ("-7!", -5040.0),
        ("2+-3", -1.0),
        ("2^3^2", 64.0),
        ("123#", 6.0),
        ("99##", 9.0),
        ("2.3#", 5.0),
    ],
)
def test_operators(expr, expected):
    assert eval_expr(expr) == pytest.approx(expected)


@pytest.mark.parametrize(
    "expr, expected",
    [("2*7 + 5 - 4", 15.0), ("5! / 2 + 0.5", 60.5), ("(4!) @ (2^5)", 28.0)],
)
def test_simple_expressions(expr, expected):
    assert eval_expr(expr) == pytest.approx(expected)


# test complex equations
@pytest.mark.parametrize(
    "expr, expected",
    [
        ("2+--(3+4)*2^2-6/3 - 30", -2.0),
        ("((2+3)*4) -(6/2) +5^  2", 42.0),
        ("~-----(10+2*(3+4)-(8%3)^2)", 20.0),
        ("(2+(-2)^2*(3+1)) $ (18-0.001)", 18.0),
        ("~--(3!! / ---(--((4*2/8) @ ((3-2) $ (2-3))))) + 1", 721.0),
        ("((10-3-2) * (4 @ 8)) / (2^2)", 7.5),
        ("(18/3/2) + ((2 @ 4) $ (10 & 3))", 6.0),
        ("((2+3)*4-5)%(6&9)$(7@3)", 3.0),
        ("((1.5+2.5)^2-(3!))/(0.5*4)", 5.0),
        ("~-((3! - (2^2))^(2+1)) + ((10/4) * 8)", 28.0),
        ("(  ( ( (1+2)*3)  -4) @((5*2)-1))+3 !", 13.0),
        ("((2 ^ 4) - (3 * 5))! + (9 % 4) * (10 @ 2)", 7.0),
        ("---(2+3)*(--(4-1))+(~--5)", -20.0),
        ("1 + 1.1^(1.2^(1.1^(1.3^1.4))) + 1", 3.1246707981),
        ("((17 % 5) + (23 % 6)) * ((3!) & ((2^3) - 1))", 42.0),
        ("((12 / 4)!)! / (5! * 3) + 1", 3.0),
        ("((0! + 1) ^ (2+2)) / (4+4) * 5", 10.0),
        ("~( (3! - 1) * (2 ^ 2) ) + (10 @ 20)", -5.0),
        ("((20 / 4 / 2) + (5 $ 11)) * (4 - 1) - (3!)", 34.5),
        ("~((2^3)@(14&10))+((18%5)*(2+1))", 0.0),
    ],
)
def test_complex_expressions(expr, expected):
    assert eval_expr(expr) == pytest.approx(expected)
