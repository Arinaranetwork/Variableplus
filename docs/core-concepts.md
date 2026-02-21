# Core Concepts

This document explains the internal architecture of Variable+ and how expressions flow through the computation pipeline.

---

## Architecture Overview

Variable+ processes expressions through a three-stage pipeline:

```
Input Expression          Tokens              Python String         Result
"π × r²"    →→→    [π, ×, r, ²]    →→→    "math.pi * r ** 2"   →→→   78.54
            Tokenizer           Translator              Evaluator
```

Each stage is independent and can be used separately via the low-level API:

```python
from variableplus.core import tokenize, translate, evaluate

tokens = tokenize("π × r²")          # Stage 1: Tokenize
python_expr, var = translate(tokens)  # Stage 2: Translate
result = evaluate(python_expr, {"r": 5})  # Stage 3: Evaluate
```

---

## Stage 1: Tokenizer

**Module:** `variableplus/core/tokenizer.py`

The tokenizer converts a raw input string into a sequence of `Token` objects. Each token has a type, value, and position.

### Token Types

| TokenType | Description | Examples |
|-----------|-------------|----------|
| `NUMBER` | Numeric literals | `42`, `3.14`, `1e-5` |
| `IDENTIFIER` | Variable names | `x`, `mass`, `θ` |
| `CONSTANT` | Mathematical constants | `π`, `τ`, `φ`, `∞` |
| `OPERATOR` | Arithmetic/comparison operators | `+`, `-`, `×`, `÷`, `≤` |
| `FUNCTION` | Mathematical functions | `√`, `sin`, `cos`, `log` |
| `POWER` | Superscript exponents | `²`, `³`, `⁴` |
| `SUBSCRIPT` | Subscript indices | `₀`, `₁`, `₂` |
| `FRACTION` | Unicode fractions | `½`, `⅓`, `¼` |
| `PERCENT` | Percent operator | `%` |
| `FACTORIAL` | Factorial operator | `!` |
| `LPAREN` / `RPAREN` | Parentheses | `(`, `)` |
| `ASSIGN` | Assignment operator | `=` |
| `MULTIPLY` | Implicit multiplication marker | (inserted automatically) |
| `CARET` | Caret power notation | `^` |

### Tokenization Process

1. **Skip whitespace** — Spaces are ignored.
2. **Try numbers** — Matches integers, floats, scientific notation (`1.5e-3`).
3. **Try constants** — Checks against the constants table (π, τ, φ, ∞).
4. **Try operators** — Matches Unicode and ASCII operators.
5. **Try functions** — Matches registered function names.
6. **Try powers** — Matches superscript characters.
7. **Try subscripts** — Matches subscript characters.
8. **Try fractions** — Matches Unicode fraction characters.
9. **Try percent** — Matches `%`.
10. **Try factorial** — Matches `!`.
11. **Try grouping** — Matches parentheses and absolute value bars.
12. **Try caret** — Matches `^` for power notation.
13. **Try identifiers** — Matches variable names (ASCII and Greek).
14. **Insert implicit multiplication** — Checks if `*` should be inserted between adjacent tokens.

### Implicit Multiplication Rules

The tokenizer automatically inserts a MULTIPLY token between adjacent tokens when mathematically expected. The rule fires when:

**Previous token is:** NUMBER, IDENTIFIER, RPAREN, CONSTANT, or FRACTION

**AND current token is:** NUMBER, IDENTIFIER, LPAREN, CONSTANT, FUNCTION, or FRACTION

Examples:
- `2π` → `2 * π`
- `3x` → `3 * x`
- `2(x+1)` → `2 * (x+1)`
- `(a)(b)` → `(a) * (b)`
- `x²y` → `x² * y`

### Token Priority

When multiple patterns could match at a position, the tokenizer checks in this fixed order:

1. Numbers (highest priority)
2. Constants
3. Multi-character operators
4. Functions
5. Superscripts
6. Subscripts
7. Fractions
8. Percent
9. Factorial
10. Grouping
11. Caret
12. Single-character operators
13. Greek letters
14. Identifiers (lowest priority)

This order matters. For example, `π` is checked as a constant before being checked as a Greek letter identifier, so it always maps to `math.pi`.

---

## Stage 2: Translator

**Module:** `variableplus/core/translator.py`

The translator converts the token sequence into a valid Python expression string.

### Translation Rules

| Token Type | Input | Output |
|-----------|-------|--------|
| CONSTANT `π` | `π` | `math.pi` |
| OPERATOR `×` | `×` | `*` |
| OPERATOR `÷` | `÷` | `/` |
| POWER `²` | `²` | `**2` |
| FUNCTION `√` | `√x` | `math.sqrt(x)` |
| FUNCTION `sin` | `sin(x)` | `math.sin(x)` |
| MULTIPLY | (implicit) | ` * ` |
| FRACTION `½` | `½` | `(1/2)` |
| PERCENT `%` | `50%` | `50 / 100` |
| FACTORIAL `!` | `5!` | `math.factorial(5)` |
| CARET `^` | `x^2` | `x**2` |
| ASSIGN `=` | `F = expr` | Extracts `F` as assignment variable |

### Function Processing

Functions are handled specially depending on the syntax used:

**Explicit parentheses:** `sin(x)` → `math.sin(x)` — content between `(` and `)` is processed recursively, handling nested parentheses and implicit multiplication.

**Prefix notation:** `√x` → `math.sqrt(x)` — the function consumes the next token as its argument and wraps it in parentheses. If a power follows the argument, it's included: `√x²` → `math.sqrt(x**2)`.

### Assignment Detection

When the translator encounters an `=` token, it splits the expression:
- **Left side:** Must be a single identifier (the variable name to assign)
- **Right side:** The expression to evaluate

```python
translate(tokenize("F = m × a"))
# Returns: ("m * a", "F")
#           ^ expression  ^ assignment variable
```

---

## Stage 3: Evaluator

**Module:** `variableplus/core/evaluator.py`

The evaluator safely executes the Python expression string using Python's `eval()` function, but with extensive security restrictions.

### Evaluation Process

1. **Parse** — The expression string is parsed into a Python AST (Abstract Syntax Tree) using `ast.parse()`.
2. **Security Check** — The `SafeNodeVisitor` walks the AST and rejects dangerous operations.
3. **Variable Check** — All names in the expression are checked against the allowed names whitelist and user-provided variables. Missing variables raise `MissingVariableError`.
4. **Execute** — The expression is evaluated with `eval()` using a restricted namespace that only contains allowed names and user variables.

### Execution Namespace

The evaluator constructs a namespace with:
- `__builtins__: {}` — All Python builtins are blocked
- `math` module — Full access to Python's math module
- Safe functions — `abs`, `round`, `min`, `max`, `sum`, `pow`, `sec`, `csc`, `cot`, `sign`, `cbrt`, `fourthrt`
- Constants — `e` (math.e), `i`/`j` (1j for complex numbers)
- User variables — Whatever the caller passes in

### Error Hierarchy

```
VariablePlusError (base)
├── UnknownSymbolError      (tokenizer stage)
├── InvalidExpressionError  (any stage)
├── MissingVariableError    (evaluator stage)
├── DomainMismatchError     (domain modules)
├── SecurityError           (evaluator stage)
└── EvaluationError         (evaluator stage)
```

---

## Symbol Resolution Flow

When Variable+ encounters a symbol like `π`, here's the complete resolution path:

```
Character "π" at position 0
    ↓
Tokenizer._try_constant()
    ↓ Checks SymbolMapper.is_constant("π") → True
    ↓ Gets SymbolMapper.get_constant("π") → "math.pi"
    ↓
Token(type=CONSTANT, value="math.pi", position=0)
    ↓
Translator._advance()
    ↓ Appends "math.pi" to result
    ↓
Python expression: "math.pi"
    ↓
Evaluator.evaluate("math.pi", {})
    ↓ Namespace includes math module
    ↓
Result: 3.141592653589793
```

---

## The SymbolMapper

**Module:** `variableplus/symbols/mapping.py`

The `SymbolMapper` is a singleton class that loads symbol definitions from `table.json` and provides lookup methods:

| Method | Purpose |
|--------|---------|
| `is_constant(char)` | Check if character is a known constant |
| `get_constant(char)` | Get Python equivalent of constant |
| `is_operator(char)` | Check if character is a known operator |
| `get_operator(char)` | Get Python equivalent of operator |
| `is_function(name)` | Check if name is a known function |
| `get_function(name)` | Get function info (name, type) |
| `get_power(char)` | Get power equivalent of superscript |
| `get_subscript(char)` | Get subscript equivalent |
| `get_fraction(char)` | Get fraction equivalent |
| `is_greek(char)` | Check if character is a Greek letter |

The mapper uses a thread-safe singleton pattern with double-check locking, so it's safe for use in multi-threaded applications.

---

## Data Flow Diagram

```
User Input: "E = ½ × m × v²"
                    │
                    ▼
┌───────────────────────────────┐
│         TOKENIZER             │
│                               │
│  Reads table.json via         │
│  SymbolMapper singleton       │
│                               │
│  Output tokens:               │
│  [E, =, ½, ×, m, ×, v, ²]   │
│  (with types and positions)   │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│         TRANSLATOR            │
│                               │
│  Token → Python string        │
│  Implicit multiplication      │
│  Assignment detection         │
│                               │
│  Output:                      │
│  expr = "(1/2) * m * v ** 2"  │
│  var = "E"                    │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│         EVALUATOR             │
│                               │
│  1. ast.parse(expr)           │
│  2. SafeNodeVisitor check     │
│  3. Variable validation       │
│  4. eval(expr, namespace)     │
│                               │
│  With m=2, v=10:              │
│  Result: {'E': 100.0}        │
└───────────────────────────────┘
```
