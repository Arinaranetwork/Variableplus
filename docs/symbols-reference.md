# Symbols Reference

Complete reference of every symbol, constant, operator, function, and special character supported by Variable+.

All symbols are defined in `variableplus/symbols/table.json` and loaded by the `SymbolMapper` at runtime.

---

## Constants

Constants are replaced with their numeric values during tokenization.

| Symbol | Alias | Value | Description |
|--------|-------|-------|-------------|
| `π` | `pi` | `3.141592653589793` | Pi — ratio of circumference to diameter |
| `τ` | `tau` | `6.283185307179586` | Tau — 2π, full circle in radians |
| `φ` | — | `1.618033988749895` | Golden ratio (phi) |
| `∞` | `inf` | `math.inf` | Infinity |
| `ⅈ` | — | `1j` | Imaginary unit (Unicode variant) |
| `ⅉ` | — | `1j` | Imaginary unit (Unicode variant) |
| `e` | — | `2.718281828459045` | Euler's number (available as default variable) |

> **Note:** `e` is provided as a default name in the evaluator (value `math.e`), not as a symbol constant. This means you **can** override it by passing `e` as a variable: `calc("e + 1", e=10)` → `11`.

### Math Constants (Pre-computed)

These are defined in the `math_constants` section and available in domain contexts:

| Symbol | Value | Description |
|--------|-------|-------------|
| `√2` | `1.4142135623730951` | Square root of 2 |
| `√3` | `1.7320508075688772` | Square root of 3 |
| `√5` | `2.23606797749979` | Square root of 5 |
| `ln2` | `0.6931471805599453` | Natural logarithm of 2 |
| `ln10` | `2.302585092994046` | Natural logarithm of 10 |

### Physics Constants

These are available when using `calc_physics()` or `PhysicsDomain`:

| Symbol | Value | Unit | Description |
|--------|-------|------|-------------|
| `c` | `299,792,458` | m/s | Speed of light in vacuum |
| `G` | `6.67430 × 10⁻¹¹` | N⋅m²/kg² | Gravitational constant |
| `h` | `6.62607015 × 10⁻³⁴` | J⋅s | Planck constant |
| `ℏ` | `1.054571817 × 10⁻³⁴` | J⋅s | Reduced Planck constant (h/2π) |
| `kB` | `1.380649 × 10⁻²³` | J/K | Boltzmann constant |
| `NA` | `6.02214076 × 10²³` | 1/mol | Avogadro's number |
| `R` | `8.314462618` | J/(mol⋅K) | Universal gas constant |
| `ε₀` | `8.8541878128 × 10⁻¹²` | F/m | Vacuum permittivity |
| `μ₀` | `1.25663706212 × 10⁻⁶` | H/m | Vacuum permeability |
| `me` | `9.1093837015 × 10⁻³¹` | kg | Electron mass |
| `mp` | `1.67262192369 × 10⁻²⁷` | kg | Proton mass |
| `eV` | `1.602176634 × 10⁻¹⁹` | J | Electron volt |

---

## Operators

### Arithmetic Operators

| Symbol | ASCII | Python | Description |
|--------|-------|--------|-------------|
| `+` | `+` | `+` | Addition |
| `-` | `-` | `-` | Subtraction |
| `×` | `*` | `*` | Multiplication |
| `·` | `*` | `*` | Multiplication (middle dot) |
| `÷` | `/` | `/` | Division |
| `−` | `-` | `-` | Minus (Unicode) |

### Comparison Operators

| Symbol | ASCII | Python | Description |
|--------|-------|--------|-------------|
| `=` | `=` | Assignment | Equal (assignment in expressions) |
| `≠` | `!=` | `!=` | Not equal |
| `≤` | `<=` | `<=` | Less than or equal |
| `≥` | `>=` | `>=` | Greater than or equal |
| `≡` | `==` | `==` | Identical / equivalent |
| `<` | `<` | `<` | Less than |
| `>` | `>` | `>` | Greater than |

### Logical Operators

| Symbol | ASCII | Python | Description |
|--------|-------|--------|-------------|
| `∧` | `and` | `and` | Logical AND |
| `∨` | `or` | `or` | Logical OR |
| `¬` | `not` | `not` | Logical NOT |

### Special Operators

| Symbol | Description | Example |
|--------|-------------|---------|
| `%` | Percent (divides by 100) | `50%` → `0.5` |
| `!` | Factorial | `5!` → `120` |
| `^` | Power (ASCII alternative to superscript) | `x^2` → `x**2` |

---

## Superscript Powers

Superscript characters are converted to Python `**` power notation.

| Symbol | Python | Description |
|--------|--------|-------------|
| `⁰` | `**0` | Power of 0 |
| `¹` | `**1` | Power of 1 |
| `²` | `**2` | Power of 2 (squared) |
| `³` | `**3` | Power of 3 (cubed) |
| `⁴` | `**4` | Power of 4 |
| `⁵` | `**5` | Power of 5 |
| `⁶` | `**6` | Power of 6 |
| `⁷` | `**7` | Power of 7 |
| `⁸` | `**8` | Power of 8 |
| `⁹` | `**9` | Power of 9 |
| `⁺` | `**+` | Positive power prefix |
| `⁻` | `**-` | Negative power prefix |
| `ⁿ` | `**n` | Power of n (variable) |
| `ⁱ` | `**i` | Power of i (variable) |
| `ˣ` | `**x` | Power of x (variable) |

### Usage Examples

```python
calc("x²", x=5)         # → 25    (x**2)
calc("2³")               # → 8     (2**3)
calc("r⁴", r=3)          # → 81    (r**4)
calc("x⁻¹", x=2)        # → 0.5   (x**-1)
```

> **Note:** For multi-digit exponents, use caret notation: `x^12`, `x^(2n+1)`.

---

## Subscripts

Subscript characters are converted to underscored Python identifiers.

| Symbol | Python | Description |
|--------|--------|-------------|
| `₀` | `_0` | Subscript 0 |
| `₁` | `_1` | Subscript 1 |
| `₂` | `_2` | Subscript 2 |
| `₃` | `_3` | Subscript 3 |
| `₄` | `_4` | Subscript 4 |
| `₅` | `_5` | Subscript 5 |
| `₆` | `_6` | Subscript 6 |
| `₇` | `_7` | Subscript 7 |
| `₈` | `_8` | Subscript 8 |
| `₉` | `_9` | Subscript 9 |
| `ₐ` | `_a` | Subscript a |
| `ₑ` | `_e` | Subscript e |
| `ᵢ` | `_i` | Subscript i |
| `ₙ` | `_n` | Subscript n |
| `ₓ` | `_x` | Subscript x |

### Usage Examples

```python
calc("x₁ + x₂", x_1=3, x_2=7)  # → 10
calc("v₀ × t", v_0=10, t=5)     # → 50
```

---

## Unicode Fractions

Fraction characters are replaced with their decimal equivalents during tokenization.

| Symbol | Value | Decimal |
|--------|-------|---------|
| `½` | `1/2` | `0.5` |
| `⅓` | `1/3` | `0.333...` |
| `⅔` | `2/3` | `0.666...` |
| `¼` | `1/4` | `0.25` |
| `¾` | `3/4` | `0.75` |
| `⅕` | `1/5` | `0.2` |
| `⅖` | `2/5` | `0.4` |
| `⅗` | `3/5` | `0.6` |
| `⅘` | `4/5` | `0.8` |
| `⅙` | `1/6` | `0.166...` |
| `⅚` | `5/6` | `0.833...` |
| `⅐` | `1/7` | `0.142857...` |
| `⅛` | `1/8` | `0.125` |
| `⅜` | `3/8` | `0.375` |
| `⅝` | `5/8` | `0.625` |
| `⅞` | `7/8` | `0.875` |
| `⅑` | `1/9` | `0.111...` |
| `⅒` | `1/10` | `0.1` |

### Usage Examples

```python
calc("½ × 100")        # → 50.0
calc("¾ × π")          # → 2.356...
calc("E = ½ × m × v²", m=2, v=10)  # → {'E': 100.0}
```

---

## Functions

### Root Functions

| Symbol | Alias | Python | Description |
|--------|-------|--------|-------------|
| `√` | `sqrt` | `math.sqrt(x)` | Square root |
| `∛` | `cbrt` | `cbrt(x)` | Cube root |
| `∜` | `fourthrt` | `fourthrt(x)` | Fourth root |

```python
calc("√16")          # → 4.0
calc("∛27")          # → 3.0
calc("∜81")          # → 3.0
calc("√(x² + y²)", x=3, y=4)  # → 5.0
```

### Logarithmic Functions

| Name | Python | Description |
|------|--------|-------------|
| `log` | `math.log10(x)` | Common logarithm (base 10) |
| `ln` | `math.log(x)` | Natural logarithm (base e) |
| `lg` | `math.log2(x)` | Binary logarithm (base 2) |
| `exp` | `math.exp(x)` | Exponential function (eˣ) |

```python
calc("log(100)")     # → 2.0
calc("ln(e)", e=math.e)  # → 1.0
calc("lg(256)")      # → 8.0
calc("exp(1)")       # → 2.718281828...
```

### Trigonometric Functions

All trigonometric functions work in **radians**.

| Name | Python | Description |
|------|--------|-------------|
| `sin` | `math.sin(x)` | Sine |
| `cos` | `math.cos(x)` | Cosine |
| `tan` | `math.tan(x)` | Tangent |
| `sec` | `1/math.cos(x)` | Secant |
| `csc` | `1/math.sin(x)` | Cosecant |
| `cot` | `1/math.tan(x)` | Cotangent |

```python
calc("sin(π ÷ 2)")   # → 1.0
calc("cos(0)")        # → 1.0
calc("tan(π ÷ 4)")   # → ~1.0
calc("sec(0)")        # → 1.0
```

### Inverse Trigonometric Functions

| Name | Alias | Python | Description |
|------|-------|--------|-------------|
| `asin` | `arcsin` | `math.asin(x)` | Inverse sine |
| `acos` | `arccos` | `math.acos(x)` | Inverse cosine |
| `atan` | `arctan` | `math.atan(x)` | Inverse tangent |

```python
calc("asin(1)")      # → 1.5707... (π/2)
calc("arccos(0)")    # → 1.5707... (π/2)
calc("atan(1)")      # → 0.7853... (π/4)
```

### Hyperbolic Functions

| Name | Python | Description |
|------|--------|-------------|
| `sinh` | `math.sinh(x)` | Hyperbolic sine |
| `cosh` | `math.cosh(x)` | Hyperbolic cosine |
| `tanh` | `math.tanh(x)` | Hyperbolic tangent |

### Rounding and Sign Functions

| Name | Python | Description |
|------|--------|-------------|
| `abs` | `abs(x)` | Absolute value |
| `floor` | `math.floor(x)` | Floor (round down) |
| `ceil` | `math.ceil(x)` | Ceiling (round up) |
| `round` | `round(x)` | Round to nearest integer |
| `sign` | `sign(x)` | Sign function: returns -1, 0, or 1 |

```python
calc("abs(-5)")      # → 5
calc("floor(3.7)")   # → 3
calc("ceil(3.2)")    # → 4
calc("sign(-42)")    # → -1
```

### Angle Conversion Functions

| Name | Python | Description |
|------|--------|-------------|
| `deg` | `math.degrees(x)` | Radians to degrees |
| `rad` | `math.radians(x)` | Degrees to radians |

```python
calc("deg(π)")       # → 180.0
calc("rad(180)")     # → 3.14159...
```

---

## Greek Letters

All Greek letters are recognized as valid identifiers (variable names). They can be used in expressions just like regular variable names.

### Lowercase

| Symbol | Name | Unicode |
|--------|------|---------|
| `α` | alpha | U+03B1 |
| `β` | beta | U+03B2 |
| `γ` | gamma | U+03B3 |
| `δ` | delta | U+03B4 |
| `ε` | epsilon | U+03B5 |
| `ζ` | zeta | U+03B6 |
| `η` | eta | U+03B7 |
| `θ` | theta | U+03B8 |
| `ι` | iota | U+03B9 |
| `κ` | kappa | U+03BA |
| `λ` | lambda | U+03BB |
| `μ` | mu | U+03BC |
| `ν` | nu | U+03BD |
| `ξ` | xi | U+03BE |
| `ο` | omicron | U+03BF |
| `π` | pi | U+03C0 (⚠️ constant, maps to `math.pi`) |
| `ρ` | rho | U+03C1 |
| `σ` | sigma | U+03C3 |
| `τ` | tau | U+03C4 (⚠️ constant, maps to `2π`) |
| `υ` | upsilon | U+03C5 |
| `φ` | phi | U+03C6 (⚠️ constant, maps to golden ratio) |
| `χ` | chi | U+03C7 |
| `ψ` | psi | U+03C8 |
| `ω` | omega | U+03C9 |

### Uppercase

| Symbol | Name | Unicode |
|--------|------|---------|
| `Α` | Alpha | U+0391 |
| `Β` | Beta | U+0392 |
| `Γ` | Gamma | U+0393 |
| `Δ` | Delta | U+0394 |
| `Ε` | Epsilon | U+0395 |
| `Ζ` | Zeta | U+0396 |
| `Η` | Eta | U+0397 |
| `Θ` | Theta | U+0398 |
| `Ι` | Iota | U+0399 |
| `Κ` | Kappa | U+039A |
| `Λ` | Lambda | U+039B |
| `Μ` | Mu | U+039C |
| `Ν` | Nu | U+039D |
| `Ξ` | Xi | U+039E |
| `Ο` | Omicron | U+039F |
| `Π` | Pi | U+03A0 |
| `Ρ` | Rho | U+03A1 |
| `Σ` | Sigma | U+03A3 |
| `Τ` | Tau | U+03A4 |
| `Υ` | Upsilon | U+03A5 |
| `Φ` | Phi | U+03A6 |
| `Χ` | Chi | U+03A7 |
| `Ψ` | Psi | U+03A8 |
| `Ω` | Omega | U+03A9 |

### Variant Forms

| Symbol | Name | Unicode |
|--------|------|---------|
| `ϕ` | phi (variant) | U+03D5 |
| `ϑ` | theta (variant) | U+03D1 |
| `ϵ` | epsilon (variant) | U+03F5 |
| `ϱ` | rho (variant) | U+03F1 |
| `ς` | final sigma | U+03C2 |
| `ϖ` | pi (variant) | U+03D6 |

### Usage Examples

```python
calc("F = m × α", m=10, α=2.5)        # → {'F': 25.0}
calc("θ + φ")                           # θ is variable, φ is golden ratio
calc("Δx ÷ Δt", Δx=100, Δt=5)         # Uppercase Greek as variables
calc("ω × t", ω=2*3.14, t=0.5)        # Angular frequency
```

> **Warning:** `π`, `τ`, and `φ` are constants (mapped to numeric values). They cannot be used as variables. Other Greek letters like `α`, `β`, `θ`, `ω`, etc. are free to use as variables.

---

## Grouping Symbols

| Symbol | Python | Description |
|--------|--------|-------------|
| `(` | `(` | Open parenthesis |
| `)` | `)` | Close parenthesis |
| `[` | `[` | Open bracket |
| `]` | `]` | Close bracket |
| `{` | `{` | Open brace |
| `}` | `}` | Close brace |
| `\|...\|` | `abs(...)` | Absolute value bars |

### Absolute Value with Bars

```python
calc("|x|", x=-5)       # → 5
calc("|a - b|", a=3, b=8)  # → 5
```

---

## Evaluator-Level Names

These names are available in the evaluator namespace (not in `table.json`):

| Name | Value | Description |
|------|-------|-------------|
| `math` | Python `math` module | Full math module access |
| `abs` | `abs()` | Absolute value |
| `round` | `round()` | Rounding |
| `min` | `min()` | Minimum |
| `max` | `max()` | Maximum |
| `sum` | `sum()` | Summation |
| `pow` | `pow()` | Power |
| `sec` | `1/cos(x)` | Secant wrapper |
| `csc` | `1/sin(x)` | Cosecant wrapper |
| `cot` | `1/tan(x)` | Cotangent wrapper |
| `sign` | `sign(x)` | Sign function wrapper |
| `cbrt` | `x**(1/3)` | Cube root wrapper |
| `fourthrt` | `x**(1/4)` | Fourth root wrapper |
| `e` | `2.71828...` | Euler's number (overridable) |
| `i` | `1j` | Imaginary unit |
| `j` | `1j` | Imaginary unit (alt) |
| `True` | `True` | Boolean true |
| `False` | `False` | Boolean false |
