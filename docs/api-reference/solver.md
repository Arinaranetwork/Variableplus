# API Reference: solve()

Solve linear and quadratic equations using algebraic methods with Variable+ notation support.

---

## solve()

```python
def solve(
    expression: str,
    var: str | None = None,
    **constants: Any
) -> float | int | list[float | int | complex]
```

Solve an equation for a specified variable.

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `expression` | `str` | (required) | Equation with `=` sign, using Variable+ notation |
| `var` | `str \| None` | `None` | Variable to solve for. Auto-detected if omitted |
| `**constants` | `Any` | — | Known constant values to substitute |

### Returns

- **`float` or `int`** — For linear equations (single solution).
- **`list[float | int | complex]`** — For quadratic equations (one or two solutions).
  - Two real roots: `[x1, x2]` sorted descending.
  - One repeated root: `[x]`.
  - Complex roots: `[complex1, complex2]`.

### Raises

| Exception | When |
|-----------|------|
| `InvalidExpressionError` | No `=` sign, no variables found, or multiple unknown variables |
| `EvaluationError` | Equation cannot be solved (inconsistent, infinite solutions) |

### How It Works

The solver uses a **numerical coefficient extraction** strategy:

1. **Parse** — Splits the equation at `=` into left-hand side (LHS) and right-hand side (RHS).
2. **Combine** — Creates `f(x) = LHS - RHS` so the equation becomes `f(x) = 0`.
3. **Both sides go through the full Variable+ pipeline** (tokenize → translate → evaluate).
4. **Extract coefficients** — Evaluates `f(x)` at sample points:
   - **Linear:** Evaluates at x=0 and x=1 to get coefficients `a` and `b` in `ax + b = 0`.
   - **Quadratic:** Evaluates at x=0, x=1, and x=-1 to get `a`, `b`, `c` in `ax² + bx + c = 0`.
5. **Solve analytically** — Uses `x = -b/a` (linear) or the quadratic formula (quadratic).

### Examples

#### Linear Equations

```python
from variableplus import solve

# Basic linear
solve("2x + 3 = 7")          # → 2
solve("3x - 9 = 0")          # → 3
solve("10 = 2x + 4")         # → 3 (variable on RHS)

# Unicode operators
solve("2 × x + 3 = 7")       # → 2
solve("x ÷ 2 = 5")           # → 10

# Fractional results
solve("4x = 3")              # → 0.75
solve("3x + 1 = 0")          # → -0.333...
```

#### Quadratic Equations

```python
# Two distinct real roots
solve("x² + 2x - 3 = 0")     # → [1, -3]
solve("x² - 5x + 6 = 0")     # → [3, 2]

# One repeated root (discriminant = 0)
solve("x² - 4x + 4 = 0")     # → [2]

# Complex roots (discriminant < 0)
solve("x² + 1 = 0")          # → [(0+1j), (0-1j)]
solve("x² + 2x + 5 = 0")    # → [(-1+2j), (-1-2j)]

# Unicode superscript
solve("x² − 5 × x + 6 = 0") # → [3, 2]
```

#### With Constants

```python
# Substitute known values, solve for unknown
solve("a × x + b = c", "x", a=2, b=3, c=7)    # → 2
solve("F = m × a", "a", F=100, m=10)           # → 10
solve("v² = u² + 2 × a × s", "a", v=20, u=0, s=200)  # → 1.0
```

### Auto-Detection of Solve Variable

When `var` is not specified, the solver automatically detects the unknown:

```python
solve("2x + 3 = 7")          # Detects "x" as the unknown
solve("5y - 10 = 0")         # Detects "y" as the unknown
solve("3θ = π")              # Detects "θ" as the unknown
```

The auto-detection excludes known function names (`sin`, `cos`, `log`, etc.) and constant names (`pi`, `tau`, etc.) from the candidate list.

If multiple unknowns are found, an error is raised:

```python
solve("x + y = 10")
# InvalidExpressionError: Multiple variables found: x, y.
# Specify which to solve: solve(expr, 'x')
```

### Limitations

- **Equation degree:** Only linear and quadratic equations are supported. Cubic, quartic, and higher-degree equations will give incorrect results.
- **Non-polynomial:** Transcendental equations like `sin(x) = 0.5` are not supported.
- **Numerical precision:** Results use floating-point arithmetic, so very large or very small coefficients may lose precision.
- **Single equation:** Cannot solve systems of equations.
