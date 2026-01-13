"""
Tests for Variable+ Tokenizer
"""

import pytest
from variableplus.core.tokenizer import tokenize, Token, TokenType
from variableplus.errors import UnknownSymbolError


class TestBasicTokenization:
    """Test basic tokenization functionality."""
    
    def test_number(self):
        """Test number tokenization."""
        tokens = tokenize("42")
        assert len(tokens) == 2  # NUMBER + EOF
        assert tokens[0].type == TokenType.NUMBER
        assert tokens[0].value == "42"
    
    def test_float(self):
        """Test float tokenization."""
        tokens = tokenize("3.14")
        assert tokens[0].type == TokenType.NUMBER
        assert tokens[0].value == "3.14"
    
    def test_identifier(self):
        """Test identifier tokenization."""
        tokens = tokenize("radius")
        assert tokens[0].type == TokenType.IDENTIFIER
        assert tokens[0].value == "radius"
    
    def test_greek_identifier(self):
        """Test Greek letter as identifier."""
        tokens = tokenize("θ")
        assert tokens[0].type == TokenType.IDENTIFIER
        assert tokens[0].value == "θ"


class TestSymbols:
    """Test Unicode symbol recognition."""
    
    def test_pi_constant(self):
        """Test π constant."""
        tokens = tokenize("π")
        assert tokens[0].type == TokenType.CONSTANT
        assert tokens[0].value == "math.pi"
    
    def test_multiplication_operator(self):
        """Test × operator."""
        tokens = tokenize("2 × 3")
        assert tokens[1].type == TokenType.OPERATOR
        assert tokens[1].value == "*"
    
    def test_division_operator(self):
        """Test ÷ operator."""
        tokens = tokenize("6 ÷ 2")
        assert tokens[1].type == TokenType.OPERATOR
        assert tokens[1].value == "/"
    
    def test_superscript_power(self):
        """Test superscript powers."""
        tokens = tokenize("r²")
        assert tokens[1].type == TokenType.POWER
        assert tokens[1].value == "**2"
    
    def test_sqrt_function(self):
        """Test √ function."""
        tokens = tokenize("√x")
        assert tokens[0].type == TokenType.FUNCTION
        assert tokens[0].value == "math.sqrt"


class TestCaretNotation:
    """Test caret (^) power notation."""
    
    def test_caret_number(self):
        """Test x^2 notation."""
        tokens = tokenize("x^2")
        assert tokens[1].type == TokenType.POWER
        assert tokens[1].value == "**2"
    
    def test_caret_identifier(self):
        """Test x^n notation."""
        tokens = tokenize("x^n")
        assert tokens[1].type == TokenType.POWER
        assert tokens[1].value == "**n"


class TestComplexExpressions:
    """Test complex expression tokenization."""
    
    def test_circle_area(self):
        """Test π × r² tokenization."""
        tokens = tokenize("π × r²")
        assert tokens[0].type == TokenType.CONSTANT  # π
        assert tokens[1].type == TokenType.OPERATOR  # ×
        assert tokens[2].type == TokenType.IDENTIFIER  # r
        assert tokens[3].type == TokenType.POWER  # ²
    
    def test_pythagorean(self):
        """Test √(a² + b²) tokenization."""
        tokens = tokenize("√(a² + b²)")
        assert tokens[0].type == TokenType.FUNCTION  # √
        assert tokens[1].type == TokenType.LPAREN
        assert tokens[2].type == TokenType.IDENTIFIER  # a
        assert tokens[3].type == TokenType.POWER  # ²
        assert tokens[4].type == TokenType.OPERATOR  # +
    
    def test_assignment(self):
        """Test F = m × a tokenization."""
        tokens = tokenize("F = m × a")
        assert tokens[0].type == TokenType.IDENTIFIER  # F
        assert tokens[1].type == TokenType.EQUALS  # =
        assert tokens[2].type == TokenType.IDENTIFIER  # m
        assert tokens[3].type == TokenType.OPERATOR  # ×
        assert tokens[4].type == TokenType.IDENTIFIER  # a


class TestErrors:
    """Test error handling."""
    
    def test_unknown_symbol(self):
        """Test unknown symbol raises error."""
        with pytest.raises(UnknownSymbolError) as exc_info:
            tokenize("a § b")
        
        assert "§" in str(exc_info.value)
