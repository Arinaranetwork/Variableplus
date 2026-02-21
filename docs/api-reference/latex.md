# API Reference: LaTeX Input

Convert LaTeX mathematical notation to Variable+ expressions and evaluate them directly.

---

## from_latex()

```python
def from_latex(latex: str) -> str
```

Convert a LaTeX math string to a Variable+ expression string.

### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `latex` | `str` | LaTeX math expression (with or without `$` delimiters) |

### Returns

**`str`** — Equivalent Variable+ expression.

### Supported LaTeX Commands

#### Fractions

| LaTeX | Variable+ |
|-------|-----------|
| `\frac{a}{b}` | `(a) ÷ (b)` |
| `\frac{x+1}{x-1}` | `(x+1) ÷ (x-1)` |
| `\frac{\frac{a}{b}}{c}` | `((a) ÷ (b)) ÷ (c)` (nested) |

#### Roots

| LaTeX | Variable+ |
|-------|-----------|
| `\sqrt{x}` | `√(x)` |
| `\sqrt{a^2+b^2}` | `√(a^2+b^2)` |
| `\sqrt[3]{x}` | `∛(x)` |
| `\sqrt[4]{x}` | `∜(x)` |
| `\sqrt[n]{x}` | `(x)^(1/n)` |

#### Powers

| LaTeX | Variable+ |
|-------|-----------|
| `x^2` | `x^2` (single digit, unchanged) |
| `x^{2n+1}` | `x^(2n+1)` (multi-char exponent) |
| `x^{-1}` | `x^(-1)` |

#### Constants

| LaTeX | Variable+ |
|-------|-----------|
| `\pi` | `π` |
| `\tau` | `τ` |
| `\phi` / `\varphi` | `φ` |
| `\infty` / `\inf` | `∞` |

#### Greek Letters

| LaTeX | Variable+ | | LaTeX | Variable+ |
|-------|-----------|---|-------|-----------|
| `\alpha` | `α` | | `\Alpha` | (not standard in LaTeX) |
| `\beta` | `β` | | `\Gamma` | `Γ` |
| `\gamma` | `γ` | | `\Delta` | `Δ` |
| `\delta` | `δ` | | `\Theta` | `Θ` |
| `\epsilon` / `\varepsilon` | `ε` | | `\Lambda` | `Λ` |
| `\zeta` | `ζ` | | `\Xi` | `Ξ` |
| `\eta` | `η` | | `\Pi` | `Π` |
| `\theta` / `\vartheta` | `θ` / `ϑ` | | `\Sigma` | `Σ` |
| `\iota` | `ι` | | `\Phi` | `Φ` |
| `\kappa` | `κ` | | `\Psi` | `Ψ` |
| `\lambda` | `λ` | | `\Omega` | `Ω` |
| `\mu` | `μ` | | | |
| `\nu` | `ν` | | | |
| `\xi` | `ξ` | | | |
| `\rho` | `ρ` | | | |
| `\sigma` | `σ` | | | |
| `\upsilon` | `υ` | | | |
| `\chi` | `χ` | | | |
| `\psi` | `ψ` | | | |
| `\omega` | `ω` | | | |

#### Operators

| LaTeX | Variable+ |
|-------|-----------|
| `\times` | `×` |
| `\cdot` | `×` |
| `\div` | `÷` |
| `\pm` | `±` |
| `\neq` | `≠` |
| `\leq` / `\le` | `≤` |
| `\geq` / `\ge` | `≥` |

#### Trigonometric Functions

| LaTeX | Variable+ |
|-------|-----------|
| `\sin` | `sin` |
| `\cos` | `cos` |
| `\tan` | `tan` |
| `\sec` | `sec` |
| `\csc` | `csc` |
| `\cot` | `cot` |
| `\arcsin` | `asin` |
| `\arccos` | `acos` |
| `\arctan` | `atan` |
| `\sinh` | `sinh` |
| `\cosh` | `cosh` |
| `\tanh` | `tanh` |

#### Other Functions

| LaTeX | Variable+ |
|-------|-----------|
| `\log` | `log` |
| `\ln` | `ln` |
| `\exp` | `exp` |
| `\abs` | `abs` |

#### Special Syntax

| LaTeX | Handling |
|-------|----------|
| `\left( ... \right)` | Stripped to `( ... )` |
| `$...$` | Dollar signs stripped |
| `$$...$$` | Double dollar signs stripped |

### Examples

```python
from variableplus import from_latex

from_latex(r"\frac{a+b}{c-d}")        # → "(a+b) ÷ (c-d)"
from_latex(r"\sqrt{x^2 + y^2}")       # → "√(x^2 + y^2)"
from_latex(r"\pi r^2")                # → "π r^2"
from_latex(r"x^{2n+1}")              # → "x^(2n+1)"
from_latex(r"\sin(\theta) + \cos(\theta)")  # → "sin(θ) + cos(θ)"
from_latex(r"\frac{\sqrt{a}}{b}")     # → "(√(a)) ÷ (b)"
from_latex(r"$\pi$")                  # → "π"
from_latex(r"\frac{1}{2} \times x")   # → "(1) ÷ (2) × x"
```

---

## calc_latex()

```python
def calc_latex(
    latex: str,
    **variables: Any
) -> float | int | dict[str, float | int]
```

Convert a LaTeX expression and compute the result in one call.

### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `latex` | `str` | LaTeX math expression |
| `**variables` | `Any` | Variable values to substitute |

### Returns

Same as `calc()` — numeric result or assignment dictionary.

### Examples

```python
from variableplus import calc_latex

# Circle area
calc_latex(r"\pi r^2", r=5)
# → 78.53981633974483

# Fraction calculation
calc_latex(r"\frac{a+b}{c-d}", a=10, b=20, c=8, d=3)
# → 6.0

# Pythagorean distance
calc_latex(r"\sqrt{a^2 + b^2}", a=3, b=4)
# → 5.0

# Half of something
calc_latex(r"\frac{1}{2} \times 100")
# → 50.0

# Nested fraction
calc_latex(r"\frac{\frac{a}{b}}{c}", a=12, b=3, c=2)
# → 2.0

# Trig with degrees conversion
calc_latex(r"\sin(rad(30))")
# → 0.5 (approximately)
```

### Typical Workflow

1. Copy LaTeX from a paper, textbook, or Overleaf.
2. Pass it to `calc_latex()` with variable values.
3. Get the numeric result.

```python
# From a physics paper:
# "The kinetic energy is $E_k = \frac{1}{2}mv^2$"
calc_latex(r"\frac{1}{2} \times m \times v^2", m=2, v=10)
# → 100.0
```

### Limitations

- **No LaTeX environments:** `\begin{equation}`, `\begin{align}`, etc. are not supported. Extract the expression content only.
- **No matrices:** `\begin{pmatrix}` and similar constructs are not supported.
- **No limits/integrals:** `\lim`, `\int`, `\sum` with subscript/superscript bounds are not supported (use `sigma()` from the Python API instead).
- **One expression:** Multi-line or multi-expression LaTeX is not supported.
- **Unknown commands:** Unrecognized `\command` names have their backslash stripped (e.g., `\foo` becomes `foo`).
