"""
Tests for Variable+ Translator
"""

import pytest
from variableplus.core.tokenizer import tokenize
from variableplus.core.translator import translate


class TestBasicTranslation:
    """Test basic translation functionality."""
    
    def test_number(self):
        """Test number translation."""
        tokens = tokenize("42")
        expr, var = translate(tokens)
        assert expr == "42"
        assert var is None
    
    def test_identifier(self):
        """Test identifier translation."""
        tokens = tokenize("x")
        expr, var = translate(tokens)
        assert expr == "x"
    
    def test_addition(self):
        """Test addition translation."""
        tokens = tokenize("a + b")
        expr, var = translate(tokens)
        assert expr == "a+b"


class TestSymbolTranslation:
    """Test Unicode symbol translation."""
    
    def test_pi(self):
        """Test π translation."""
        tokens = tokenize("π")
        expr, var = translate(tokens)
        assert expr == "math.pi"
    
    def test_multiplication(self):
        """Test × translation."""
        tokens = tokenize("2 × 3")
        expr, var = translate(tokens)
        assert "*" in expr and "2" in expr and "3" in expr
    
    def test_division(self):
        """Test ÷ translation."""
        tokens = tokenize("6 ÷ 2")
        expr, var = translate(tokens)
        assert "/" in expr and "6" in expr and "2" in expr
    
    def test_power_superscript(self):
        """Test superscript power translation."""
        tokens = tokenize("r²")
        expr, var = translate(tokens)
        assert expr == "r**2"
    
    def test_power_caret(self):
        """Test caret power translation."""
        tokens = tokenize("x^3")
        expr, var = translate(tokens)
        assert expr == "x**3"


class TestImplicitMultiplication:
    """Test implicit multiplication handling."""
    
    def test_number_constant(self):
        """Test 2π → 2 * math.pi."""
        tokens = tokenize("2π")
        expr, var = translate(tokens)
        assert " * " in expr
        assert "math.pi" in expr
    
    def test_number_identifier(self):
        """Test 2x → 2 * x."""
        tokens = tokenize("2x")
        expr, var = translate(tokens)
        assert expr == "2 * x"
    
    def test_number_parenthesis(self):
        """Test 2(x) → 2 * (x)."""
        tokens = tokenize("2(x)")
        expr, var = translate(tokens)
        assert " * " in expr


class TestFunctionTranslation:
    """Test function translation."""
    
    def test_sqrt_symbol(self):
        """Test √x translation."""
        tokens = tokenize("√x")
        expr, var = translate(tokens)
        assert "math.sqrt" in expr
        assert "(x)" in expr
    
    def test_sqrt_parenthesis(self):
        """Test √(x + y) translation."""
        tokens = tokenize("√(x + y)")
        expr, var = translate(tokens)
        assert "math.sqrt" in expr and "x" in expr and "y" in expr
    
    def test_sin_function(self):
        """Test sin(x) translation."""
        tokens = tokenize("sin(x)")
        expr, var = translate(tokens)
        assert "math.sin" in expr


class TestComplexExpressions:
    """Test complex expression translation."""
    
    def test_circle_area(self):
        """Test π × r² translation."""
        tokens = tokenize("π × r²")
        expr, var = translate(tokens)
        assert "math.pi" in expr
        assert "*" in expr
        assert "r**2" in expr
    
    def test_pythagorean(self):
        """Test √(a² + b²) translation."""
        tokens = tokenize("√(a² + b²)")
        expr, var = translate(tokens)
        assert "math.sqrt" in expr
        assert "a**2" in expr
        assert "b**2" in expr


class TestAssignment:
    """Test assignment expression translation."""
    
    def test_simple_assignment(self):
        """Test F = m × a translation."""
        tokens = tokenize("F = m × a")
        expr, var = translate(tokens)
        assert var == "F"
        assert "m" in expr and "a" in expr and "*" in expr
    
    def test_complex_assignment(self):
        """Test E = m × c² translation."""
        tokens = tokenize("E = m × c²")
        expr, var = translate(tokens)
        assert var == "E"
        assert "m" in expr
        assert "c**2" in expr
