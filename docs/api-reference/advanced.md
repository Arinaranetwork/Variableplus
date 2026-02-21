# API Reference: Advanced Math

Higher-order mathematical operations available as Python functions.

These functions are part of the `variableplus` Python API and are called directly from Python code — they are **not** available inside `calc()` expression strings.

```python
from variableplus import (
    sigma, product,
    factorial, permutation, combination, binomial,
    dot, magnitude, normalize, cross, angle,
    mean, variance, std, median,
    gcd, lcm, is_prime, fibonacci,
)
```

---

## Summation & Product

### sigma()

```python
def sigma(start: int, end: int, func: Callable[[int], float]) -> float
```

Compute the summation Σ of `func(i)` for `i` from `start` to `end` (inclusive).

```python
sigma(1, 5, lambda i: i)        # → 15   (1+2+3+4+5)
sigma(1, 4, lambda i: i**2)     # → 30   (1+4+9+16)
sigma(0, 10, lambda i: 1/2**i)  # → ~2.0 (geometric series)
sigma(1, 100, lambda i: i)      # → 5050 (Gauss sum)
```

### product()

```python
def product(start: int, end: int, func: Callable[[int], float]) -> float
```

Compute the product Π of `func(i)` for `i` from `start` to `end` (inclusive).

```python
product(1, 5, lambda i: i)       # → 120  (5!)
product(1, 3, lambda i: i + 1)   # → 24   (2×3×4)
product(1, 10, lambda i: i)      # → 3628800 (10!)
```

---

## Combinatorics

### factorial()

```python
def factorial(n: int) -> int
```

Compute n! (n factorial). `n` must be a non-negative integer.

```python
factorial(0)   # → 1
factorial(5)   # → 120
factorial(10)  # → 3628800
factorial(20)  # → 2432902008176640000
```

> **Note:** `n!` syntax is also available in `calc()` expressions: `calc("5!")` → 120

### permutation()

```python
def permutation(n: int, r: int) -> int
```

Compute P(n,r) = n! / (n-r)! — the number of ordered arrangements of `r` items from `n`.

```python
permutation(5, 2)   # → 20   (5×4)
permutation(10, 3)  # → 720  (10×9×8)
permutation(5, 5)   # → 120  (= 5!)
```

### combination()

```python
def combination(n: int, r: int) -> int
```

Compute C(n,r) = n! / (r! × (n-r)!) — the number of unordered selections of `r` items from `n`.

```python
combination(5, 2)   # → 10
combination(10, 3)  # → 120
combination(52, 5)  # → 2598960 (poker hands)
```

### binomial()

```python
def binomial(n: int, k: int) -> int
```

Alias for `combination(n, k)` — the binomial coefficient "n choose k".

```python
binomial(10, 3)  # → 120
binomial(6, 2)   # → 15
```

---

## Vector Operations

All vector functions work with sequences (lists, tuples) of numbers.

### dot()

```python
def dot(a: Sequence[float], b: Sequence[float]) -> float
```

Dot product of two vectors. Vectors must have the same length.

```python
dot([1, 2, 3], [4, 5, 6])     # → 32  (1×4 + 2×5 + 3×6)
dot([1, 0], [0, 1])            # → 0   (perpendicular)
dot([3, 4], [3, 4])            # → 25  (same vector)
```

### cross()

```python
def cross(a: Sequence[float], b: Sequence[float]) -> list[float]
```

Cross product of two 3D vectors. Both vectors must have exactly 3 elements.

```python
cross([1, 0, 0], [0, 1, 0])   # → [0, 0, 1]  (x̂ × ŷ = ẑ)
cross([2, 3, 4], [5, 6, 7])   # → [-3, 6, -3]
```

### magnitude()

```python
def magnitude(v: Sequence[float]) -> float
```

Euclidean magnitude (length) of a vector: √(v₁² + v₂² + ...).

```python
magnitude([3, 4])           # → 5.0
magnitude([1, 1, 1])        # → 1.732... (√3)
magnitude([0, 0, 0])        # → 0.0
```

### normalize()

```python
def normalize(v: Sequence[float]) -> list[float]
```

Return the unit vector (same direction, magnitude 1).

```python
normalize([3, 4])            # → [0.6, 0.8]
normalize([0, 0, 5])         # → [0, 0, 1]
```

### angle()

```python
def angle(a: Sequence[float], b: Sequence[float]) -> float
```

Angle between two vectors in radians.

```python
import math
angle([1, 0], [0, 1])       # → 1.5707... (π/2 = 90°)
angle([1, 0], [1, 0])       # → 0.0 (same direction)
angle([1, 0], [-1, 0])      # → 3.1415... (π = 180°)
```

---

## Statistics

### mean()

```python
def mean(data: Sequence[float]) -> float
```

Arithmetic mean (average).

```python
mean([1, 2, 3, 4, 5])       # → 3.0
mean([10, 20, 30])           # → 20.0
```

### median()

```python
def median(data: Sequence[float]) -> float
```

Median value (middle value when sorted).

```python
median([1, 3, 5, 7, 9])          # → 5
median([1, 2, 3, 4])             # → 2.5 (average of middle two)
median([10, 5, 1, 8, 3])         # → 5
```

### variance()

```python
def variance(data: Sequence[float]) -> float
```

Population variance.

```python
variance([1, 2, 3, 4, 5])   # → 2.0
variance([10, 10, 10])      # → 0.0 (no variance)
```

### std()

```python
def std(data: Sequence[float]) -> float
```

Population standard deviation (square root of variance).

```python
std([1, 2, 3, 4, 5])        # → 1.4142... (√2)
std([10, 10, 10])            # → 0.0
```

---

## Number Theory

### gcd()

```python
def gcd(a: int, b: int) -> int
```

Greatest common divisor.

```python
gcd(12, 8)    # → 4
gcd(100, 75)  # → 25
gcd(17, 13)   # → 1 (coprime)
```

### lcm()

```python
def lcm(a: int, b: int) -> int
```

Least common multiple.

```python
lcm(4, 6)    # → 12
lcm(12, 8)   # → 24
lcm(7, 5)    # → 35
```

### is_prime()

```python
def is_prime(n: int) -> bool
```

Test if a number is prime.

```python
is_prime(2)    # → True
is_prime(17)   # → True
is_prime(4)    # → False
is_prime(1)    # → False
is_prime(997)  # → True
```

### fibonacci()

```python
def fibonacci(n: int) -> int
```

Compute the nth Fibonacci number (0-indexed: F(0)=0, F(1)=1).

```python
fibonacci(0)   # → 0
fibonacci(1)   # → 1
fibonacci(10)  # → 55
fibonacci(20)  # → 6765
fibonacci(50)  # → 12586269025
```
