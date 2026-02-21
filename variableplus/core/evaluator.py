"""
Variable+ Evaluator

Safe execution of translated Python expressions.
"""

import ast
import math
from typing import Any, Optional

from ..errors import (
    MissingVariableError,
    SecurityError,
    EvaluationError,
    InvalidExpressionError
)


# Safe math wrapper functions for trig reciprocals and sign
def _sec(x: float) -> float:
    """Secant: 1/cos(x)."""
    return 1 / math.cos(x)


def _csc(x: float) -> float:
    """Cosecant: 1/sin(x)."""
    return 1 / math.sin(x)


def _cot(x: float) -> float:
    """Cotangent: 1/tan(x)."""
    return 1 / math.tan(x)


def _sign(x: float) -> int:
    """Sign function: returns -1, 0, or 1."""
    return (x > 0) - (x < 0)


def _cbrt(x: float) -> float:
    """Cube root."""
    return x ** (1/3) if x >= 0 else -((-x) ** (1/3))


def _fourthrt(x: float) -> float:
    """Fourth root."""
    return x ** (1/4)

# Whitelist of allowed names in evaluation
ALLOWED_NAMES: dict[str, Any] = {
    # Math module functions
    "math": math,
    "abs": abs,
    "round": round,
    "min": min,
    "max": max,
    "sum": sum,
    "pow": pow,
    
    # Trig reciprocals, sign, and nth roots
    "sec": _sec,
    "csc": _csc,
    "cot": _cot,
    "sign": _sign,
    "cbrt": _cbrt,
    "fourthrt": _fourthrt,
    
    # Euler's number (available as variable name 'e')
    "e": math.e,
    
    # Complex numbers
    "j": 1j,
    "i": 1j,
    
    # Boolean
    "True": True,
    "False": False,
}

# Dangerous attributes/methods that should never be accessed
FORBIDDEN_ATTRS = {
    "__class__", "__bases__", "__subclasses__", "__mro__",
    "__globals__", "__code__", "__builtins__", "__import__",
    "__getattribute__", "__setattr__", "__delattr__",
    "__dict__", "__module__", "__reduce__", "__reduce_ex__",
}


class SafeNodeVisitor(ast.NodeVisitor):
    """
    AST visitor that validates expression safety.
    
    Ensures no dangerous operations are present.
    """
    
    def __init__(self, allowed_names: set[str]):
        self.allowed_names = allowed_names
        self.errors: list[str] = []
    
    def visit_Call(self, node: ast.Call) -> None:
        """Check function calls are safe."""
        # Allow math.xxx calls
        if isinstance(node.func, ast.Attribute):
            if isinstance(node.func.value, ast.Name):
                if node.func.value.id == "math":
                    self.generic_visit(node)
                    return
        
        # Allow builtin safe functions
        if isinstance(node.func, ast.Name):
            if node.func.id in ("abs", "round", "min", "max", "sum", "pow",
                                "sec", "csc", "cot", "sign",
                                "cbrt", "fourthrt"):
                self.generic_visit(node)
                return
        
        self.generic_visit(node)
    
    def visit_Attribute(self, node: ast.Attribute) -> None:
        """Block dangerous attribute access."""
        if node.attr in FORBIDDEN_ATTRS:
            self.errors.append(f"Access to '{node.attr}' is not allowed")
        self.generic_visit(node)
    
    def visit_Import(self, node: ast.Import) -> None:
        """Block imports."""
        self.errors.append("Import statements are not allowed")
    
    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        """Block from imports."""
        self.errors.append("Import statements are not allowed")
    
    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        """Block function definitions."""
        self.errors.append("Function definitions are not allowed")
    
    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        """Block async function definitions."""
        self.errors.append("Async function definitions are not allowed")
    
    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        """Block class definitions."""
        self.errors.append("Class definitions are not allowed")
    
    def visit_Exec(self, node: Any) -> None:
        """Block exec (Python 2 compat)."""
        self.errors.append("Exec statements are not allowed")
    
    def visit_Lambda(self, node: ast.Lambda) -> None:
        """Block lambda expressions."""
        self.errors.append("Lambda expressions are not allowed")
    
    def visit_Comprehension(self, node: Any) -> None:
        """Allow simple comprehensions but visit them."""
        self.generic_visit(node)


def _find_undefined_names(expression: str, variables: dict[str, Any]) -> list[str]:
    """Find variable names in expression that aren't defined."""
    try:
        tree = ast.parse(expression, mode='eval')
    except SyntaxError:
        return []
    
    all_names = set()
    allowed = set(ALLOWED_NAMES.keys()) | set(variables.keys())
    
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            if node.id not in allowed:
                # Check if it's a math attribute access parent
                all_names.add(node.id)
    
    return list(all_names)


def _validate_expression(expression: str, variables: dict[str, Any]) -> None:
    """
    Validate expression for safety and correctness.
    
    Raises:
        InvalidExpressionError: If expression syntax is invalid.
        SecurityError: If expression contains dangerous operations.
        MissingVariableError: If required variables are not provided.
    """
    # Parse expression
    try:
        tree = ast.parse(expression, mode='eval')
    except SyntaxError as e:
        raise InvalidExpressionError(
            f"Syntax error: {e.msg}",
            expression,
            e.offset
        )
    
    # Check for security issues
    allowed_names = set(ALLOWED_NAMES.keys()) | set(variables.keys())
    visitor = SafeNodeVisitor(allowed_names)
    visitor.visit(tree)
    
    if visitor.errors:
        raise SecurityError(visitor.errors[0], expression)
    
    # Check for undefined variables
    undefined = _find_undefined_names(expression, variables)
    if undefined:
        raise MissingVariableError(
            undefined[0],
            expression,
            list(variables.keys())
        )


def evaluate(expression: str, variables: Optional[dict[str, Any]] = None) -> float | int:
    """
    Safely evaluate a Python expression.
    
    Args:
        expression: Python expression string (from translator).
        variables: Dictionary of variable names to values.
        
    Returns:
        Result of evaluation (typically float or int).
        
    Raises:
        InvalidExpressionError: If expression syntax is invalid.
        SecurityError: If expression contains dangerous operations.
        MissingVariableError: If required variables are not provided.
        EvaluationError: If evaluation fails for other reasons.
    
    Examples:
        >>> evaluate("math.pi * r**2", {"r": 5})
        78.53981633974483
        
        >>> evaluate("math.sqrt(a**2 + b**2)", {"a": 3, "b": 4})
        5.0
    """
    if variables is None:
        variables = {}
    
    # Validate before executing
    _validate_expression(expression, variables)
    
    # Build safe namespace
    namespace = {**ALLOWED_NAMES, **variables}
    
    # Compile and execute
    try:
        code = compile(expression, "<variableplus>", "eval")
        result = eval(code, {"__builtins__": {}}, namespace)
        return result
    except ZeroDivisionError:
        raise EvaluationError("Division by zero", expression)
    except OverflowError:
        raise EvaluationError("Numeric overflow - result too large", expression)
    except ValueError as e:
        raise EvaluationError(str(e), expression, e)
    except Exception as e:
        raise EvaluationError(f"Unexpected error: {e}", expression, e)
