"""
Variable+ Translator

Converts token stream to valid Python expression string.
"""

from typing import Optional
from .tokenizer import Token, TokenType
from ..errors import InvalidExpressionError


class Translator:
    """
    Translates Variable+ tokens into Python expression strings.
    
    Handles:
    - Implicit multiplication (2π → 2*math.pi)
    - Function application (√x → math.sqrt(x))
    - Power notation (r² → r**2)
    - Assignment expressions (F = m × a → dict format)
    """
    
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.position = 0
        self.result: list[str] = []
        self.assignment_var: Optional[str] = None
    
    def translate(self) -> tuple[str, Optional[str]]:
        """
        Convert tokens to Python expression.
        
        Returns:
            Tuple of (expression_string, assignment_variable or None)
        """
        self._check_assignment()
        self._process_tokens()
        return "".join(self.result), self.assignment_var
    
    def _check_assignment(self) -> None:
        """Check if this is an assignment expression (F = ...)."""
        if len(self.tokens) >= 3:
            if (self.tokens[0].type == TokenType.IDENTIFIER and 
                self.tokens[1].type == TokenType.EQUALS):
                self.assignment_var = self.tokens[0].value
                self.position = 2  # Skip past "X ="
    
    def _current(self) -> Token:
        """Get current token."""
        return self.tokens[self.position]
    
    def _peek(self, offset: int = 1) -> Optional[Token]:
        """Peek at upcoming token."""
        pos = self.position + offset
        if pos < len(self.tokens):
            return self.tokens[pos]
        return None
    
    def _prev(self) -> Optional[Token]:
        """Get previous token."""
        if self.position > 0:
            return self.tokens[self.position - 1]
        return None
    
    def _advance(self) -> Token:
        """Advance to next token and return current."""
        token = self._current()
        self.position += 1
        return token
    
    def _needs_multiplication(self, prev_token: Optional[Token], curr_token: Token) -> bool:
        """Check if implicit multiplication is needed between tokens."""
        if prev_token is None:
            return False
        
        # Cases that need implicit multiplication:
        # 2π, 2r, r·θ (all implicit)
        # )( → )*( 
        # 2( → 2*(
        # )2 → )*2
        # )r → )*r
        
        prev_type = prev_token.type
        curr_type = curr_token.type
        
        # After number or identifier or right paren or constant or fraction
        if prev_type in (TokenType.NUMBER, TokenType.IDENTIFIER, 
                         TokenType.RPAREN, TokenType.CONSTANT, TokenType.FRACTION):
            # Before number, identifier, left paren, constant, function, or fraction
            if curr_type in (TokenType.NUMBER, TokenType.IDENTIFIER, 
                            TokenType.LPAREN, TokenType.CONSTANT, 
                            TokenType.FUNCTION, TokenType.FRACTION):
                return True
        
        # After power, before identifier/number/constant/fraction
        if prev_type == TokenType.POWER:
            if curr_type in (TokenType.IDENTIFIER, TokenType.CONSTANT, TokenType.FRACTION):
                return True
        
        return False
    
    def _process_tokens(self) -> None:
        """Process all tokens and build result."""
        prev_token: Optional[Token] = None
        abs_depth = 0  # Track nested absolute value bars
        
        while self.position < len(self.tokens):
            token = self._current()
            
            if token.type == TokenType.EOF:
                break
            
            # Check for implicit multiplication
            if self._needs_multiplication(prev_token, token):
                self.result.append(" * ")
            
            # Process by token type
            if token.type == TokenType.FUNCTION:
                self._process_function()
            elif token.type == TokenType.POWER:
                self._process_power()
            elif token.type == TokenType.SUBSCRIPT:
                self._process_subscript()
            elif token.type == TokenType.FACTORIAL:
                self._process_factorial()
            elif token.type == TokenType.PERCENT:
                self._process_percent()
            elif token.type == TokenType.ABS_BAR:
                # Toggle between abs( and )
                if abs_depth % 2 == 0:
                    self.result.append("abs(")
                else:
                    self.result.append(")")
                abs_depth += 1
                self._advance()
            elif token.type in (TokenType.NUMBER, TokenType.IDENTIFIER, 
                               TokenType.CONSTANT, TokenType.OPERATOR,
                               TokenType.LPAREN, TokenType.RPAREN,
                               TokenType.LBRACKET, TokenType.RBRACKET,
                               TokenType.COMMA, TokenType.FRACTION):
                self.result.append(token.value)
                self._advance()
            else:
                self._advance()
            
            prev_token = token
    
    def _process_function(self) -> None:
        """Process function token with its argument."""
        token = self._advance()
        func_name = token.value
        
        # Check what follows the function
        next_token = self._current() if self.position < len(self.tokens) else None
        
        if next_token and next_token.type == TokenType.LPAREN:
            # Function with explicit parentheses: sqrt(x)
            self.result.append(f"{func_name}(")
            self._advance()  # consume (
            
            # Process until matching )
            paren_depth = 1
            while self.position < len(self.tokens) and paren_depth > 0:
                curr = self._current()
                if curr.type == TokenType.LPAREN:
                    paren_depth += 1
                elif curr.type == TokenType.RPAREN:
                    paren_depth -= 1
                
                if paren_depth > 0:
                    # Check for implicit multiplication inside parens
                    prev = self._prev()
                    if self._needs_multiplication(prev, curr):
                        self.result.append(" * ")
                    
                    if curr.type == TokenType.FUNCTION:
                        self._process_function()
                    elif curr.type == TokenType.POWER:
                        self._process_power()
                    else:
                        self.result.append(curr.value)
                        self._advance()
                else:
                    self.result.append(")")
                    self._advance()
        
        elif next_token and next_token.type in (TokenType.NUMBER, TokenType.IDENTIFIER, TokenType.CONSTANT):
            # Function with immediate argument: √x, √π
            self.result.append(f"{func_name}(")
            
            # Collect the argument (might have powers)
            self.result.append(next_token.value)
            self._advance()
            
            # Check for power after the argument
            if self.position < len(self.tokens) and self._current().type == TokenType.POWER:
                power_token = self._advance()
                self.result.append(power_token.value)
            
            self.result.append(")")
        
        else:
            # Just the function name (rare case)
            self.result.append(func_name)
    
    def _process_power(self) -> None:
        """Process power token."""
        token = self._advance()
        self.result.append(token.value)
    
    def _process_subscript(self) -> None:
        """Process subscript token."""
        token = self._advance()
        self.result.append(token.value)
    
    def _process_factorial(self) -> None:
        """Process factorial token (n! → math.factorial(n))."""
        self._advance()  # consume !
        # We need to wrap the previous value in factorial()
        # Find the last complete value in result
        if self.result:
            last_val = self.result.pop()
            # Remove trailing spaces/operators
            while self.result and self.result[-1].strip() in ('', '*', '('):
                if self.result[-1] == '(':
                    break
                self.result.pop()
            self.result.append(f"math.factorial({last_val})")
    
    def _process_percent(self) -> None:
        """Process percent token (50% → 50/100)."""
        token = self._advance()
        self.result.append(token.value)  # appends "/100"


def translate(tokens: list[Token]) -> tuple[str, Optional[str]]:
    """
    Translate tokens to Python expression.
    
    Args:
        tokens: List of Token objects from tokenizer.
        
    Returns:
        Tuple of:
        - Python expression string
        - Assignment variable name (if expression is assignment like "F = m × a")
    
    Examples:
        >>> from variableplus.core.tokenizer import tokenize
        >>> tokens = tokenize("π × r²")
        >>> translate(tokens)
        ('math.pi * r**2', None)
        
        >>> tokens = tokenize("F = m × a")
        >>> translate(tokens)
        ('m * a', 'F')
    """
    return Translator(tokens).translate()
