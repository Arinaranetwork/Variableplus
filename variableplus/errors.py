"""
Variable+ Custom Exceptions

User-friendly error messages for symbolic expression processing.
"""

from typing import Optional


class VariablePlusError(Exception):
    """Base exception for all Variable+ errors."""
    
    def __init__(self, message: str, expression: Optional[str] = None, position: Optional[int] = None):
        self.expression = expression
        self.position = position
        self.message = message
        super().__init__(self._format_message())
    
    def _format_message(self) -> str:
        """Format error message with context."""
        msg = self.message
        if self.expression:
            msg += f"\n  Expression: {self.expression}"
            if self.position is not None:
                pointer = " " * (14 + self.position) + "^"
                msg += f"\n{pointer}"
        return msg


class UnknownSymbolError(VariablePlusError):
    """Raised when an unrecognized symbol is encountered."""
    
    def __init__(self, symbol: str, expression: Optional[str] = None, position: Optional[int] = None):
        self.symbol = symbol
        message = f"Unknown symbol '{symbol}'. This symbol is not recognized by Variable+."
        super().__init__(message, expression, position)


class InvalidExpressionError(VariablePlusError):
    """Raised when expression structure is invalid."""
    
    def __init__(self, reason: str, expression: Optional[str] = None, position: Optional[int] = None):
        message = f"Invalid expression: {reason}"
        super().__init__(message, expression, position)


class MissingVariableError(VariablePlusError):
    """Raised when a required variable is not provided."""
    
    def __init__(self, variable: str, expression: Optional[str] = None, available: Optional[list[str]] = None):
        self.variable = variable
        self.available = available or []
        
        message = f"Missing variable '{variable}'."
        if self.available:
            message += f" Available variables: {', '.join(self.available)}"
        message += f"\n  Hint: Pass {variable}=<value> to calc()"
        
        super().__init__(message, expression)


class DomainMismatchError(VariablePlusError):
    """Raised when expression doesn't match expected domain."""
    
    def __init__(self, expected_domain: str, found_symbols: list[str], expression: Optional[str] = None):
        self.expected_domain = expected_domain
        self.found_symbols = found_symbols
        
        message = f"Domain mismatch: Expected {expected_domain}, but found symbols: {', '.join(found_symbols)}"
        super().__init__(message, expression)


class SecurityError(VariablePlusError):
    """Raised when potentially unsafe operations are detected."""
    
    def __init__(self, reason: str, expression: Optional[str] = None):
        message = f"Security violation: {reason}"
        super().__init__(message, expression)


class EvaluationError(VariablePlusError):
    """Raised when expression evaluation fails."""
    
    def __init__(self, reason: str, expression: Optional[str] = None, original_error: Optional[Exception] = None):
        self.original_error = original_error
        message = f"Evaluation failed: {reason}"
        if original_error:
            message += f"\n  Caused by: {type(original_error).__name__}: {original_error}"
        super().__init__(message, expression)
