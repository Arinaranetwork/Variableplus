"""
Variable+ Advanced Math Functions

Higher-order mathematical operations like summation, product,
combinations, permutations, and vector operations.
"""

import math
from typing import Callable, Sequence, Any


# ============================================================================
# SUMMATION & PRODUCT
# ============================================================================

def sigma(start: int, end: int, func: Callable[[int], float]) -> float:
    """
    Summation Σ from start to end.
    
    Args:
        start: Starting index (inclusive)
        end: Ending index (inclusive)
        func: Function to apply to each index
        
    Returns:
        Sum of func(i) for i from start to end
        
    Examples:
        >>> sigma(1, 5, lambda i: i)      # 1+2+3+4+5 = 15
        >>> sigma(1, 4, lambda i: i**2)   # 1+4+9+16 = 30
    """
    return sum(func(i) for i in range(start, end + 1))


def product(start: int, end: int, func: Callable[[int], float]) -> float:
    """
    Product Π from start to end.
    
    Args:
        start: Starting index (inclusive)
        end: Ending index (inclusive)
        func: Function to apply to each index
        
    Returns:
        Product of func(i) for i from start to end
        
    Examples:
        >>> product(1, 5, lambda i: i)    # 1*2*3*4*5 = 120
        >>> product(1, 3, lambda i: i+1)  # 2*3*4 = 24
    """
    result = 1.0
    for i in range(start, end + 1):
        result *= func(i)
    return result


# ============================================================================
# COMBINATORICS
# ============================================================================

def factorial(n: int) -> int:
    """Factorial n!"""
    return math.factorial(n)


def permutation(n: int, r: int) -> int:
    """
    Permutation P(n,r) = n! / (n-r)!
    
    Number of ways to arrange r items from n items (order matters).
    """
    if r > n:
        return 0
    return math.factorial(n) // math.factorial(n - r)


def combination(n: int, r: int) -> int:
    """
    Combination C(n,r) = n! / (r! × (n-r)!)
    
    Number of ways to choose r items from n items (order doesn't matter).
    Also written as "n choose r" or nCr.
    """
    return math.comb(n, r)


def binomial(n: int, k: int) -> int:
    """Binomial coefficient (n choose k). Alias for combination."""
    return math.comb(n, k)


# ============================================================================
# VECTOR OPERATIONS
# ============================================================================

def dot(a: Sequence[float], b: Sequence[float]) -> float:
    """
    Dot product of two vectors.
    
    Examples:
        >>> dot([1, 2, 3], [4, 5, 6])  # 1*4 + 2*5 + 3*6 = 32
    """
    if len(a) != len(b):
        raise ValueError(f"Vectors must have same length: {len(a)} vs {len(b)}")
    return sum(x * y for x, y in zip(a, b))


def magnitude(v: Sequence[float]) -> float:
    """
    Magnitude (length) of a vector.
    
    |v| = √(v₁² + v₂² + ...)
    """
    return math.sqrt(sum(x**2 for x in v))


def normalize(v: Sequence[float]) -> list[float]:
    """
    Normalize vector to unit length.
    """
    mag = magnitude(v)
    if mag == 0:
        raise ValueError("Cannot normalize zero vector")
    return [x / mag for x in v]


def cross(a: Sequence[float], b: Sequence[float]) -> list[float]:
    """
    Cross product of two 3D vectors.
    
    Returns vector perpendicular to both inputs.
    """
    if len(a) != 3 or len(b) != 3:
        raise ValueError("Cross product requires 3D vectors")
    return [
        a[1]*b[2] - a[2]*b[1],
        a[2]*b[0] - a[0]*b[2],
        a[0]*b[1] - a[1]*b[0]
    ]


def angle(a: Sequence[float], b: Sequence[float]) -> float:
    """
    Angle between two vectors in radians.
    
    θ = arccos(a·b / (|a||b|))
    """
    dot_prod = dot(a, b)
    mag_prod = magnitude(a) * magnitude(b)
    if mag_prod == 0:
        raise ValueError("Cannot compute angle with zero vector")
    # Clamp to [-1, 1] to handle floating point errors
    cos_theta = max(-1, min(1, dot_prod / mag_prod))
    return math.acos(cos_theta)


# ============================================================================
# STATISTICS
# ============================================================================

def mean(values: Sequence[float]) -> float:
    """Arithmetic mean (average)."""
    if not values:
        raise ValueError("Cannot compute mean of empty sequence")
    return sum(values) / len(values)


def variance(values: Sequence[float], population: bool = True) -> float:
    """
    Variance of values.
    
    Args:
        values: Sequence of numbers
        population: If True, divide by n. If False, divide by n-1.
    """
    if not values:
        raise ValueError("Cannot compute variance of empty sequence")
    mu = mean(values)
    n = len(values) if population else len(values) - 1
    return sum((x - mu)**2 for x in values) / n


def std(values: Sequence[float], population: bool = True) -> float:
    """Standard deviation."""
    return math.sqrt(variance(values, population))


def median(values: Sequence[float]) -> float:
    """Median (middle value)."""
    if not values:
        raise ValueError("Cannot compute median of empty sequence")
    sorted_vals = sorted(values)
    n = len(sorted_vals)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_vals[mid - 1] + sorted_vals[mid]) / 2
    return sorted_vals[mid]


# ============================================================================
# SPECIAL FUNCTIONS
# ============================================================================

def gcd(*args: int) -> int:
    """Greatest common divisor of multiple numbers."""
    result = args[0]
    for num in args[1:]:
        result = math.gcd(result, num)
    return result


def lcm(*args: int) -> int:
    """Least common multiple of multiple numbers."""
    result = args[0]
    for num in args[1:]:
        result = result * num // math.gcd(result, num)
    return result


def is_prime(n: int) -> bool:
    """Check if n is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def fibonacci(n: int) -> int:
    """Return nth Fibonacci number (0-indexed)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# ============================================================================
# EXPORT ALL
# ============================================================================

__all__ = [
    # Summation
    "sigma", "product",
    # Combinatorics
    "factorial", "permutation", "combination", "binomial",
    # Vectors
    "dot", "magnitude", "normalize", "cross", "angle",
    # Statistics
    "mean", "variance", "std", "median",
    # Special
    "gcd", "lcm", "is_prime", "fibonacci",
]
