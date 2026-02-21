"""
Variable+ Equation Solver

Solves linear and quadratic equations using standard algebraic methods.

Supports:
- Linear: 2x + 3 = 7 → x = 2
- Quadratic: x² + 2x - 3 = 0 → x = [1.0, -3.0]
- Systems with Variable+ notation (×, ², √, etc.)
"""

import math
import re
from typing import Any, Optional

from .errors import InvalidExpressionError, EvaluationError
from .core import tokenize, translate, evaluate


# Pattern to detect the variable being solved for
_VAR_PATTERN = re.compile(r'[a-zA-Z_\u0391-\u03C9]+')


def _extract_solve_variable(expression: str, var: Optional[str] = None) -> str:
    """
    Determine which variable to solve for.

    If var is provided, use it. Otherwise, auto-detect single unknown.
    """
    if var:
        return var

    # Find all identifiers that aren't known functions/constants
    known = {
        "sin", "cos", "tan", "asin", "acos", "atan",
        "arcsin", "arccos", "arctan",
        "sinh", "cosh", "tanh",
        "sec", "csc", "cot",
        "log", "ln", "lg", "exp",
        "abs", "floor", "ceil", "round", "sqrt",
        "deg", "rad", "sign",
        "pi", "tau", "inf", "e",
    }

    candidates: set[str] = set()
    for match in _VAR_PATTERN.finditer(expression):
        name = match.group()
        if name not in known:
            candidates.add(name)

    if len(candidates) == 0:
        raise InvalidExpressionError(
            "No variable found to solve for", expression
        )
    if len(candidates) > 1:
        raise InvalidExpressionError(
            f"Multiple variables found: {', '.join(sorted(candidates))}. "
            f"Specify which to solve: solve(expr, '{sorted(candidates)[0]}')",
            expression,
        )

    return candidates.pop()


def _preprocess_expression(expression: str) -> str:
    """Normalize expression for solving."""
    # Replace unicode operators with ASCII for easier regex
    expr = expression
    expr = expr.replace("×", "*").replace("÷", "/").replace("−", "-")

    # Replace superscript powers
    superscripts = {"²": "**2", "³": "**3", "⁴": "**4", "⁵": "**5",
                    "⁶": "**6", "⁷": "**7", "⁸": "**8", "⁹": "**9"}
    for sup, rep in superscripts.items():
        expr = expr.replace(sup, rep)

    # Replace π with pi placeholder
    expr = expr.replace("π", "3.141592653589793")

    return expr


def _identify_equation_type(
    expression: str, var: str
) -> str:
    """Identify if equation is linear or quadratic."""
    if f"{var}**2" in expression or f"{var}²" in expression:
        return "quadratic"
    return "linear"


def _solve_linear(expression: str, var: str) -> float:
    """
    Solve linear equation: ax + b = c.

    Strategy: evaluate LHS - RHS at var=0 and var=1
    to find coefficients, then solve.
    """
    # Split on =
    if "=" not in expression:
        raise InvalidExpressionError(
            "Equation must contain '='", expression
        )

    parts = expression.split("=", 1)
    lhs_raw, rhs_raw = parts[0].strip(), parts[1].strip()

    # Translate both sides through Variable+ pipeline
    lhs_tokens = tokenize(lhs_raw)
    lhs_expr, _ = translate(lhs_tokens)

    rhs_tokens = tokenize(rhs_raw)
    rhs_expr, _ = translate(rhs_tokens)

    # f(var) = LHS - RHS = 0
    combined = f"({lhs_expr}) - ({rhs_expr})"

    # Evaluate at two points to find a*x + b = 0
    try:
        f0 = evaluate(combined, {var: 0})
        f1 = evaluate(combined, {var: 1})
    except Exception as e:
        raise EvaluationError(f"Cannot solve: {e}", expression, e)

    # f(x) = a*x + b
    # f(0) = b
    # f(1) = a + b
    # a = f(1) - f(0)
    b = f0
    a = f1 - f0

    if a == 0:
        if b == 0:
            raise EvaluationError(
                "Equation is always true (infinite solutions)", expression
            )
        raise EvaluationError(
            "Equation has no solution", expression
        )

    result = -b / a

    # Return int if possible
    if result == int(result):
        return int(result)
    return result


def _solve_quadratic(
    expression: str, var: str
) -> list[float | complex]:
    """
    Solve quadratic equation: ax² + bx + c = 0.

    Strategy: evaluate at 3 points to find a, b, c coefficients.
    """
    if "=" not in expression:
        raise InvalidExpressionError(
            "Equation must contain '='", expression
        )

    parts = expression.split("=", 1)
    lhs_raw, rhs_raw = parts[0].strip(), parts[1].strip()

    lhs_tokens = tokenize(lhs_raw)
    lhs_expr, _ = translate(lhs_tokens)

    rhs_tokens = tokenize(rhs_raw)
    rhs_expr, _ = translate(rhs_tokens)

    combined = f"({lhs_expr}) - ({rhs_expr})"

    # Evaluate at 3 points to find ax² + bx + c
    try:
        f0 = evaluate(combined, {var: 0})
        f1 = evaluate(combined, {var: 1})
        f_neg1 = evaluate(combined, {var: -1})
    except Exception as e:
        raise EvaluationError(f"Cannot solve: {e}", expression, e)

    # f(x) = ax² + bx + c
    # f(0) = c
    # f(1) = a + b + c
    # f(-1) = a - b + c
    c = f0
    a = (f1 + f_neg1 - 2 * c) / 2
    b = f1 - a - c

    if a == 0:
        # Actually linear
        if b == 0:
            if c == 0:
                raise EvaluationError(
                    "Equation is always true (infinite solutions)", expression
                )
            raise EvaluationError("Equation has no solution", expression)
        result = -c / b
        if result == int(result):
            return [int(result)]
        return [result]

    discriminant = b**2 - 4 * a * c

    if discriminant > 0:
        sqrt_d = math.sqrt(discriminant)
        x1 = (-b + sqrt_d) / (2 * a)
        x2 = (-b - sqrt_d) / (2 * a)
        results = []
        for x in [x1, x2]:
            results.append(int(x) if x == int(x) else round(x, 10))
        return sorted(results, reverse=True)
    elif discriminant == 0:
        x = -b / (2 * a)
        x = int(x) if x == int(x) else round(x, 10)
        return [x]
    else:
        # Complex roots
        real = -b / (2 * a)
        imag = math.sqrt(-discriminant) / (2 * a)
        return [complex(round(real, 10), round(imag, 10)),
                complex(round(real, 10), round(-imag, 10))]


def solve(
    expression: str,
    var: Optional[str] = None,
    **constants: Any,
) -> float | int | list[float | int | complex]:
    """
    Solve an equation for a variable.

    Args:
        expression: Equation string with '=' sign.
                   Supports Variable+ notation (×, ², √, etc.)
        var: Variable to solve for. Auto-detected if omitted.
        **constants: Known constant values to substitute.

    Returns:
        - Single value for linear equations.
        - List of values for quadratic equations.

    Raises:
        InvalidExpressionError: If equation format is invalid.
        EvaluationError: If equation cannot be solved.

    Examples:
        >>> solve("2x + 3 = 7")
        2

        >>> solve("x² + 2x - 3 = 0")
        [1, -3]

        >>> solve("x² − 5x + 6 = 0")
        [3, 2]

        >>> solve("a × x + b = c", "x", a=2, b=3, c=7)
        2
    """
    # Detect variable
    target = _extract_solve_variable(expression, var)

    # If constants provided, substitute them into the expression
    if constants:
        for name, value in constants.items():
            # Replace variable with its value in the expression
            expression = re.sub(
                rf'\b{re.escape(name)}\b', str(value), expression
            )

    # Determine equation type
    eq_type = _identify_equation_type(expression, target)

    if eq_type == "quadratic":
        return _solve_quadratic(expression, target)
    else:
        return _solve_linear(expression, target)
