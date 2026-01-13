"""
Integration Tests for Variable+ calc() function
"""

import pytest
import math
from variableplus import calc, calc_math, calc_physics, calc_chem
from variableplus.errors import (
    UnknownSymbolError,
    MissingVariableError,
    EvaluationError
)


class TestCalcBasic:
    """Test basic calc() functionality."""
    
    def test_simple_number(self):
        """Test simple number."""
        assert calc("42") == 42
    
    def test_simple_arithmetic(self):
        """Test simple arithmetic with Unicode."""
        assert calc("2 × 3") == 6
        assert calc("10 ÷ 2") == 5.0
        assert calc("5 − 2") == 3
    
    def test_with_variables(self):
        """Test with variable substitution."""
        result = calc("x + y", x=10, y=20)
        assert result == 30


class TestCalcSymbols:
    """Test Unicode symbol handling."""
    
    def test_pi(self):
        """Test π constant."""
        result = calc("π")
        assert abs(result - math.pi) < 0.0001
    
    def test_circle_area(self):
        """Test π × r² calculation."""
        result = calc("π × r²", r=5)
        expected = math.pi * 25
        assert abs(result - expected) < 0.0001
    
    def test_superscript_powers(self):
        """Test superscript powers."""
        assert calc("x²", x=5) == 25
        assert calc("x³", x=2) == 8
        assert calc("x⁴", x=2) == 16
    
    def test_sqrt(self):
        """Test √ function."""
        assert calc("√16") == 4.0
        assert calc("√x", x=25) == 5.0
    
    def test_pythagorean(self):
        """Test √(a² + b²)."""
        result = calc("√(a² + b²)", a=3, b=4)
        assert result == 5.0


class TestCalcCaret:
    """Test caret notation."""
    
    def test_caret_power(self):
        """Test x^n notation."""
        assert calc("x^2", x=5) == 25
        assert calc("2^10") == 1024
    
    def test_mixed_notation(self):
        """Test mixing superscript and caret."""
        assert calc("x² + y^2", x=3, y=4) == 25


class TestCalcAssignment:
    """Test assignment expressions."""
    
    def test_simple_assignment(self):
        """Test F = m × a."""
        result = calc("F = m × a", m=10, a=9.8)
        assert isinstance(result, dict)
        assert "F" in result
        assert abs(result["F"] - 98.0) < 0.01
    
    def test_physics_formula(self):
        """Test E = m × c²."""
        result = calc("E = m × c²", m=1, c=299792458)
        assert isinstance(result, dict)
        assert "E" in result


class TestCalcImplicitMultiplication:
    """Test implicit multiplication."""
    
    def test_number_pi(self):
        """Test 2π."""
        result = calc("2π")
        assert abs(result - 2 * math.pi) < 0.0001
    
    def test_number_variable(self):
        """Test 2x."""
        assert calc("2x", x=5) == 10
    
    def test_coefficient(self):
        """Test 2πr."""
        result = calc("2πr", r=5)
        expected = 2 * math.pi * 5
        assert abs(result - expected) < 0.0001


class TestCalcFunctions:
    """Test function calls."""
    
    def test_sin(self):
        """Test sin function."""
        result = calc("sin(θ)", θ=math.pi/2)
        assert abs(result - 1.0) < 0.0001
    
    def test_cos(self):
        """Test cos function."""
        result = calc("cos(0)")
        assert result == 1.0
    
    def test_log(self):
        """Test log function."""
        result = calc("log(100)")
        assert abs(result - 2.0) < 0.0001
    
    def test_ln(self):
        """Test ln (natural log) function."""
        result = calc("ln(e)")
        assert abs(result - 1.0) < 0.0001


class TestDomainFunctions:
    """Test domain-specific calc functions."""
    
    def test_calc_math(self):
        """Test calc_math."""
        result = calc_math("π × r²", r=5)
        assert abs(result - math.pi * 25) < 0.0001
    
    def test_calc_physics(self):
        """Test calc_physics with auto constants."""
        result = calc_physics("E = m × c²", m=1)
        assert isinstance(result, dict)
        assert "E" in result
        # c should be automatically provided
        assert result["E"] > 8e16
    
    def test_calc_chem(self):
        """Test calc_chem."""
        result = calc_chem("n = m ÷ M", m=18, M=18.016)
        assert isinstance(result, dict)
        assert "n" in result
        assert abs(result["n"] - 0.999) < 0.01


class TestErrorMessages:
    """Test user-friendly error messages."""
    
    def test_missing_variable_message(self):
        """Test missing variable error message."""
        with pytest.raises(MissingVariableError) as exc_info:
            calc("π × r²")
        
        error_msg = str(exc_info.value)
        assert "r" in error_msg
        assert "Hint" in error_msg or "Pass" in error_msg
    
    def test_unknown_symbol_message(self):
        """Test unknown symbol error message."""
        with pytest.raises(UnknownSymbolError) as exc_info:
            calc("a § b")
        
        assert "§" in str(exc_info.value)


class TestEdgeCases:
    """Test edge cases."""
    
    def test_nested_functions(self):
        """Test nested function calls."""
        result = calc("√(√16)")
        assert result == 2.0
    
    def test_complex_expression(self):
        """Test complex expression."""
        result = calc("(a + b) × (a − b)", a=5, b=3)
        assert result == 16  # (5+3) * (5-3) = 8 * 2
    
    def test_zero(self):
        """Test with zero."""
        assert calc("0") == 0
        assert calc("x × 0", x=100) == 0
    
    def test_negative(self):
        """Test with negative numbers."""
        assert calc("−5") == -5
        assert calc("x²", x=-3) == 9


class TestV03Features:
    """Test v0.3 features: factorial, percent, absolute value."""
    
    def test_factorial_simple(self):
        """Test simple factorial."""
        assert calc("5!") == 120
        assert calc("0!") == 1
        assert calc("1!") == 1
    
    def test_factorial_larger(self):
        """Test larger factorial."""
        assert calc("10!") == 3628800
    
    def test_factorial_in_expression(self):
        """Test factorial in expression."""
        assert calc("3! + 2!") == 8  # 6 + 2
        assert calc("4! ÷ 3!") == 4.0  # 24 / 6
    
    def test_percent_simple(self):
        """Test simple percent."""
        assert calc("50%") == 0.5
        assert calc("100%") == 1.0
        assert calc("25%") == 0.25
    
    def test_percent_in_expression(self):
        """Test percent in expression."""
        assert calc("25% × 200") == 50.0
        assert calc("50% + 50%") == 1.0
    
    def test_absolute_simple(self):
        """Test simple absolute value."""
        assert calc("|5|") == 5
        assert calc("|-5|") == 5
        assert calc("|0|") == 0
    
    def test_absolute_with_variable(self):
        """Test absolute with variable."""
        assert calc("|x|", x=-10) == 10
        assert calc("|x - y|", x=3, y=8) == 5
    
    def test_absolute_in_expression(self):
        """Test absolute in expression."""
        assert calc("|-10| + |5|") == 15
    
    def test_combined_v03(self):
        """Test combined v0.3 features."""
        # 3! = 6, |-5| = 5, 6 + 5 = 11
        assert calc("3! + |−5|") == 11

