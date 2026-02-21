# API Reference: Domain Modules

Domain-specific calculation functions with pre-loaded constants and specialized formulas.

---

## Overview

Variable+ provides three domain modules, each with:
1. A **domain class** containing formulas as string constants and static methods for common calculations.
2. A **`calc_*()` function** that wraps `calc()` with domain-specific constants pre-loaded.

```python
from variableplus import calc_math, calc_physics, calc_chem
from variableplus.domains import MathDomain, PhysicsDomain, ChemistryDomain
```

---

## MathDomain

### calc_math()

```python
def calc_math(expression: str, **variables: Any) -> float | int | dict
```

Evaluates expressions in a math context. Functionally equivalent to `calc()` — exists for API consistency with other domains.

### Formulas (String Constants)

| Name | Formula | Description |
|------|---------|-------------|
| `circle_area` | `"π × r²"` | Area of a circle |
| `circle_circumference` | `"2 × π × r"` | Circumference of a circle |
| `sphere_volume` | `"(4 ÷ 3) × π × r³"` | Volume of a sphere |
| `sphere_area` | `"4 × π × r²"` | Surface area of a sphere |
| `pythagorean` | `"√(a² + b²)"` | Hypotenuse length |

```python
from variableplus.domains import MathDomain

# Use formulas as expressions
calc_math(MathDomain.circle_area, r=5)      # → 78.54
calc_math(MathDomain.sphere_volume, r=3)    # → 113.10
calc_math(MathDomain.pythagorean, a=3, b=4) # → 5.0
```

### Static Methods

#### `circle_area(r)` → `float`
```python
MathDomain.circle_area_calc(5)  # → 78.53981633974483
```

#### `sphere_volume(r)` → `float`
```python
MathDomain.sphere_volume_calc(3)  # → 113.09733552923255
```

#### `sin_deg(degrees)` → `float`
Sine from degrees (instead of radians).
```python
MathDomain.sin_deg(30)   # → 0.5
MathDomain.sin_deg(90)   # → 1.0
```

#### `cos_deg(degrees)` → `float`
Cosine from degrees.
```python
MathDomain.cos_deg(60)   # → 0.5
MathDomain.cos_deg(0)    # → 1.0
```

#### `quadratic(a, b, c)` → `tuple[float | complex, float | complex]`
Solve ax² + bx + c = 0.
```python
MathDomain.quadratic(1, -5, 6)    # → (3.0, 2.0)
MathDomain.quadratic(1, 0, -4)    # → (2.0, -2.0)
MathDomain.quadratic(1, 0, 1)     # → ((0+1j), (0-1j))
```

---

## PhysicsDomain

### calc_physics()

```python
def calc_physics(expression: str, **variables: Any) -> float | int | dict
```

Evaluates expressions with physics constants automatically available.

**Pre-loaded constants:** `c`, `G`, `g`, `h`, `ℏ`

```python
from variableplus import calc_physics

# E = mc² (no need to define c)
calc_physics("E = m × c²", m=1)
# → {'E': 89875517873681764}

# Gravitational acceleration
calc_physics("F = m × g", m=70)
# → {'F': 686.7}
```

### Formulas (String Constants)

| Name | Formula | Description |
|------|---------|-------------|
| `force` | `"F = m × a"` | Newton's second law |
| `kinetic_energy` | `"E = ½ × m × v²"` | Kinetic energy |
| `potential_energy` | `"E = m × g × h"` | Gravitational potential energy |
| `work` | `"W = F × d"` | Work = force × distance |
| `power` | `"P = W ÷ t"` | Power = work / time |
| `momentum` | `"p = m × v"` | Linear momentum |
| `gravity` | `"F = G × m₁ × m₂ ÷ r²"` | Newton's law of gravitation |
| `einstein` | `"E = m × c²"` | Mass-energy equivalence |

### Static Methods

#### `force(m, a)` → `float`
```python
PhysicsDomain.force(10, 9.8)  # → 98.0
```

#### `kinetic_energy(m, v)` → `float`
```python
PhysicsDomain.kinetic_energy(2, 10)  # → 100.0
```

#### `potential_energy(m, h, g=9.81)` → `float`
```python
PhysicsDomain.potential_energy(5, 10)        # → 490.5
PhysicsDomain.potential_energy(5, 10, 1.62)  # → 81.0 (Moon)
```

#### `gravitational_force(m1, m2, r)` → `float`
```python
PhysicsDomain.gravitational_force(5.97e24, 7.34e22, 3.84e8)
# → ~1.98e20 N (Earth-Moon gravitational force)
```

### Physics Constants

| Symbol | Value | Unit |
|--------|-------|------|
| `c` | 299,792,458 | m/s |
| `G` | 6.67430e-11 | N⋅m²/kg² |
| `g` | 9.81 | m/s² |
| `h` | 6.62607015e-34 | J⋅s |

---

## ChemistryDomain

### calc_chem()

```python
def calc_chem(expression: str, **variables: Any) -> float | int | dict
```

Evaluates expressions with chemistry constants available.

**Pre-loaded constants:** `NA` (Avogadro), `R` (gas constant)

```python
from variableplus import calc_chem

# Ideal gas law: PV = nRT
calc_chem("P × V = n × R × T", n=1, T=273.15, P=101325)
# Automatically has R = 8.314...
```

### Formulas (String Constants)

| Name | Formula | Description |
|------|---------|-------------|
| `moles_from_mass` | `"n = m ÷ M"` | Moles from mass and molar mass |
| `molarity` | `"C = n ÷ V"` | Concentration (molarity) |
| `ideal_gas` | `"P × V = n × R × T"` | Ideal gas law |
| `dilution` | `"C₁ × V₁ = C₂ × V₂"` | Dilution equation |

### Static Methods

#### `moles_from_mass(mass, molar_mass)` → `float`
```python
ChemistryDomain.moles_from_mass(18.015, 18.015)  # → 1.0 mol H₂O
ChemistryDomain.moles_from_mass(58.44, 58.44)    # → 1.0 mol NaCl
```

#### `molecular_mass(formula)` → `float`
Calculate molecular mass from a chemical formula.
```python
ChemistryDomain.molecular_mass("H2O")    # → 18.015
ChemistryDomain.molecular_mass("NaCl")   # → 58.44
ChemistryDomain.molecular_mass("C6H12O6")  # → 180.156 (glucose)
```

Uses built-in atomic masses for common elements: H, He, Li, Be, B, C, N, O, F, Ne, Na, Mg, Al, Si, P, S, Cl, Ar, K, Ca, Fe, Cu, Zn, Br, Ag, I, Au, Pb, U.

#### `ideal_gas_volume(n, T, P)` → `float`
```python
ChemistryDomain.ideal_gas_volume(1, 273.15, 101325)
# → 0.02241... m³ (molar volume at STP)
```
