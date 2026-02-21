# API Reference: Error Handling

All custom exceptions in Variable+ with descriptions, attributes, and examples.

---

## Exception Hierarchy

```
VariablePlusError (base)
├── UnknownSymbolError        ← Tokenizer
├── InvalidExpressionError    ← Any stage
├── MissingVariableError      ← Evaluator
├── DomainMismatchError       ← Domain modules
├── SecurityError             ← Evaluator
└── EvaluationError           ← Evaluator
```

All exceptions inherit from `VariablePlusError`, which inherits from Python's `Exception`.

---

## VariablePlusError

Base class for all Variable+ errors.

```python
from variableplus.errors import VariablePlusError

try:
    calc("some expression")
except VariablePlusError as e:
    # Catches any Variable+ error
    print(e)
```

### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `message` | `str` | Human-readable error description |
| `expression` | `str` | The expression that caused the error |

---

## UnknownSymbolError

Raised when the tokenizer encounters a character or symbol it doesn't recognize.

```python
from variableplus.errors import UnknownSymbolError

try:
    calc("2 ∆ 3")
except UnknownSymbolError as e:
    print(e)  # "Unknown symbol '∆' at position 2 in expression: 2 ∆ 3"
```

### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `symbol` | `str` | The unrecognized symbol |
| `position` | `int` | Character position in the expression |
| `expression` | `str` | The full expression |

### Common Causes
- Using a Unicode character not in `table.json`
- Typos in operator names
- Using symbols from other mathematical notation systems

---

## InvalidExpressionError

Raised when the expression has invalid syntax or structure.

```python
from variableplus.errors import InvalidExpressionError

try:
    calc("2 + + 3")
except InvalidExpressionError as e:
    print(e)
```

### Common Causes
- Unmatched parentheses: `calc("(2 + 3")`
- Empty expression: `calc("")`
- Invalid operator placement: `calc("+ 2 3")`
- Syntax errors in the generated Python

---

## MissingVariableError

Raised when the expression uses a variable that wasn't provided.

```python
from variableplus.errors import MissingVariableError

try:
    calc("x + y + z", x=1, y=2)  # z is missing
except MissingVariableError as e:
    print(e)  # "Missing variable 'z' in expression: x + y + z"
    print(e.variable)  # "z"
```

### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `variable` | `str` | The name of the missing variable |
| `expression` | `str` | The full expression |

### Note on the REPL
In the interactive REPL, `MissingVariableError` triggers an interactive prompt asking the user to provide the value, rather than raising an exception.

---

## DomainMismatchError

Raised when a domain-specific operation receives invalid input for that domain.

```python
from variableplus.errors import DomainMismatchError

# This might be raised if you try to use a physics formula
# with invalid parameters
```

---

## SecurityError

Raised when the expression tries to perform a forbidden operation.

```python
from variableplus.errors import SecurityError

try:
    calc("__import__('os').system('ls')")
except SecurityError as e:
    print(e)  # "Import statements are not allowed"
```

### Blocked Operations

| Operation | Example | Error Message |
|-----------|---------|---------------|
| Import | `import os` | "Import statements are not allowed" |
| Function definition | `def f(): pass` | "Function definitions are not allowed" |
| Class definition | `class X: pass` | "Class definitions are not allowed" |
| Lambda | `lambda x: x` | "Lambda expressions are not allowed" |
| Attribute access | `x.__class__` | "Access to '__class__' is not allowed" |
| Exec | `exec('code')` | "Exec statements are not allowed" |

### Forbidden Attributes

The following attribute names are always blocked:

`__builtins__`, `__class__`, `__subclasses__`, `__bases__`, `__mro__`, `__globals__`, `__code__`, `__import__`, `__getattr__`, `__setattr__`, `__delattr__`, `__dict__`

---

## EvaluationError

Raised when the expression is syntactically valid but fails at runtime.

```python
from variableplus.errors import EvaluationError

try:
    calc("1 ÷ 0")
except EvaluationError as e:
    print(e)  # Division by zero error

try:
    calc("√(-1)")
except EvaluationError as e:
    print(e)  # Math domain error (negative square root)
```

### Common Causes
- Division by zero: `1 ÷ 0`
- Math domain errors: `√(-1)`, `log(-5)`, `asin(2)`
- Overflow: extremely large numbers
- Type errors from invalid operations

---

## Best Practices

### Catching Specific Errors

```python
from variableplus import calc
from variableplus.errors import (
    MissingVariableError,
    SecurityError,
    EvaluationError,
    VariablePlusError,
)

def safe_calculate(expression, **variables):
    """Calculate with comprehensive error handling."""
    try:
        return calc(expression, **variables)
    except MissingVariableError as e:
        return f"Missing: {e.variable}"
    except SecurityError as e:
        return f"Security violation: {e}"
    except EvaluationError as e:
        return f"Evaluation error: {e}"
    except VariablePlusError as e:
        return f"Error: {e}"
```

### Error Hierarchy for `except` Ordering

Always catch specific errors before general ones:

```python
try:
    result = calc(expr, **vars)
except MissingVariableError:
    # Handle missing variables first (most common)
    ...
except SecurityError:
    # Then security violations
    ...
except VariablePlusError:
    # Catch-all for any Variable+ error
    ...
```
