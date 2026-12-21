# Advanced CLI Calculator

A Python command-line interpreter that calculates equations.

## Features

- Calculates real number expressions with spaces, tabs, and nested `()` parentheses.
- Distinguishes between **binary subtraction**, **unary minus**, and **sign minus**.
- Converts infix expressions to postfix notation and calculates them using a stack.
- Error handling for invalid syntax, division/modulo by zero and undefined math operations.

## Operators & Priority

Higher priority values are evaluated first. Operators with equal priority are evaluated **left to right**, including exponentiation (`^`).

| Operator       | Symbol | Type | Priority | Notes                                                                                 |
|----------------| --- | --- |----------|---------------------------------------------------------------------------------------|
| Addition       | `+` | Binary | 1        | Binary only (no unary `+`)                                                            |
| Subtraction    | `-` | Binary | 1        |                                                                                       |
| Multiplication | `*` | Binary | 2        |                                                                                       |
| Division       | `/` | Binary | 2        | Raises `ZeroDivisionError` on division by 0                                           |
| Unary Minus    | `-` (`u-`) | Left-unary | 2.5      | Start of an expression or `(`, e.g. `-2^2 = -4`                                       |
| Power          | `^` | Binary | 3        | Reads left to right (`2^3^2 = 64`), rejects `0` to negative power and complex results |
| Modulu         | `%` | Binary | 4        | Raises `ZeroDivisionError` on modulu by 0                                             |
| Maximum        | `$` | Binary | 5        |                                                                                       |
| Minimum        | `&` | Binary | 5        |                                                                                       |
| Average        | `@` | Binary | 5        |                                                                                       |
| Negate | `~` | Left-unary | 6        | Flips sign, cannot follow `~`, `u-`, or `s-`                                          |
| Factorial      | `!` | Right-unary | 6        | Non-negative integers only                                                            |
| Digit Sum      | `#` | Right-unary | 6        | Non-negative numbers, ignores `.` and scientific-notation exponent                    |
| Sign Minus     | `-` (`s-`) | Left-unary | 7        | After an operator, binds tightly to its operand                                       |

## Running the Calculator
Run main and enter the equations. 

Type exit (or press Ctrl+C) to quit.
