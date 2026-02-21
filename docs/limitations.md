# Limitations & Workarounds

A comprehensive list of known limitations in Variable+ and how to work around them.

---

## Expression Language Limitations

### 1. Single-Line Expressions Only

Variable+ processes one expression per `calc()` call. Multi-line expressions, statements, or code blocks are not supported.

**Limitation:**
```python
# Cannot do this:
calc("""
x = 5
y = x + 3
result = x * y
""")
```

**Workaround:**
```python
x = 5
y = calc("x + 3", x=x)        # → 8
result = calc("x × y", x=x, y=y)  # → 40
```

### 2. No Symbolic Algebra

Variable+ evaluates expressions numerically, not symbolically. It cannot simplify, factor, or manipulate algebraic expressions.

**Limitation:**
```python
# Cannot simplify: (x+1)² → x² + 2x + 1
# Cannot factor: x² - 1 → (x-1)(x+1)
# Cannot differentiate: d/dx(x³) → 3x²
```

**Workaround:** Use SymPy for symbolic mathematics:
```python
import sympy
x = sympy.Symbol('x')
sympy.expand((x + 1)**2)  # → x² + 2x + 1
```

### 3. No Conditional Expressions

`if/else` and ternary expressions are not supported.

**Limitation:**
```python
calc("x if x > 0 else -x")  # Not supported
```

**Workaround:**
```python
# Use abs() for this specific case:
calc("abs(x)", x=-5)  # → 5

# Or handle in Python:
x = 5
result = calc("x²", x=x) if x > 0 else calc("-x²", x=x)
```

### 4. No Loops or Iteration in Expressions

For loops, while loops, and list comprehensions are not available inside `calc()`.

**Workaround:** Use `sigma()` and `product()`:
```python
from variableplus import sigma, product

# Instead of: sum(i**2 for i in range(1, 11))
sigma(1, 10, lambda i: i**2)  # → 385
```

### 5. No String Operations

Variable+ only handles numeric computation. String manipulation is not supported.

### 6. No Multi-Character Superscripts

Superscript notation only works for single digits (²⁰⁻⁹). Multi-digit exponents require caret notation.

**Limitation:**
```python
calc("x¹²")   # Interpreted as x**1 * 2 (wrong!)
```

**Workaround:**
```python
calc("x^12", x=2)    # → 4096 (correct)
calc("x^(2n+1)", x=2, n=3)  # → 128
```

---

## Solver Limitations

### 7. Only Linear and Quadratic Equations

The `solve()` function only handles degree-1 and degree-2 polynomial equations. Higher-degree polynomials and transcendental equations are not supported.

**Limitation:**
```python
solve("x³ - 6x² + 11x - 6 = 0")   # Cubic → incorrect results
solve("sin(x) = 0.5")               # Transcendental → not supported
solve("e^x = 10")                    # Exponential → not supported
```

**Workaround for cubics:** Use SciPy:
```python
import numpy as np
np.roots([1, -6, 11, -6])  # → [3, 2, 1]
```

### 8. No Systems of Equations

Cannot solve systems like `2x + y = 5` and `x - y = 1` simultaneously.

**Workaround:**
```python
import numpy as np
A = np.array([[2, 1], [1, -1]])
b = np.array([5, 1])
np.linalg.solve(A, b)  # → [2, 1]
```

### 9. Numerical Coefficient Extraction

The solver extracts coefficients numerically (evaluating at sample points). This means:
- Very large or very small coefficients may lose precision.
- The equation must be valid Python after tokenization/translation.
- Non-polynomial terms (nested radicals, transcendentals) produce wrong coefficients.

---

## LaTeX Limitations

### 10. No LaTeX Environments

`\begin{equation}`, `\begin{align}`, `\begin{cases}` etc. are not supported.

**Workaround:** Extract the expression content only:
```python
# Instead of: \begin{equation} E = mc^2 \end{equation}
calc_latex(r"E = m \times c^2", m=1, c=299792458)
```

### 11. No Matrices

`\begin{pmatrix}`, `\begin{bmatrix}`, etc. are not supported.

### 12. No Integral/Limit Notation

`\int`, `\lim`, `\sum_{i=0}^{n}` with bound notation are not supported.

**Workaround:** Use the Python API:
```python
from variableplus import sigma
sigma(0, 10, lambda i: i**2)  # Instead of \sum_{i=0}^{10} i^2
```

### 13. Unknown LaTeX Commands

Unrecognized `\command` names have their backslash stripped. This usually works but may produce unexpected results with complex LaTeX.

---

## Unit Limitations

### 14. No Compound Derived Units

Cannot compute with units like `kg⋅m/s²` (Newtons), `kg/m³` (density), etc.

**Limitation:**
```python
calc_units("5kg × 10m/s²")  # Not supported
```

**Workaround:** Compute numerically:
```python
calc("F = m × a", m=5, a=10)  # → {'F': 50}
# (you know the result is in Newtons)
```

### 15. No Unit Multiplication/Division

`5m × 3m` does not produce `15m²`. Only addition/subtraction of compatible units and direct conversion are supported.

### 16. US Measurements Only

- Gallon = US gallon (3.785 L), not Imperial (4.546 L)
- Fluid ounce = US fl oz (29.57 mL), not Imperial (28.41 mL)
- Cup = US cup (236.6 mL)

### 17. Binary Data Units

Data units use binary prefixes: 1 KB = 1024 B, not 1000 B. This follows the traditional computing convention, not the IEC standard (KiB).

---

## Tokenizer / Parser Limitations

### 18. Ambiguous Implicit Multiplication

In rare edge cases, implicit multiplication rules may produce unexpected results.

**Potential issues:**
```python
# "2e3" — is this 2 × e × 3 or 2000 (scientific notation)?
# Answer: scientific notation wins (parsed as number 2000)

# "sin2" — is this sin(2) or variable sin2?
# Answer: sin is a function, 2 is its argument → sin(2)
```

### 19. Constants Override Variables

`π`, `τ`, and `φ` are constants and cannot be used as variable names. Other Greek letters are fine.

**Limitation:**
```python
calc("π + 1", **{"π": 5})  # Still uses math.pi (3.14...), not 5
```

**Workaround:** Use a different variable name or the `e` constant (which CAN be overridden since v0.5):
```python
calc("e + 1", e=10)  # → 11 (overrides math.e)
```

### 20. No Custom Function Definitions

You cannot define new functions inside `calc()` expressions. All functions must be pre-registered.

**Workaround:** Use Python functions that call `calc()`:
```python
def my_formula(x, y):
    return calc("√(x² + y²) + x × y", x=x, y=y)
```

---

## Performance Limitations

### 21. Not Designed for High-Performance Computing

Each `calc()` call goes through tokenization, translation, AST parsing, security validation, and evaluation. This overhead makes it unsuitable for tight loops with millions of iterations.

**Benchmark:** A single `calc()` call takes approximately 0.1-0.5ms. For comparison, a raw Python expression takes ~0.001ms.

**Workaround for performance-critical code:**
```python
# Instead of:
for i in range(1000000):
    result = calc("x² + 2x + 1", x=i)  # Slow

# Use show_translation() once, then eval directly:
import math
for i in range(1000000):
    result = i**2 + 2*i + 1  # Fast
```

### 22. No Caching/Memoization

Each call re-tokenizes and re-translates the expression. If you call `calc("π × r²", r=5)` multiple times, the tokenization and translation are repeated each time.

**Workaround:** Cache the translation manually:
```python
from variableplus.core import tokenize, translate, evaluate

# Translate once
tokens = tokenize("π × r²")
python_expr, _ = translate(tokens)

# Evaluate many times
for r in range(1, 100):
    result = evaluate(python_expr, {"r": r})
```

---

## Platform Limitations

### 23. Python 3.11+ Required

Variable+ uses modern Python syntax features:
- `type[X]` syntax (PEP 585)
- `X | Y` union types (PEP 604)
- `match` expressions may be used in future

Python 3.10 and below will raise `SyntaxError` on import.

### 24. Unicode Support Required

Variable+ uses Unicode characters extensively. Environments that don't support UTF-8 (some CI systems, old terminals, certain Windows command prompts) may display symbols incorrectly.

**Workaround:** Use ASCII alternatives:
```python
calc("pi * r^2", r=5)  # Instead of calc("π × r²", r=5)
```

### 25. No Thread-Local SymbolMapper Override

The `SymbolMapper` is a global singleton. You cannot have different symbol tables in different threads. All threads share the same symbol definitions.
