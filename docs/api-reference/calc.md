# API Reference: calc()

The main computation function of Variable+.

---

## calc()

```python
def calc(
    expression: str,
    **variables: Any
) -> float | int | dict[str, float | int]
```

Evaluate a mathematical expression written in scientific notation.

### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `expression` | `str` | Mathematical expression using Variable+ notation |
| `**variables` | `Any` | Named variable values to substitute |

### Returns

- **`float` or `int`** — The computed result for simple expressions.
- **`dict[str, float | int]`** — A dictionary `{variable_name: result}` for assignment expressions (containing `=`).

### Raises

| Exception | When |
|-----------|------|
| `UnknownSymbolError` | Expression contains an unrecognized symbol |
| `InvalidExpressionError` | Expression has invalid syntax |
| `MissingVariableError` | A required variable was not provided |
| `SecurityError` | Expression contains forbidden operations |
| `EvaluationError` | Runtime error during evaluation (e.g., division by zero) |

### Examples

```python
from variableplus import calc

# Basic arithmetic
calc("2 + 3")                       # → 5
calc("10 × 5")                      # → 50
calc("100 ÷ 4")                     # → 25.0
calc("2³")                          # → 8

# With variables
calc("π × r²", r=5)                 # → 78.53981633974483
calc("√(a² + b²)", a=3, b=4)        # → 5.0
calc("m × v²", m=2, v=3)            # → 18

# Implicit multiplication
calc("2π")                           # → 6.283185307179586
calc("3x", x=5)                     # → 15
calc("2(3 + 4)")                    # → 14

# Assignment expressions
calc("F = m × a", m=10, a=9.8)      # → {'F': 98.0}
calc("E = ½ × m × v²", m=2, v=10)   # → {'E': 100.0}

# Functions
calc("sin(π ÷ 2)")                  # → 1.0
calc("log(1000)")                   # → 3.0 (base-10)
calc("ln(e)", e=2.718281828)         # → ~1.0

# Complex expressions
calc("(a + b)² - (a - b)²", a=5, b=3)  # → 60
calc("∛27")                          # → 3.0
calc("5!")                           # → 120
calc("50%")                          # → 0.5
calc("|x - y|", x=3, y=8)           # → 5
```

---

## show_translation()

```python
def show_translation(
    expression: str
) -> str
```

Show the Python code that Variable+ generates from an expression, without evaluating it.

### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `expression` | `str` | Mathematical expression to translate |

### Returns

**`str`** — The equivalent Python expression string.

### Examples

```python
from variableplus import show_translation

show_translation("π × r²")
# → "math.pi * r ** 2"

show_translation("√(a² + b²)")
# → "math.sqrt(a ** 2 + b ** 2)"

show_translation("F = m × a")
# → "m * a"  (also prints "Assignment: F")

show_translation("sin(θ) + cos(θ)")
# → "math.sin(θ) + math.cos(θ)"

show_translation("½ × m × v²")
# → "(1/2) * m * v ** 2"

show_translation("5!")
# → "math.factorial(5)"
```

### When to Use

- **Debugging** — Understanding why your expression gives an unexpected result.
- **Learning** — Seeing how mathematical notation maps to Python.
- **Validation** — Confirming the tokenizer/translator interprets your expression correctly.
- **Performance analysis** — Checking the generated code for efficiency.

---

## Low-Level API

For advanced usage, you can call each pipeline stage separately:

### tokenize()

```python
from variableplus.core import tokenize, Token, TokenType

tokens: list[Token] = tokenize("π × r²")
for token in tokens:
    print(f"{token.type}: {token.value} at position {token.position}")
```

### translate()

```python
from variableplus.core import translate

python_expr, assignment_var = translate(tokens)
# python_expr: "math.pi * r ** 2"
# assignment_var: None (or "F" for assignment expressions)
```

### evaluate()

```python
from variableplus.core import evaluate

result = evaluate("math.pi * r ** 2", {"r": 5})
# result: 78.53981633974483
```

> **Warning:** `evaluate()` operates on Python expressions, not Variable+ expressions. Always pass the output of `translate()`, not raw user input.
