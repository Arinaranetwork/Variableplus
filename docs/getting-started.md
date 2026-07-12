# Getting Started

This guide walks you through installing Variable+, running your first calculations, and understanding the basic concepts.

---

## Installation

### From PyPI (Recommended)

```bash
pip install variableplus
```

### From Source

```bash
git clone https://github.com/arinaranetwork-cloud/Variableplus
cd variableplus
pip install -e .
```

### Development Installation

```bash
git clone https://github.com/arinaranetwork-cloud/Variableplus
cd variableplus
pip install -e ".[dev]"
```

This installs development dependencies: `pytest`, `mypy`, `ruff`.

### Requirements

- **Python 3.11 or higher** (uses modern type syntax like `type[X]`, `X | Y`)
- No external runtime dependencies — only Python's standard library (`math`, `ast`, `json`, `re`, `threading`)

### Verify Installation

```python
import variableplus
print(variableplus.__version__)  # Should print "0.5.0"
```

---

## Your First Calculation

### Basic Usage

The primary function is `calc()`. It takes a mathematical expression string and optional variable values:

```python
from variableplus import calc

# Simple arithmetic
calc("2 + 3")           # → 5
calc("10 × 5")          # → 50
calc("100 ÷ 4")         # → 25.0

# With variables
calc("π × r²", r=5)     # → 78.53981633974483
calc("m × v²", m=2, v=3) # → 18
```

### How to Type Unicode Symbols

You don't need a special keyboard. There are several ways to input Unicode math symbols:

| Method | How |
|--------|-----|
| **Copy-paste** | Copy from this documentation or a Unicode table |
| **Windows** | Win+. (emoji picker), search "pi" or "multiply" |
| **macOS** | Edit → Emoji & Symbols (Ctrl+Cmd+Space) |
| **VS Code** | Install "Unicode Latex" extension, type `\pi` + Tab |
| **Python string** | Use escape: `"\u03c0"` for π, `"\u00d7"` for × |
| **ASCII fallback** | Use `pi` instead of `π`, `^2` instead of `²`, `*` instead of `×` |

### ASCII Alternatives

Variable+ supports ASCII alternatives for all common symbols:

```python
# These are equivalent:
calc("π × r²", r=5)       # Unicode
calc("pi * r^2", r=5)     # ASCII fallback

# More equivalents:
calc("√(16)")              # → 4.0
calc("sqrt(16)")           # → 4.0  (using function name)

calc("10 ÷ 3")            # → 3.333...
calc("10 / 3")             # → 3.333...
```

---

## Variables

Variables are passed as keyword arguments to `calc()`:

```python
# Single variable
calc("2x + 1", x=5)       # → 11

# Multiple variables
calc("a² + b² + c²", a=1, b=2, c=3)  # → 14

# Greek letter variables
calc("F = m × a", m=10, a=9.8)  # → {'F': 98.0}

# Variable reuse
calc("x² + 2x + 1", x=3)  # → 16
```

### Variable Names

Valid variable names follow Python identifier rules:
- Start with a letter (a-z, A-Z) or underscore
- Can contain letters, digits, and underscores
- Greek letters (α, β, θ, etc.) are valid identifiers
- Case-sensitive (`x` and `X` are different variables)

```python
calc("θ + φ", θ=1.57, φ=0.78)   # Greek letters as variables
calc("x_1 + x_2", x_1=3, x_2=7) # Subscript-style naming
```

---

## Assignment Expressions

When an expression contains `=`, Variable+ returns a dictionary:

```python
calc("F = m × a", m=10, a=9.8)
# → {'F': 98.0}

calc("E = ½ × m × v²", m=2, v=10)
# → {'E': 100.0}

calc("r = √(x² + y²)", x=3, y=4)
# → {'r': 5.0}
```

This is useful for named formula evaluation — the key is the left-hand variable name, and the value is the computed result.

---

## Implicit Multiplication

Variable+ automatically inserts multiplication where mathematically expected:

```python
# Number × constant
calc("2π")                      # → 6.283... (same as 2 * π)

# Number × variable  
calc("3x", x=5)                 # → 15

# Number × parenthesis
calc("2(3 + 4)")                # → 14

# Parenthesis × parenthesis
calc("(2 + 3)(4 + 1)")          # → 25

# Variable × constant
calc("rπ", r=2)                 # → 6.283... (r * π)
```

---

## Functions

Variable+ supports mathematical functions with two syntax styles:

```python
# Prefix notation (Unicode)
calc("√x", x=25)               # → 5.0
calc("√(a² + b²)", a=3, b=4)   # → 5.0

# Function call notation
calc("sin(π ÷ 2)")             # → 1.0
calc("cos(0)")                  # → 1.0
calc("log(100)")                # → 2.0
calc("ln(e)", e=2.718281828)    # → ~1.0
```

---

## The REPL (Interactive Mode)

Variable+ includes an interactive calculator. Launch it with:

```bash
python -m variableplus.repl
# or if installed:
vplus
```

### REPL Commands

| Command | Description |
|---------|-------------|
| `:help` | Show help message |
| `:vars` | List all stored variables |
| `:show <expr>` | Show Python translation without evaluating |
| `:quit` or `:q` | Exit the REPL |

### REPL Session Example

```
Variable+ v0.5.0 - Interactive Calculator
Type :help for commands, :quit to exit

vplus> 2π
6.283185307179586

vplus> r = 5
r = 5

vplus> π × r²
78.53981633974483

vplus> :show √(a² + b²)
Translation: math.sqrt(a ** 2 + b ** 2)

vplus> :vars
Variables:
  r = 5

vplus> :quit
```

### Interactive Variable Prompting

If you use a variable that hasn't been defined, the REPL will ask you for its value:

```
vplus> F = m × a
Missing variable 'm'. Enter value: 10
Missing variable 'a'. Enter value: 9.8
F = 98.0
```

---

## Seeing the Translation

Use `show_translation()` to see what Python code Variable+ generates:

```python
from variableplus import show_translation

show_translation("π × r²")
# → "math.pi * r ** 2"

show_translation("√(a² + b²)")
# → "math.sqrt(a ** 2 + b ** 2)"

show_translation("F = m × a")
# → "F = m * a"
```

This is invaluable for debugging and understanding how Variable+ interprets your expressions.

---

## Error Handling

Variable+ provides informative error messages:

```python
from variableplus import calc
from variableplus.errors import MissingVariableError, UnknownSymbolError

# Missing variable
try:
    calc("x + 1")
except MissingVariableError as e:
    print(e)  # "Missing variable 'x' in expression: x + 1"

# Unknown symbol
try:
    calc("2 ∆ 3")
except UnknownSymbolError as e:
    print(e)  # "Unknown symbol '∆' at position 2"
```

See [Error Handling](api-reference/errors.md) for the complete error class reference.

---

## What's Next?

- **[Core Concepts](core-concepts.md)** — Understand the tokenizer → translator → evaluator pipeline
- **[Symbols Reference](symbols-reference.md)** — Complete list of every supported symbol
- **[API Reference](api-reference/calc.md)** — Detailed `calc()` documentation
- **[Equation Solver](api-reference/solver.md)** — Solve linear and quadratic equations
- **[LaTeX Input](api-reference/latex.md)** — Calculate from LaTeX notation
- **[Unit Conversion](api-reference/units.md)** — Convert between 100+ physical units
- **[Real-World Examples](real-world-examples.md)** — Practical applications in physics, engineering, chemistry, and more
