"""
Variable+ LaTeX Input Preprocessor

Converts LaTeX mathematical notation to Variable+ expressions,
enabling direct computation from LaTeX strings.

Supports:
- \\frac{a}{b} → (a) ÷ (b)
- \\sqrt{x}, \\sqrt[3]{x} → √(x), ∛(x)
- \\pi, \\tau, \\phi → π, τ, φ
- Greek letters: \\alpha, \\theta, etc.
- x^{2n+1} → x^(2n+1)
- \\cdot, \\times, \\div → ×, ÷
- \\left( \\right) → ()
- \\sin, \\cos, etc. → sin, cos
"""

import re
from typing import Any, Optional

from .core import tokenize, translate, evaluate
from .errors import InvalidExpressionError


# LaTeX command → Variable+ symbol mappings
_LATEX_CONSTANTS: dict[str, str] = {
    r"\pi": "π",
    r"\tau": "τ",
    r"\phi": "φ",
    r"\varphi": "φ",
    r"\infty": "∞",
    r"\inf": "∞",
}

_LATEX_GREEK: dict[str, str] = {
    r"\alpha": "α",
    r"\beta": "β",
    r"\gamma": "γ",
    r"\delta": "δ",
    r"\epsilon": "ε",
    r"\varepsilon": "ε",
    r"\zeta": "ζ",
    r"\eta": "η",
    r"\theta": "θ",
    r"\vartheta": "ϑ",
    r"\iota": "ι",
    r"\kappa": "κ",
    r"\lambda": "λ",
    r"\mu": "μ",
    r"\nu": "ν",
    r"\xi": "ξ",
    r"\rho": "ρ",
    r"\sigma": "σ",
    r"\upsilon": "υ",
    r"\chi": "χ",
    r"\psi": "ψ",
    r"\omega": "ω",
    # Uppercase
    r"\Gamma": "Γ",
    r"\Delta": "Δ",
    r"\Theta": "Θ",
    r"\Lambda": "Λ",
    r"\Xi": "Ξ",
    r"\Pi": "Π",
    r"\Sigma": "Σ",
    r"\Phi": "Φ",
    r"\Psi": "Ψ",
    r"\Omega": "Ω",
}

_LATEX_OPERATORS: dict[str, str] = {
    r"\times": "×",
    r"\cdot": "×",
    r"\div": "÷",
    r"\pm": "±",
    r"\neq": "≠",
    r"\leq": "≤",
    r"\geq": "≥",
    r"\le": "≤",
    r"\ge": "≥",
}

_LATEX_FUNCTIONS: dict[str, str] = {
    r"\sin": "sin",
    r"\cos": "cos",
    r"\tan": "tan",
    r"\sec": "sec",
    r"\csc": "csc",
    r"\cot": "cot",
    r"\arcsin": "asin",
    r"\arccos": "acos",
    r"\arctan": "atan",
    r"\sinh": "sinh",
    r"\cosh": "cosh",
    r"\tanh": "tanh",
    r"\log": "log",
    r"\ln": "ln",
    r"\exp": "exp",
    r"\abs": "abs",
}


def _find_brace_content(text: str, start: int) -> tuple[str, int]:
    """
    Extract content between matching braces starting at position start.

    Args:
        text: The full string.
        start: Position of the opening '{'.

    Returns:
        Tuple of (content_between_braces, position_after_closing_brace).
    """
    if start >= len(text) or text[start] != "{":
        return "", start

    depth = 0
    i = start
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1:i], i + 1
        i += 1

    raise InvalidExpressionError(
        f"Unmatched '{{' at position {start}", text
    )


def from_latex(latex: str) -> str:
    """
    Convert LaTeX math notation to Variable+ expression.

    Args:
        latex: LaTeX math string (without $ delimiters).

    Returns:
        Variable+ compatible expression string.

    Examples:
        >>> from_latex(r"\\frac{a+b}{c-d}")
        '(a+b) ÷ (c-d)'

        >>> from_latex(r"\\sqrt{x^2 + y^2}")
        '√(x^2 + y^2)'

        >>> from_latex(r"\\pi r^2")
        'π r^2'

        >>> from_latex(r"x^{2n+1}")
        'x^(2n+1)'
    """
    result = latex.strip()

    # Strip $ delimiters if present
    if result.startswith("$$") and result.endswith("$$"):
        result = result[2:-2].strip()
    elif result.startswith("$") and result.endswith("$"):
        result = result[1:-1].strip()

    # Remove \left and \right (just keep the delimiters)
    result = re.sub(r"\\left\s*([(\[|])", r"\1", result)
    result = re.sub(r"\\right\s*([)\]|])", r"\1", result)

    # Process \frac{num}{den} → (num) ÷ (den)
    result = _process_fractions(result)

    # Process \sqrt[n]{x} → nth root
    result = _process_roots(result)

    # Process x^{expr} → x^(expr)
    result = _process_powers(result)

    # Replace LaTeX functions (must come before greek/constants
    # to handle e.g. \sin before \sigma)
    for latex_cmd, vplus in sorted(
        _LATEX_FUNCTIONS.items(), key=lambda x: -len(x[0])
    ):
        # Replace function command, keeping what follows
        result = result.replace(latex_cmd, vplus)

    # Replace constants
    for latex_cmd, vplus in sorted(
        _LATEX_CONSTANTS.items(), key=lambda x: -len(x[0])
    ):
        result = result.replace(latex_cmd, vplus)

    # Replace Greek letters
    for latex_cmd, vplus in sorted(
        _LATEX_GREEK.items(), key=lambda x: -len(x[0])
    ):
        result = result.replace(latex_cmd, vplus)

    # Replace operators
    for latex_cmd, vplus in sorted(
        _LATEX_OPERATORS.items(), key=lambda x: -len(x[0])
    ):
        result = result.replace(latex_cmd, vplus)

    # Clean up extra whitespace
    result = re.sub(r"\s+", " ", result).strip()

    # Remove remaining backslashes from unknown commands
    result = re.sub(r"\\([a-zA-Z]+)", r"\1", result)

    return result


def _process_fractions(text: str) -> str:
    """Convert \\frac{num}{den} to (num) ÷ (den)."""
    result = text
    safety = 0

    while r"\frac" in result and safety < 50:
        safety += 1
        idx = result.index(r"\frac")
        after_frac = idx + 5

        # Skip optional whitespace
        while after_frac < len(result) and result[after_frac] == " ":
            after_frac += 1

        if after_frac >= len(result) or result[after_frac] != "{":
            break

        # Extract numerator
        num, pos = _find_brace_content(result, after_frac)
        # Skip whitespace
        while pos < len(result) and result[pos] == " ":
            pos += 1

        if pos >= len(result) or result[pos] != "{":
            break

        # Extract denominator
        den, end_pos = _find_brace_content(result, pos)

        # Recursively process inner fractions
        num = _process_fractions(num)
        den = _process_fractions(den)

        # Build replacement
        replacement = f"({num}) ÷ ({den})"
        result = result[:idx] + replacement + result[end_pos:]

    return result


def _process_roots(text: str) -> str:
    """Convert \\sqrt{x} and \\sqrt[n]{x} to root notation."""
    result = text
    safety = 0

    while r"\sqrt" in result and safety < 50:
        safety += 1
        idx = result.index(r"\sqrt")
        after_sqrt = idx + 5

        # Check for optional [n] for nth root
        root_n = None
        if after_sqrt < len(result) and result[after_sqrt] == "[":
            bracket_end = result.index("]", after_sqrt)
            root_n = result[after_sqrt + 1:bracket_end].strip()
            after_sqrt = bracket_end + 1

        # Skip whitespace
        while after_sqrt < len(result) and result[after_sqrt] == " ":
            after_sqrt += 1

        if after_sqrt >= len(result) or result[after_sqrt] != "{":
            break

        # Extract content
        content, end_pos = _find_brace_content(result, after_sqrt)

        # Build replacement
        if root_n == "3":
            replacement = f"∛({content})"
        elif root_n == "4":
            replacement = f"∜({content})"
        elif root_n is not None:
            # General nth root: x^(1/n)
            replacement = f"({content})^(1/{root_n})"
        else:
            replacement = f"√({content})"

        result = result[:idx] + replacement + result[end_pos:]

    return result


def _process_powers(text: str) -> str:
    """Convert x^{expr} to x^(expr) for multi-char exponents."""
    result = text

    # Find all ^{ patterns
    i = 0
    while i < len(result):
        if result[i] == "^" and i + 1 < len(result) and result[i + 1] == "{":
            content, end_pos = _find_brace_content(result, i + 1)
            result = result[:i] + f"^({content})" + result[end_pos:]
            i += len(f"^({content})")
        else:
            i += 1

    return result


def calc_latex(latex: str, **variables: Any) -> float | int | dict[str, float | int]:
    """
    Calculate a LaTeX math expression.

    Converts LaTeX to Variable+ notation, then evaluates.

    Args:
        latex: LaTeX math expression string.
        **variables: Variable values to substitute.

    Returns:
        Calculation result.

    Examples:
        >>> calc_latex(r"\\pi r^2", r=5)
        78.53981633974483

        >>> calc_latex(r"\\frac{a+b}{c-d}", a=10, b=20, c=8, d=3)
        6.0

        >>> calc_latex(r"\\sqrt{a^2 + b^2}", a=3, b=4)
        5.0
    """
    # Convert LaTeX to Variable+ expression
    expression = from_latex(latex)

    # Tokenize → Translate → Evaluate (standard pipeline)
    tokens = tokenize(expression)
    python_expr, assignment_var = translate(tokens)
    result = evaluate(python_expr, variables)

    if assignment_var:
        return {assignment_var: result}

    return result
