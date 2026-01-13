"""
Variable+ Mathematics Domain

Geometry, algebra, and trigonometry support.
"""

import math
from typing import Any, Optional
from dataclasses import dataclass


@dataclass
class MathDomain:
    """
    Mathematics domain with geometry, algebra, and trigonometry formulas.
    
    Provides pre-defined formulas and constants for mathematical calculations.
    """
    
    # Geometry formulas (as expression templates)
    CIRCLE_AREA = "π × r²"
    CIRCLE_CIRCUMFERENCE = "2 × π × r"
    SPHERE_VOLUME = "(4/3) × π × r³"
    SPHERE_SURFACE = "4 × π × r²"
    
    RECTANGLE_AREA = "w × h"
    RECTANGLE_PERIMETER = "2 × (w + h)"
    
    TRIANGLE_AREA = "(1/2) × b × h"
    TRIANGLE_PERIMETER = "a + b + c"
    
    PYTHAGOREAN = "√(a² + b²)"
    
    # Trigonometry (degrees)
    @staticmethod
    def sin_deg(angle: float) -> float:
        """Sine of angle in degrees."""
        return math.sin(math.radians(angle))
    
    @staticmethod
    def cos_deg(angle: float) -> float:
        """Cosine of angle in degrees."""
        return math.cos(math.radians(angle))
    
    @staticmethod
    def tan_deg(angle: float) -> float:
        """Tangent of angle in degrees."""
        return math.tan(math.radians(angle))
    
    # Common calculations
    @staticmethod
    def circle_area(radius: float) -> float:
        """Calculate area of a circle."""
        return math.pi * radius ** 2
    
    @staticmethod
    def circle_circumference(radius: float) -> float:
        """Calculate circumference of a circle."""
        return 2 * math.pi * radius
    
    @staticmethod
    def sphere_volume(radius: float) -> float:
        """Calculate volume of a sphere."""
        return (4/3) * math.pi * radius ** 3
    
    @staticmethod
    def sphere_surface(radius: float) -> float:
        """Calculate surface area of a sphere."""
        return 4 * math.pi * radius ** 2
    
    @staticmethod
    def pythagorean(a: float, b: float) -> float:
        """Calculate hypotenuse using Pythagorean theorem."""
        return math.sqrt(a**2 + b**2)
    
    @staticmethod
    def quadratic(a: float, b: float, c: float) -> tuple[Optional[float], Optional[float]]:
        """
        Solve quadratic equation ax² + bx + c = 0.
        
        Returns tuple of (x1, x2) or (None, None) if no real solutions.
        """
        discriminant = b**2 - 4*a*c
        if discriminant < 0:
            return (None, None)
        elif discriminant == 0:
            x = -b / (2*a)
            return (x, x)
        else:
            sqrt_d = math.sqrt(discriminant)
            x1 = (-b + sqrt_d) / (2*a)
            x2 = (-b - sqrt_d) / (2*a)
            return (x1, x2)
    
    @staticmethod
    def factorial(n: int) -> int:
        """Calculate factorial of n."""
        if n < 0:
            raise ValueError("Factorial undefined for negative numbers")
        return math.factorial(n)
    
    @staticmethod
    def permutation(n: int, r: int) -> int:
        """Calculate permutation P(n, r)."""
        return math.factorial(n) // math.factorial(n - r)
    
    @staticmethod
    def combination(n: int, r: int) -> int:
        """Calculate combination C(n, r)."""
        return math.factorial(n) // (math.factorial(r) * math.factorial(n - r))


def calc_math(expression: str, **variables: Any) -> float | int:
    """
    Calculate mathematical expression with math domain context.
    
    Automatically includes math constants and operations.
    
    Args:
        expression: Mathematical expression string.
        **variables: Variable values.
        
    Returns:
        Calculation result.
    
    Examples:
        >>> calc_math("π × r²", r=5)
        78.53981633974483
        
        >>> calc_math("√(a² + b²)", a=3, b=4)
        5.0
    """
    # Import here to avoid circular import
    from variableplus import calc
    return calc(expression, **variables)
