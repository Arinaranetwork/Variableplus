# Variable+ Documentation

**Variable+** is a symbolic computation layer for Python that lets you write mathematical expressions using scientific notation (π, √, ², ×) and execute them as valid Python code.

**Version:** 0.5.0 | **License:** Arinara Network License 1 | **Python:** ≥ 3.11

---

## Table of Contents

### Getting Started
- [Installation & Quick Start](getting-started.md) — Setup, first calculation, REPL usage

### Core Documentation
- [Core Concepts](core-concepts.md) — Architecture, pipeline, tokenization, translation, evaluation
- [Symbols Reference](symbols-reference.md) — Complete tables of every constant, operator, function, Greek letter, subscript, superscript, and fraction
- [Security Model](security.md) — Sandboxed evaluation, allowed operations, threat model

### API Reference
- [calc()](api-reference/calc.md) — Main calculation function, `show_translation()`, assignment expressions
- [solve()](api-reference/solver.md) — Linear and quadratic equation solver
- [LaTeX Input](api-reference/latex.md) — `from_latex()`, `calc_latex()` for LaTeX-to-computation
- [Unit Awareness](api-reference/units.md) — `convert()`, `calc_units()`, `list_units()` with 100+ units
- [Domain Modules](api-reference/domains.md) — `calc_math()`, `calc_physics()`, `calc_chem()` and domain classes
- [Advanced Math](api-reference/advanced.md) — Summation, product, combinatorics, vectors, statistics, number theory
- [Error Handling](api-reference/errors.md) — All exception classes with examples

### Guides
- [Real-World Examples](real-world-examples.md) — Practical use cases: physics, engineering, chemistry, finance, education
- [Limitations & Workarounds](limitations.md) — Known constraints, edge cases, and how to work around them

### Project
- [Changelog](../CHANGELOG.md) — Version history

---

## Quick Example

```python
from variableplus import calc, solve, convert, calc_latex

# Natural math notation
calc("π × r²", r=5)                      # → 78.54
calc("√(a² + b²)", a=3, b=4)             # → 5.0
calc("F = m × a", m=10, a=9.8)           # → {'F': 98.0}

# Solve equations
solve("2x + 3 = 7")                       # → 2
solve("x² + 2x - 3 = 0")                 # → [1, -3]

# LaTeX input
calc_latex(r"\frac{a+b}{c}", a=10, b=20, c=6)  # → 5.0

# Unit conversion
convert(100, "°F", "°C")                  # → 37.78
```
