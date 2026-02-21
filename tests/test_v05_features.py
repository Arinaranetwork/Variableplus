"""
Tests for Variable+ v0.5 Features: Solver, LaTeX, Units
"""

import pytest
import math
from variableplus.solver import solve
from variableplus.latex import from_latex, calc_latex
from variableplus.units import convert, calc_units, list_units
from variableplus.errors import InvalidExpressionError, EvaluationError


# ============================================================================
# SOLVER TESTS
# ============================================================================

class TestSolverLinear:
    """Test linear equation solving."""

    def test_basic_linear(self):
        assert solve("2x + 3 = 7") == 2

    def test_negative_result(self):
        assert solve("3x + 10 = 1") == -3

    def test_fractional_result(self):
        result = solve("4x = 3")
        assert abs(result - 0.75) < 0.0001

    def test_with_unicode(self):
        assert solve("2 × x + 3 = 7") == 2

    def test_with_constants(self):
        assert solve("a × x + b = c", "x", a=2, b=3, c=7) == 2

    def test_variable_on_right(self):
        assert solve("10 = 2 × x + 4") == 3


class TestSolverQuadratic:
    """Test quadratic equation solving."""

    def test_two_roots(self):
        result = solve("x² + 2x - 3 = 0")
        assert result == [1, -3]

    def test_two_positive_roots(self):
        result = solve("x² - 5x + 6 = 0")
        assert result == [3, 2]

    def test_double_root(self):
        result = solve("x² - 4x + 4 = 0")
        assert result == [2]

    def test_with_unicode_operators(self):
        result = solve("x² − 5 × x + 6 = 0")
        assert result == [3, 2]


class TestSolverErrors:
    """Test solver error handling."""

    def test_no_variable(self):
        with pytest.raises(InvalidExpressionError):
            solve("5 + 3 = 8")

    def test_multiple_variables(self):
        with pytest.raises(InvalidExpressionError):
            solve("x + y = 10")


# ============================================================================
# LATEX TESTS
# ============================================================================

class TestFromLatex:
    """Test LaTeX to Variable+ conversion."""

    def test_fraction(self):
        result = from_latex(r"\frac{a+b}{c-d}")
        assert "÷" in result
        assert "a+b" in result
        assert "c-d" in result

    def test_sqrt(self):
        result = from_latex(r"\sqrt{x}")
        assert "√" in result

    def test_cube_root(self):
        result = from_latex(r"\sqrt[3]{x}")
        assert "∛" in result

    def test_pi(self):
        result = from_latex(r"\pi r^2")
        assert "π" in result

    def test_power_braces(self):
        result = from_latex(r"x^{2n+1}")
        assert "^(2n+1)" in result

    def test_greek(self):
        result = from_latex(r"\theta + \alpha")
        assert "θ" in result
        assert "α" in result

    def test_trig(self):
        result = from_latex(r"\sin(\theta)")
        assert "sin" in result
        assert "θ" in result

    def test_operators(self):
        result = from_latex(r"a \times b \div c")
        assert "×" in result
        assert "÷" in result

    def test_nested_frac(self):
        result = from_latex(r"\frac{\sqrt{a}}{b}")
        assert "√" in result
        assert "÷" in result

    def test_dollar_strip(self):
        result = from_latex(r"$\pi$")
        assert result == "π"


class TestCalcLatex:
    """Test LaTeX calculation."""

    def test_circle_area(self):
        result = calc_latex(r"\pi r^2", r=5)
        assert abs(result - math.pi * 25) < 0.0001

    def test_fraction_calc(self):
        result = calc_latex(r"\frac{a+b}{c-d}", a=10, b=20, c=8, d=3)
        assert result == 6.0

    def test_sqrt_calc(self):
        result = calc_latex(r"\sqrt{a^2 + b^2}", a=3, b=4)
        assert result == 5.0

    def test_half_times(self):
        result = calc_latex(r"\frac{1}{2} \times 100")
        assert result == 50.0


# ============================================================================
# UNITS TESTS
# ============================================================================

class TestConvert:
    """Test unit conversion."""

    def test_km_to_m(self):
        assert convert(1, "km", "m") == 1000.0

    def test_m_to_km(self):
        assert convert(5000, "m", "km") == 5.0

    def test_mi_to_km(self):
        assert abs(convert(1, "mi", "km") - 1.609344) < 0.001

    def test_kg_to_lb(self):
        assert abs(convert(1, "kg", "lb") - 2.20462) < 0.01

    def test_fahrenheit_to_celsius(self):
        result = convert(212, "°F", "°C")
        assert abs(result - 100.0) < 0.01

    def test_celsius_to_fahrenheit(self):
        result = convert(0, "°C", "°F")
        assert abs(result - 32.0) < 0.01

    def test_kwh_to_j(self):
        assert convert(1, "kWh", "J") == 3600000.0

    def test_incompatible_units(self):
        with pytest.raises(InvalidExpressionError):
            convert(1, "km", "kg")

    def test_unknown_unit(self):
        with pytest.raises(InvalidExpressionError):
            convert(1, "foo", "bar")


class TestCalcUnits:
    """Test unit arithmetic."""

    def test_add_same_unit(self):
        result = calc_units("5km + 3km")
        assert result.value == 8.0
        assert result.unit == "km"

    def test_add_mixed_units(self):
        result = calc_units("5km + 300m")
        assert abs(result.value - 5.3) < 0.001
        assert result.unit == "km"

    def test_add_with_target(self):
        result = calc_units("1000g + 500g in kg")
        assert abs(result.value - 1.5) < 0.001
        assert result.unit == "kg"

    def test_simple_conversion(self):
        result = calc_units("100°F to °C")
        assert abs(result.value - 37.778) < 0.01
        assert result.unit == "°C"


class TestListUnits:
    """Test unit listing."""

    def test_all_categories(self):
        units = list_units()
        assert "length" in units
        assert "mass" in units
        assert "temperature" in units

    def test_filter_category(self):
        units = list_units("length")
        assert "length" in units
        assert "mass" not in units
