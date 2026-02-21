"""
Variable+ - Symbolic Computation Layer for Python

Write mathematical expressions using scientific notation (π, √, ², ×),
and execute them as valid Python.

Examples:
    >>> from variableplus import calc
    >>> calc("π × r²", r=5)
    78.53981633974483
    
    >>> calc("√(a² + b²)", a=3, b=4)
    5.0
    
    >>> calc("F = m × a", m=10, a=9.8)
    {'F': 98.0}
"""

from typing import Any

from .core import tokenize, translate, evaluate
from .errors import (
    VariablePlusError,
    UnknownSymbolError,
    InvalidExpressionError,
    MissingVariableError,
    DomainMismatchError,
    SecurityError,
    EvaluationError,
)
from .domains import calc_math, calc_physics, calc_chem
from .advanced import (
    sigma, product,
    factorial, permutation, combination, binomial,
    dot, magnitude, normalize, cross, angle,
    mean, variance, std, median,
    gcd, lcm, is_prime, fibonacci,
)
from .solver import solve
from .latex import from_latex, calc_latex
from .units import convert, calc_units, list_units

__version__ = "0.5.0"
__author__ = "Variable+ Team"

__all__ = [
    # Main API
    "calc",
    "calc_math",
    "calc_physics",
    "calc_chem",
    "show_translation",
    
    # v0.5 features
    "solve",
    "from_latex", "calc_latex",
    "convert", "calc_units", "list_units",
    
    # Low-level API
    "tokenize",
    "translate",
    "evaluate",
    
    # Advanced math
    "sigma", "product",
    "factorial", "permutation", "combination", "binomial",
    "dot", "magnitude", "normalize", "cross", "angle",
    "mean", "variance", "std", "median",
    "gcd", "lcm", "is_prime", "fibonacci",
    
    # Errors
    "VariablePlusError",
    "UnknownSymbolError",
    "InvalidExpressionError",
    "MissingVariableError",
    "DomainMismatchError",
    "SecurityError",
    "EvaluationError",
]


def calc(expression: str, **variables: Any) -> float | int | dict[str, float | int]:
    """
    Calculate a scientific expression.
    
    The main entry point for Variable+. Parses scientific notation
    and evaluates the expression with provided variables.
    
    Args:
        expression: Scientific expression string using Unicode symbols.
                   Examples: "π × r²", "√(a² + b²)", "F = m × a"
        **variables: Variable values to substitute.
                    Example: r=5, a=3, b=4
    
    Returns:
        - float or int: The calculation result for simple expressions.
        - dict: For assignment expressions like "F = m × a",
               returns {"F": result}.
    
    Raises:
        UnknownSymbolError: If expression contains unrecognized symbols.
        InvalidExpressionError: If expression structure is invalid.
        MissingVariableError: If required variables are not provided.
        EvaluationError: If calculation fails (e.g., division by zero).
    
    Supported Symbols:
        Constants: π, e, τ (tau), φ (phi)
        Operators: × (multiply), ÷ (divide), − (minus), ± (plus-minus)
        Powers: ², ³, ⁴, ⁵, ⁶, ⁷, ⁸, ⁹ (superscripts) or ^n
        Functions: √ (sqrt), ∛ (cube root), sin, cos, tan, log, ln
        Greek: α, β, γ, δ, θ, λ, μ, σ, ω (as variable names)
    
    Examples:
        Basic math:
        >>> calc("π × r²", r=5)
        78.53981633974483
        
        Pythagorean theorem:
        >>> calc("√(a² + b²)", a=3, b=4)
        5.0
        
        Physics formula:
        >>> calc("F = m × a", m=10, a=9.8)
        {'F': 98.0}
        
        Using caret notation:
        >>> calc("x^2 + 2x + 1", x=3)
        16
        
        Trigonometry:
        >>> import math
        >>> calc("sin(θ)", θ=math.pi/2)
        1.0
    """
    # Tokenize
    tokens = tokenize(expression)
    
    # Translate to Python expression
    python_expr, assignment_var = translate(tokens)
    
    # Evaluate
    result = evaluate(python_expr, variables)
    
    # Return dict for assignment expressions
    if assignment_var:
        return {assignment_var: result}
    
    return result


def show_translation(expression: str) -> str:
    """
    Show how an expression translates to Python (for debugging/learning).
    
    Args:
        expression: Scientific expression string.
        
    Returns:
        Python expression string.
    
    Examples:
        >>> show_translation("π × r²")
        'math.pi * r**2'
        
        >>> show_translation("√(a² + b²)")
        'math.sqrt(a**2 + b**2)'
    """
    tokens = tokenize(expression)
    python_expr, _ = translate(tokens)
    return python_expr
