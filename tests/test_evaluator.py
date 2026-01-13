"""
Tests for Variable+ Evaluator
"""

import pytest
import math
from variableplus.core.evaluator import evaluate
from variableplus.errors import (
    MissingVariableError,
    SecurityError,
    EvaluationError,
    InvalidExpressionError
)


class TestBasicEvaluation:
    """Test basic evaluation functionality."""
    
    def test_simple_number(self):
        """Test simple number evaluation."""
        result = evaluate("42")
        assert result == 42
    
    def test_simple_arithmetic(self):
        """Test simple arithmetic."""
        assert evaluate("2 + 3") == 5
        assert evaluate("10 - 4") == 6
        assert evaluate("3 * 4") == 12
        assert evaluate("15 / 3") == 5.0
    
    def test_with_variables(self):
        """Test evaluation with variables."""
        result = evaluate("x + y", {"x": 10, "y": 20})
        assert result == 30
    
    def test_power(self):
        """Test power evaluation."""
        result = evaluate("x**2", {"x": 5})
        assert result == 25


class TestMathFunctions:
    """Test math module functions."""
    
    def test_sqrt(self):
        """Test square root."""
        result = evaluate("math.sqrt(16)")
        assert result == 4.0
    
    def test_pi(self):
        """Test pi constant."""
        result = evaluate("math.pi")
        assert abs(result - 3.14159265) < 0.0001
    
    def test_sin(self):
        """Test sine function."""
        result = evaluate("math.sin(math.pi / 2)")
        assert abs(result - 1.0) < 0.0001
    
    def test_cos(self):
        """Test cosine function."""
        result = evaluate("math.cos(0)")
        assert result == 1.0


class TestComplexExpressions:
    """Test complex expression evaluation."""
    
    def test_circle_area(self):
        """Test circle area calculation."""
        result = evaluate("math.pi * r**2", {"r": 5})
        expected = math.pi * 25
        assert abs(result - expected) < 0.0001
    
    def test_pythagorean(self):
        """Test Pythagorean theorem."""
        result = evaluate("math.sqrt(a**2 + b**2)", {"a": 3, "b": 4})
        assert result == 5.0
    
    def test_quadratic(self):
        """Test quadratic expression."""
        result = evaluate("a*x**2 + b*x + c", {"a": 1, "b": 2, "c": 1, "x": 3})
        assert result == 16  # 9 + 6 + 1


class TestErrorHandling:
    """Test error handling."""
    
    def test_missing_variable(self):
        """Test missing variable raises error."""
        with pytest.raises(MissingVariableError) as exc_info:
            evaluate("x + y", {"x": 10})
        assert "y" in str(exc_info.value)
    
    def test_division_by_zero(self):
        """Test division by zero raises error."""
        with pytest.raises(EvaluationError) as exc_info:
            evaluate("1 / 0")
        assert "zero" in str(exc_info.value).lower()
    
    def test_syntax_error(self):
        """Test syntax error raises error."""
        with pytest.raises((InvalidExpressionError, SyntaxError)):
            evaluate("((2 + 3")


class TestSecurity:
    """Test security measures."""
    
    def test_no_builtins(self):
        """Test __builtins__ access blocked."""
        with pytest.raises((SecurityError, MissingVariableError)):
            evaluate("__builtins__")
    
    def test_no_import(self):
        """Test import blocked."""
        with pytest.raises((SecurityError, InvalidExpressionError, MissingVariableError)):
            evaluate("__import__('os')")
    
    def test_no_class_access(self):
        """Test __class__ access blocked."""
        with pytest.raises(SecurityError):
            evaluate("().__class__")
    
    def test_allowed_builtins(self):
        """Test allowed builtins work."""
        assert evaluate("abs(-5)") == 5
        assert evaluate("min(1, 2, 3)") == 1
        assert evaluate("max(1, 2, 3)") == 3
        assert evaluate("round(3.7)") == 4
