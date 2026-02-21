"""
Variable+ Unit Awareness

Enables calculations with physical units: conversion, arithmetic, and display.

Supports:
- Unit conversion: convert(100, "°F", "°C") → 37.78
- Unit arithmetic: calc_units("5km + 300m") → "5.3 km"
- Shorthand: convert(1, "mi", "km") → 1.60934
"""

import re
import math
from typing import Any, Optional
from dataclasses import dataclass

from .errors import InvalidExpressionError, EvaluationError


# ============================================================================
# UNIT DEFINITIONS
# ============================================================================

@dataclass(frozen=True)
class Unit:
    """A physical unit with its conversion factor to SI base."""
    name: str
    symbol: str
    category: str
    to_si: float  # multiply by this to get SI base unit
    si_base: str  # the SI base unit symbol


# Length (base: meters)
_LENGTH_UNITS: dict[str, Unit] = {
    "mm": Unit("millimeter", "mm", "length", 0.001, "m"),
    "cm": Unit("centimeter", "cm", "length", 0.01, "m"),
    "m": Unit("meter", "m", "length", 1.0, "m"),
    "km": Unit("kilometer", "km", "length", 1000.0, "m"),
    "in": Unit("inch", "in", "length", 0.0254, "m"),
    "ft": Unit("foot", "ft", "length", 0.3048, "m"),
    "yd": Unit("yard", "yd", "length", 0.9144, "m"),
    "mi": Unit("mile", "mi", "length", 1609.344, "m"),
    "nm": Unit("nanometer", "nm", "length", 1e-9, "m"),
    "um": Unit("micrometer", "um", "length", 1e-6, "m"),
    "μm": Unit("micrometer", "μm", "length", 1e-6, "m"),
    "au": Unit("astronomical unit", "au", "length", 1.496e11, "m"),
    "ly": Unit("light-year", "ly", "length", 9.461e15, "m"),
}

# Mass (base: kilograms)
_MASS_UNITS: dict[str, Unit] = {
    "mg": Unit("milligram", "mg", "mass", 1e-6, "kg"),
    "g": Unit("gram", "g", "mass", 0.001, "kg"),
    "kg": Unit("kilogram", "kg", "mass", 1.0, "kg"),
    "t": Unit("tonne", "t", "mass", 1000.0, "kg"),
    "oz": Unit("ounce", "oz", "mass", 0.0283495, "kg"),
    "lb": Unit("pound", "lb", "mass", 0.453592, "kg"),
}

# Time (base: seconds)
_TIME_UNITS: dict[str, Unit] = {
    "ms": Unit("millisecond", "ms", "time", 0.001, "s"),
    "s": Unit("second", "s", "time", 1.0, "s"),
    "min": Unit("minute", "min", "time", 60.0, "s"),
    "h": Unit("hour", "h", "time", 3600.0, "s"),
    "hr": Unit("hour", "hr", "time", 3600.0, "s"),
    "day": Unit("day", "day", "time", 86400.0, "s"),
    "week": Unit("week", "week", "time", 604800.0, "s"),
    "yr": Unit("year", "yr", "time", 31557600.0, "s"),
}

# Speed (base: m/s)
_SPEED_UNITS: dict[str, Unit] = {
    "m/s": Unit("meter per second", "m/s", "speed", 1.0, "m/s"),
    "km/h": Unit("kilometer per hour", "km/h", "speed", 1 / 3.6, "m/s"),
    "kph": Unit("kilometer per hour", "kph", "speed", 1 / 3.6, "m/s"),
    "mph": Unit("miles per hour", "mph", "speed", 0.44704, "m/s"),
    "knot": Unit("knot", "knot", "speed", 0.514444, "m/s"),
    "kn": Unit("knot", "kn", "speed", 0.514444, "m/s"),
}

# Area (base: m²)
_AREA_UNITS: dict[str, Unit] = {
    "mm²": Unit("square millimeter", "mm²", "area", 1e-6, "m²"),
    "cm²": Unit("square centimeter", "cm²", "area", 1e-4, "m²"),
    "m²": Unit("square meter", "m²", "area", 1.0, "m²"),
    "km²": Unit("square kilometer", "km²", "area", 1e6, "m²"),
    "ha": Unit("hectare", "ha", "area", 10000.0, "m²"),
    "acre": Unit("acre", "acre", "area", 4046.86, "m²"),
    "ft²": Unit("square foot", "ft²", "area", 0.092903, "m²"),
}

# Volume (base: m³)
_VOLUME_UNITS: dict[str, Unit] = {
    "ml": Unit("milliliter", "ml", "volume", 1e-6, "m³"),
    "L": Unit("liter", "L", "volume", 0.001, "m³"),
    "l": Unit("liter", "l", "volume", 0.001, "m³"),
    "m³": Unit("cubic meter", "m³", "volume", 1.0, "m³"),
    "gal": Unit("gallon", "gal", "volume", 0.00378541, "m³"),
    "qt": Unit("quart", "qt", "volume", 0.000946353, "m³"),
    "cup": Unit("cup", "cup", "volume", 0.000236588, "m³"),
    "fl_oz": Unit("fluid ounce", "fl_oz", "volume", 2.9574e-5, "m³"),
}

# Energy (base: joules)
_ENERGY_UNITS: dict[str, Unit] = {
    "J": Unit("joule", "J", "energy", 1.0, "J"),
    "kJ": Unit("kilojoule", "kJ", "energy", 1000.0, "J"),
    "cal": Unit("calorie", "cal", "energy", 4.184, "J"),
    "kcal": Unit("kilocalorie", "kcal", "energy", 4184.0, "J"),
    "Wh": Unit("watt-hour", "Wh", "energy", 3600.0, "J"),
    "kWh": Unit("kilowatt-hour", "kWh", "energy", 3.6e6, "J"),
    "eV": Unit("electron volt", "eV", "energy", 1.602e-19, "J"),
    "BTU": Unit("British thermal unit", "BTU", "energy", 1055.06, "J"),
}

# Power (base: watts)
_POWER_UNITS: dict[str, Unit] = {
    "W": Unit("watt", "W", "power", 1.0, "W"),
    "kW": Unit("kilowatt", "kW", "power", 1000.0, "W"),
    "MW": Unit("megawatt", "MW", "power", 1e6, "W"),
    "hp": Unit("horsepower", "hp", "power", 745.7, "W"),
}

# Pressure (base: pascals)
_PRESSURE_UNITS: dict[str, Unit] = {
    "Pa": Unit("pascal", "Pa", "pressure", 1.0, "Pa"),
    "kPa": Unit("kilopascal", "kPa", "pressure", 1000.0, "Pa"),
    "bar": Unit("bar", "bar", "pressure", 100000.0, "Pa"),
    "atm": Unit("atmosphere", "atm", "pressure", 101325.0, "Pa"),
    "psi": Unit("pound per square inch", "psi", "pressure", 6894.76, "Pa"),
    "mmHg": Unit("millimeter of mercury", "mmHg", "pressure", 133.322, "Pa"),
}

# Data (base: bytes)
_DATA_UNITS: dict[str, Unit] = {
    "B": Unit("byte", "B", "data", 1.0, "B"),
    "KB": Unit("kilobyte", "KB", "data", 1024.0, "B"),
    "MB": Unit("megabyte", "MB", "data", 1024**2, "B"),
    "GB": Unit("gigabyte", "GB", "data", 1024**3, "B"),
    "TB": Unit("terabyte", "TB", "data", 1024**4, "B"),
}

# Combined lookup (sorted by symbol length desc for greedy matching)
_ALL_UNITS: dict[str, Unit] = {}
for unit_group in [
    _LENGTH_UNITS, _MASS_UNITS, _TIME_UNITS, _SPEED_UNITS,
    _AREA_UNITS, _VOLUME_UNITS, _ENERGY_UNITS, _POWER_UNITS,
    _PRESSURE_UNITS, _DATA_UNITS,
]:
    _ALL_UNITS.update(unit_group)


# ============================================================================
# TEMPERATURE (special handling - not linear)
# ============================================================================

def _celsius_to_kelvin(c: float) -> float:
    return c + 273.15

def _kelvin_to_celsius(k: float) -> float:
    return k - 273.15

def _fahrenheit_to_kelvin(f: float) -> float:
    return (f - 32) * 5 / 9 + 273.15

def _kelvin_to_fahrenheit(k: float) -> float:
    return (k - 273.15) * 9 / 5 + 32

_TEMP_SYMBOLS = {
    "°C", "C", "celsius",
    "°F", "F", "fahrenheit",
    "K", "kelvin",
}

_TEMP_TO_KELVIN: dict[str, Any] = {
    "°C": _celsius_to_kelvin,
    "C": _celsius_to_kelvin,
    "celsius": _celsius_to_kelvin,
    "°F": _fahrenheit_to_kelvin,
    "F": _fahrenheit_to_kelvin,
    "fahrenheit": _fahrenheit_to_kelvin,
    "K": lambda k: k,
    "kelvin": lambda k: k,
}

_KELVIN_TO_TEMP: dict[str, Any] = {
    "°C": _kelvin_to_celsius,
    "C": _kelvin_to_celsius,
    "celsius": _kelvin_to_celsius,
    "°F": _kelvin_to_fahrenheit,
    "F": _kelvin_to_fahrenheit,
    "fahrenheit": _kelvin_to_fahrenheit,
    "K": lambda k: k,
    "kelvin": lambda k: k,
}


def _is_temperature(unit: str) -> bool:
    """Check if unit is a temperature unit."""
    return unit in _TEMP_SYMBOLS


# ============================================================================
# CORE API
# ============================================================================

def convert(value: float, from_unit: str, to_unit: str) -> float:
    """
    Convert a value between units.

    Args:
        value: Numeric value to convert.
        from_unit: Source unit symbol.
        to_unit: Target unit symbol.

    Returns:
        Converted value.

    Raises:
        InvalidExpressionError: If units are unknown or incompatible.

    Examples:
        >>> convert(1, "km", "m")
        1000.0

        >>> convert(100, "°F", "°C")
        37.77777777777778

        >>> convert(1, "mi", "km")
        1.609344

        >>> convert(1, "kg", "lb")
        2.2046...
    """
    # Handle temperature separately (non-linear conversion)
    if _is_temperature(from_unit) and _is_temperature(to_unit):
        to_kelvin = _TEMP_TO_KELVIN.get(from_unit)
        from_kelvin = _KELVIN_TO_TEMP.get(to_unit)
        if to_kelvin is None or from_kelvin is None:
            raise InvalidExpressionError(
                f"Unknown temperature unit", f"{value} {from_unit} → {to_unit}"
            )
        return from_kelvin(to_kelvin(value))

    # Standard linear conversion
    src = _ALL_UNITS.get(from_unit)
    dst = _ALL_UNITS.get(to_unit)

    if src is None:
        raise InvalidExpressionError(
            f"Unknown unit: '{from_unit}'", f"{value} {from_unit}"
        )
    if dst is None:
        raise InvalidExpressionError(
            f"Unknown unit: '{to_unit}'", f"{value} {to_unit}"
        )

    if src.category != dst.category:
        raise InvalidExpressionError(
            f"Cannot convert {src.category} ({from_unit}) to "
            f"{dst.category} ({to_unit})",
            f"{value} {from_unit} → {to_unit}",
        )

    # Convert: value → SI base → target
    si_value = value * src.to_si
    result = si_value / dst.to_si

    return result


def _find_unit(text: str) -> Optional[tuple[str, Unit]]:
    """Find the longest matching unit symbol in text."""
    # Sort by length descending for greedy match
    for symbol in sorted(_ALL_UNITS.keys(), key=len, reverse=True):
        if text == symbol:
            return symbol, _ALL_UNITS[symbol]
    return None


# Pattern: number followed by unit
_VALUE_UNIT_PATTERN = re.compile(
    r'(-?\d+\.?\d*)\s*([a-zA-Z°/²³μ]+)'
)


@dataclass
class UnitValue:
    """A numeric value with an associated unit."""
    value: float
    unit: str
    category: str

    def __repr__(self) -> str:
        # Format nicely
        if self.value == int(self.value):
            return f"{int(self.value)} {self.unit}"
        return f"{self.value:.6g} {self.unit}"


def calc_units(expression: str) -> UnitValue:
    """
    Calculate an expression with units.

    Supports addition/subtraction of compatible units
    and unit conversion with → or 'to' or 'in'.

    Args:
        expression: Expression with units.

    Returns:
        UnitValue with result and unit.

    Examples:
        >>> calc_units("5km + 300m")
        UnitValue(5300.0, 'm')  # displayed as "5300 m"

        >>> calc_units("5km + 300m in km")
        UnitValue(5.3, 'km')

        >>> calc_units("100°F to °C")
        UnitValue(37.78, '°C')
    """
    expr = expression.strip()

    # Check for conversion syntax: "VALUE UNIT → UNIT" or "VALUE UNIT to UNIT"
    conv_match = re.match(
        r'(-?\d+\.?\d*)\s*([a-zA-Z°/²³μ]+)\s*(?:→|->|to|in)\s*([a-zA-Z°/²³μ]+)$',
        expr,
    )
    if conv_match:
        value = float(conv_match.group(1))
        from_unit = conv_match.group(2)
        to_unit = conv_match.group(3)
        result = convert(value, from_unit, to_unit)
        unit_info = _ALL_UNITS.get(to_unit)
        category = unit_info.category if unit_info else "temperature"
        return UnitValue(result, to_unit, category)

    # Check for conversion at end: "EXPR in UNIT" or "EXPR to UNIT"
    to_match = re.search(
        r'\s+(?:to|in|→|->)\s+([a-zA-Z°/²³μ]+)$', expr
    )
    target_unit = None
    if to_match:
        target_unit = to_match.group(1)
        expr = expr[:to_match.start()].strip()

    # Parse all value+unit pairs
    parts = _VALUE_UNIT_PATTERN.findall(expr)
    if not parts:
        raise InvalidExpressionError(
            "No unit values found in expression", expression
        )

    # Determine the operators between parts
    # Simple approach: split by + and -
    operators = []
    remaining = expr
    for val_str, unit_str in parts:
        idx = remaining.find(f"{val_str}")
        before = remaining[:idx].strip()
        if before.endswith("-"):
            operators.append("-")
        else:
            operators.append("+")
        remaining = remaining[idx + len(val_str) + len(unit_str):]

    # Convert all to SI base unit of the first part
    first_unit_str = parts[0][1]
    first_unit = _ALL_UNITS.get(first_unit_str)
    if first_unit is None:
        raise InvalidExpressionError(
            f"Unknown unit: '{first_unit_str}'", expression
        )

    si_total = 0.0
    for i, (val_str, unit_str) in enumerate(parts):
        unit = _ALL_UNITS.get(unit_str)
        if unit is None:
            raise InvalidExpressionError(
                f"Unknown unit: '{unit_str}'", expression
            )
        if unit.category != first_unit.category:
            raise InvalidExpressionError(
                f"Cannot mix {first_unit.category} ({first_unit_str}) with "
                f"{unit.category} ({unit_str})",
                expression,
            )

        si_value = float(val_str) * unit.to_si
        if operators[i] == "-":
            si_total -= si_value
        else:
            si_total += si_value

    # Convert result to target unit
    if target_unit:
        result_unit = _ALL_UNITS.get(target_unit)
        if result_unit is None:
            raise InvalidExpressionError(
                f"Unknown target unit: '{target_unit}'", expression
            )
        result_value = si_total / result_unit.to_si
        return UnitValue(result_value, target_unit, first_unit.category)

    # Default: return in first unit
    result_value = si_total / first_unit.to_si
    return UnitValue(result_value, first_unit_str, first_unit.category)


def list_units(category: Optional[str] = None) -> dict[str, list[str]]:
    """
    List all available units, optionally filtered by category.

    Args:
        category: Optional category filter (length, mass, time, etc.)

    Returns:
        Dict of category → list of unit symbols.
    """
    result: dict[str, list[str]] = {}
    for symbol, unit in _ALL_UNITS.items():
        if category and unit.category != category:
            continue
        if unit.category not in result:
            result[unit.category] = []
        result[unit.category].append(symbol)

    # Add temperature
    if category is None or category == "temperature":
        result["temperature"] = ["°C", "°F", "K"]

    return result
