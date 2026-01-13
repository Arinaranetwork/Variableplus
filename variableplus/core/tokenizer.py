"""
Variable+ Tokenizer

Breaks expression strings into meaningful tokens.
"""

from dataclasses import dataclass
from enum import Enum, auto
from typing import Optional
import re

from ..symbols import get_mapper
from ..errors import UnknownSymbolError, InvalidExpressionError


class TokenType(Enum):
    """Types of tokens in Variable+ expressions."""
    NUMBER = auto()
    FRACTION = auto()
    IDENTIFIER = auto()
    CONSTANT = auto()
    OPERATOR = auto()
    POWER = auto()
    SUBSCRIPT = auto()
    FUNCTION = auto()
    LPAREN = auto()
    RPAREN = auto()
    LBRACKET = auto()
    RBRACKET = auto()
    COMMA = auto()
    EQUALS = auto()
    ABS_BAR = auto()      # |x| absolute value
    FACTORIAL = auto()    # n!
    PERCENT = auto()      # 50%
    EOF = auto()


@dataclass
class Token:
    """A single token from expression parsing."""
    type: TokenType
    value: str
    position: int
    raw: str = ""  # Original character(s) before translation
    
    def __repr__(self) -> str:
        return f"Token({self.type.name}, '{self.value}', pos={self.position})"


class Tokenizer:
    """
    Tokenizes Variable+ expressions into a list of tokens.
    
    Handles:
    - Unicode symbols (π, √, ², ×, etc.)
    - Standard operators (+, -, *, /, ^)
    - Numbers (integers and floats)
    - Identifiers (variable names)
    - Grouping (parentheses, brackets)
    """
    
    # Patterns for different token types
    NUMBER_PATTERN = re.compile(r'\d+\.?\d*')
    IDENTIFIER_PATTERN = re.compile(r'[a-zA-Z_\u0391-\u03C9][a-zA-Z0-9_\u0391-\u03C9]*')
    
    def __init__(self, expression: str):
        self.expression = expression
        self.position = 0
        self.mapper = get_mapper()
        self.tokens: list[Token] = []
    
    def tokenize(self) -> list[Token]:
        """Convert expression to list of tokens."""
        while self.position < len(self.expression):
            self._skip_whitespace()
            if self.position >= len(self.expression):
                break
            
            char = self.expression[self.position]
            
            # Try each token type
            if self._try_number():
                continue
            if self._try_fraction():
                continue
            if self._try_factorial():
                continue
            if self._try_percent():
                continue
            if self._try_abs_bar():
                continue
            if self._try_power():
                continue
            if self._try_subscript():
                continue
            if self._try_operator():
                continue
            if self._try_function():
                continue
            if self._try_constant():
                continue
            if self._try_grouping():
                continue
            if self._try_equals():
                continue
            if self._try_comma():
                continue
            if self._try_identifier():
                continue
            
            # Unknown character
            raise UnknownSymbolError(char, self.expression, self.position)
        
        # Add EOF token
        self.tokens.append(Token(TokenType.EOF, "", self.position))
        return self.tokens
    
    def _skip_whitespace(self) -> None:
        """Skip whitespace characters."""
        while self.position < len(self.expression) and self.expression[self.position].isspace():
            self.position += 1
    
    def _try_number(self) -> bool:
        """Try to match a number."""
        match = self.NUMBER_PATTERN.match(self.expression, self.position)
        if match:
            value = match.group()
            self.tokens.append(Token(
                TokenType.NUMBER,
                value,
                self.position,
                value
            ))
            self.position = match.end()
            return True
        return False
    
    def _try_fraction(self) -> bool:
        """Try to match a Unicode fraction (½, ⅓, ¼, etc.)."""
        char = self.expression[self.position]
        if self.mapper.is_fraction(char):
            python_frac = self.mapper.get_fraction(char)
            self.tokens.append(Token(
                TokenType.FRACTION,
                python_frac,
                self.position,
                char
            ))
            self.position += 1
            return True
        return False
    
    def _try_factorial(self) -> bool:
        """Try to match factorial (!)."""
        char = self.expression[self.position]
        if char == '!':
            self.tokens.append(Token(
                TokenType.FACTORIAL,
                "!",
                self.position,
                char
            ))
            self.position += 1
            return True
        return False
    
    def _try_percent(self) -> bool:
        """Try to match percent sign (%)."""
        char = self.expression[self.position]
        if char == '%':
            self.tokens.append(Token(
                TokenType.PERCENT,
                "/100",
                self.position,
                char
            ))
            self.position += 1
            return True
        return False
    
    def _try_abs_bar(self) -> bool:
        """Try to match absolute value bar (|)."""
        char = self.expression[self.position]
        if char == '|':
            self.tokens.append(Token(
                TokenType.ABS_BAR,
                "|",
                self.position,
                char
            ))
            self.position += 1
            return True
        return False
    
    def _try_power(self) -> bool:
        """Try to match superscript power (², ³, etc.) or caret (^)."""
        char = self.expression[self.position]
        
        # Check for Unicode superscripts
        if self.mapper.is_power(char):
            python_power = self.mapper.get_power(char)
            self.tokens.append(Token(
                TokenType.POWER,
                python_power,
                self.position,
                char
            ))
            self.position += 1
            return True
        
        # Check for caret notation (^)
        if char == '^':
            # Look ahead for the exponent
            self.position += 1
            self._skip_whitespace()
            
            if self.position >= len(self.expression):
                raise InvalidExpressionError("Expected exponent after '^'", self.expression, self.position - 1)
            
            # Handle parenthesized exponent
            if self.expression[self.position] == '(':
                # Will be handled by normal parsing - just add ** operator
                self.tokens.append(Token(TokenType.POWER, "**", self.position - 1, "^"))
                return True
            
            # Handle simple number or identifier exponent
            match = self.NUMBER_PATTERN.match(self.expression, self.position)
            if match:
                exp = match.group()
                self.tokens.append(Token(TokenType.POWER, f"**{exp}", self.position - 1, f"^{exp}"))
                self.position = match.end()
                return True
            
            # Single character exponent (like n in x^n)
            id_match = self.IDENTIFIER_PATTERN.match(self.expression, self.position)
            if id_match:
                exp = id_match.group()
                self.tokens.append(Token(TokenType.POWER, f"**{exp}", self.position - 1, f"^{exp}"))
                self.position = id_match.end()
                return True
            
            raise InvalidExpressionError("Invalid exponent after '^'", self.expression, self.position)
        
        return False
    
    def _try_subscript(self) -> bool:
        """Try to match subscript (₀, ₁, etc.)."""
        char = self.expression[self.position]
        if self.mapper.is_subscript(char):
            python_sub = self.mapper.get_subscript(char)
            self.tokens.append(Token(
                TokenType.SUBSCRIPT,
                python_sub,
                self.position,
                char
            ))
            self.position += 1
            return True
        return False
    
    def _try_operator(self) -> bool:
        """Try to match an operator."""
        char = self.expression[self.position]
        
        # Check Unicode operators first
        if self.mapper.is_operator(char):
            python_op = self.mapper.get_operator(char)
            self.tokens.append(Token(
                TokenType.OPERATOR,
                python_op,
                self.position,
                char
            ))
            self.position += 1
            return True
        
        # Standard operators
        if char in "+-*/%":
            self.tokens.append(Token(
                TokenType.OPERATOR,
                char,
                self.position,
                char
            ))
            self.position += 1
            return True
        
        return False
    
    def _try_function(self) -> bool:
        """Try to match a function (√, sin, cos, etc.)."""
        char = self.expression[self.position]
        
        # Unicode functions (√, ∛, ∜)
        if self.mapper.is_function(char):
            func_info = self.mapper.get_function(char)
            self.tokens.append(Token(
                TokenType.FUNCTION,
                func_info["name"],
                self.position,
                char
            ))
            self.position += 1
            return True
        
        # Named functions (sin, cos, log, ln, etc.)
        func_names = [
            "sin", "cos", "tan", "sec", "csc", "cot",
            "asin", "acos", "atan", "arcsin", "arccos", "arctan",
            "sinh", "cosh", "tanh",
            "log", "ln", "lg", "exp",
            "abs", "floor", "ceil", "round",
            "sqrt", "deg", "rad"
        ]
        for func_name in func_names:
            if self.expression[self.position:].startswith(func_name):
                # Make sure it's not part of a larger identifier
                end_pos = self.position + len(func_name)
                if end_pos < len(self.expression) and self.expression[end_pos].isalnum():
                    continue
                
                func_info = self.mapper.get_function(func_name)
                if func_info:
                    self.tokens.append(Token(
                        TokenType.FUNCTION,
                        func_info["name"],
                        self.position,
                        func_name
                    ))
                else:
                    # Fallback for sqrt
                    self.tokens.append(Token(
                        TokenType.FUNCTION,
                        f"math.{func_name}" if func_name != "abs" else "abs",
                        self.position,
                        func_name
                    ))
                self.position = end_pos
                return True
        
        return False
    
    def _try_constant(self) -> bool:
        """Try to match a constant (π, e, etc.)."""
        char = self.expression[self.position]
        
        if self.mapper.is_constant(char):
            python_const = self.mapper.get_constant(char)
            self.tokens.append(Token(
                TokenType.CONSTANT,
                python_const,
                self.position,
                char
            ))
            self.position += 1
            return True
        
        # Multi-character constants (pi, tau)
        for const_name in ["pi", "tau"]:
            if self.expression[self.position:].lower().startswith(const_name):
                end_pos = self.position + len(const_name)
                if end_pos < len(self.expression) and self.expression[end_pos].isalnum():
                    continue
                
                python_const = self.mapper.get_constant(const_name)
                if python_const:
                    self.tokens.append(Token(
                        TokenType.CONSTANT,
                        python_const,
                        self.position,
                        const_name
                    ))
                    self.position = end_pos
                    return True
        
        return False
    
    def _try_grouping(self) -> bool:
        """Try to match grouping characters."""
        char = self.expression[self.position]
        
        if char == '(':
            self.tokens.append(Token(TokenType.LPAREN, "(", self.position, char))
            self.position += 1
            return True
        elif char == ')':
            self.tokens.append(Token(TokenType.RPAREN, ")", self.position, char))
            self.position += 1
            return True
        elif char == '[':
            self.tokens.append(Token(TokenType.LBRACKET, "[", self.position, char))
            self.position += 1
            return True
        elif char == ']':
            self.tokens.append(Token(TokenType.RBRACKET, "]", self.position, char))
            self.position += 1
            return True
        
        return False
    
    def _try_equals(self) -> bool:
        """Try to match equals sign."""
        char = self.expression[self.position]
        if char == '=':
            self.tokens.append(Token(TokenType.EQUALS, "=", self.position, char))
            self.position += 1
            return True
        return False
    
    def _try_comma(self) -> bool:
        """Try to match comma."""
        char = self.expression[self.position]
        if char == ',':
            self.tokens.append(Token(TokenType.COMMA, ",", self.position, char))
            self.position += 1
            return True
        return False
    
    def _try_identifier(self) -> bool:
        """Try to match an identifier (variable name)."""
        match = self.IDENTIFIER_PATTERN.match(self.expression, self.position)
        if match:
            value = match.group()
            self.tokens.append(Token(
                TokenType.IDENTIFIER,
                value,
                self.position,
                value
            ))
            self.position = match.end()
            return True
        return False


def tokenize(expression: str) -> list[Token]:
    """
    Tokenize a Variable+ expression.
    
    Args:
        expression: The expression string to tokenize.
        
    Returns:
        List of Token objects.
        
    Raises:
        UnknownSymbolError: If an unrecognized symbol is found.
        InvalidExpressionError: If expression structure is invalid.
    
    Examples:
        >>> tokenize("π × r²")
        [Token(CONSTANT, 'math.pi', 0), Token(OPERATOR, '*', 2), 
         Token(IDENTIFIER, 'r', 4), Token(POWER, '**2', 5), Token(EOF, '', 6)]
    """
    return Tokenizer(expression).tokenize()
