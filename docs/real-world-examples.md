# Real-World Examples

Practical applications of Variable+ organized by domain. Each example shows the mathematical notation, the Variable+ code, and the expected output.

---

## Physics

### 1. Projectile Motion

Calculate the maximum height of a projectile launched at angle θ with initial velocity v₀:

```python
from variableplus import calc
import math

# Maximum height: h = v₀² × sin²(θ) / (2g)
v0 = 50       # m/s
theta = math.radians(45)  # 45 degrees

calc("v₀² × sin(θ)² ÷ (2 × g)",
     v_0=v0, θ=theta, g=9.81)
# → 63.71 meters

# Range: R = v₀² × sin(2θ) / g
calc("v₀² × sin(2 × θ) ÷ g",
     v_0=v0, θ=theta, g=9.81)
# → 254.84 meters

# Time of flight: t = 2 × v₀ × sin(θ) / g
calc("2 × v₀ × sin(θ) ÷ g",
     v_0=v0, θ=theta, g=9.81)
# → 7.21 seconds
```

### 2. Einstein's Mass-Energy Equivalence

```python
from variableplus import calc_physics

# How much energy in 1 kg of matter?
calc_physics("E = m × c²", m=1)
# → {'E': 89875517873681764}  (≈ 9 × 10¹⁶ J)

# How much mass for 1 Joule?
from variableplus import solve
solve("E = m × c²", "m", E=1, c=299792458)
# → 1.11 × 10⁻¹⁷ kg
```

### 3. Gravitational Force Between Earth and Moon

```python
from variableplus import calc_physics

m_earth = 5.972e24   # kg
m_moon = 7.342e22    # kg
distance = 3.844e8    # m

calc_physics("F = G × m₁ × m₂ ÷ r²",
             m_1=m_earth, m_2=m_moon, r=distance)
# → {'F': 1.982e20}  (≈ 198 quintillion Newtons)
```

### 4. Kinetic Energy of a Moving Car

```python
from variableplus import calc, convert

# Car traveling at 100 km/h
speed_kmh = 100
speed_ms = convert(100, "km/h", "m/s")  # → 27.78 m/s
mass = 1500  # kg

calc("E = ½ × m × v²", m=mass, v=speed_ms)
# → {'E': 578703.7}  (≈ 579 kJ)
```

---

## Engineering

### 5. Structural Load (Beam Stress)

```python
from variableplus import calc

# Bending stress: σ = M × y / I
# M = bending moment, y = distance from neutral axis, I = moment of inertia
calc("σ = M × y ÷ I", M=5000, y=0.15, I=8.33e-6)
# → {'σ': 90036036.04}  (≈ 90 MPa)
```

### 6. Electrical Circuit (Ohm's Law)

```python
from variableplus import calc

# Voltage = Current × Resistance
calc("V = I × R", I=2.5, R=100)
# → {'V': 250.0}

# Power in a circuit: P = I²R
calc("P = I² × R", I=2.5, R=100)
# → {'P': 625.0}

# Parallel resistance: 1/R_total = 1/R₁ + 1/R₂
calc("R = 1 ÷ (1 ÷ R₁ + 1 ÷ R₂)", R_1=100, R_2=200)
# → {'R': 66.67}
```

### 7. Heat Transfer

```python
from variableplus import calc

# Newton's law of cooling: Q = h × A × ΔT
calc("Q = h × A × ΔT", h=25, A=2.0, ΔT=50)
# → {'Q': 2500.0}  (watts)
```

---

## Chemistry

### 8. Molecular Mass Calculation

```python
from variableplus.domains import ChemistryDomain

# Water
ChemistryDomain.molecular_mass("H2O")
# → 18.015

# Glucose
ChemistryDomain.molecular_mass("C6H12O6")
# → 180.156

# Aspirin (acetylsalicylic acid)
ChemistryDomain.molecular_mass("C9H8O4")
# → 180.159
```

### 9. Ideal Gas Law

```python
from variableplus import calc_chem

# Volume of 1 mol of gas at STP (0°C, 101325 Pa)
calc_chem("V = n × R × T ÷ P", n=1, T=273.15, P=101325)
# → {'V': 0.02241}  (≈ 22.41 liters)

# Pressure of 2 mol at 25°C in a 10L container
calc_chem("P = n × R × T ÷ V", n=2, T=298.15, V=0.01)
# → {'P': 495787.7}  (≈ 4.9 atm)
```

### 10. Molarity and Dilution

```python
from variableplus import calc

# Molarity: C = n / V (moles per liter)
calc("C = n ÷ V", n=0.5, V=0.25)
# → {'C': 2.0}  (2.0 M)

# Dilution: C₁V₁ = C₂V₂
# What volume of 12M HCl to make 500mL of 1M solution?
calc("V₁ = C₂ × V₂ ÷ C₁", C_1=12, C_2=1, V_2=0.5)
# → {'V_1': 0.04167}  (≈ 41.7 mL)
```

---

## Mathematics

### 11. Quadratic Equation Solving

```python
from variableplus import solve

# Student problem: x² - 7x + 12 = 0
solve("x² - 7x + 12 = 0")
# → [4, 3]

# Find when a ball hits the ground:
# h(t) = -4.9t² + 20t + 5 = 0
solve("4.9 × t² - 20 × t - 5 = 0", "t")
# → one positive root is the answer
```

### 12. Series and Summation

```python
from variableplus import sigma

# Sum of first 100 natural numbers
sigma(1, 100, lambda i: i)
# → 5050

# Sum of squares: 1² + 2² + ... + 10²
sigma(1, 10, lambda i: i**2)
# → 385

# Geometric series: 1 + 1/2 + 1/4 + ... + 1/2¹⁰
sigma(0, 10, lambda i: 1 / 2**i)
# → 1.9990234375

# Approximation of e: Σ(1/n!) for n=0 to 20
from variableplus import factorial
sigma(0, 20, lambda n: 1 / factorial(n))
# → 2.718281828459045 (≈ e)
```

### 13. Vector Operations

```python
from variableplus import dot, cross, magnitude, angle
import math

# Work = F · d (force dot displacement)
force = [10, 5, 0]
displacement = [3, 4, 0]
work = dot(force, displacement)
# → 50.0 (joules)

# Torque = r × F
r = [0, 0.5, 0]
F = [10, 0, 0]
torque = cross(r, F)
# → [0, 0, -5]

# Angle between two vectors
v1 = [1, 1, 0]
v2 = [1, 0, 0]
math.degrees(angle(v1, v2))
# → 45.0 degrees
```

### 14. Combinatorics and Probability

```python
from variableplus import combination, permutation, factorial

# Lottery probability: pick 6 from 49
total_combinations = combination(49, 6)
probability = 1 / total_combinations
# probability ≈ 7.15 × 10⁻⁸ (1 in 13,983,816)

# Arrangements of letters in "MISSISSIPPI"
# 11 letters: 1M, 4I, 4S, 2P
total = factorial(11) / (factorial(4) * factorial(4) * factorial(2))
# → 34650

# Poker: probability of full house
full_house = 13 * combination(4, 3) * 12 * combination(4, 2)
all_hands = combination(52, 5)
prob = full_house / all_hands
# → 0.00144 (≈ 0.14%)
```

---

## Finance

### 15. Compound Interest

```python
from variableplus import calc

# A = P(1 + r/n)^(nt)
# $10,000 at 5% annual, compounded monthly, for 10 years
calc("P × (1 + r ÷ n)^(n × t)",
     P=10000, r=0.05, n=12, t=10)
# → 16470.09 ($16,470.09)

# Simple interest
calc("I = P × r × t", P=10000, r=0.05, t=10)
# → {'I': 5000.0}
```

### 16. Loan Payment (Monthly Payment Formula)

```python
from variableplus import calc

# Monthly payment: M = P × [r(1+r)^n] / [(1+r)^n - 1]
# $200,000 mortgage, 4% annual, 30 years
P = 200000
monthly_rate = 0.04 / 12
n_payments = 30 * 12

calc("P × (r × (1 + r)^n) ÷ ((1 + r)^n - 1)",
     P=P, r=monthly_rate, n=n_payments)
# → 954.83 ($954.83/month)
```

---

## Education & Teaching

### 17. LaTeX from Textbooks

```python
from variableplus import calc_latex

# Copy LaTeX from a textbook or Overleaf:
# "The quadratic formula is $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$"

# Compute the discriminant part:
calc_latex(r"\sqrt{b^2 - 4 \times a \times c}", a=1, b=5, c=6)
# → 1.0

# Compute the full fraction:
calc_latex(r"\frac{-b + \sqrt{b^2 - 4 \times a \times c}}{2 \times a}",
           a=1, b=-5, c=6)
# → 3.0
```

### 18. Unit Conversion for Homework

```python
from variableplus import convert
from variableplus.units import calc_units

# "Convert 5 miles to kilometers"
convert(5, "mi", "km")
# → 8.047

# "A car travels 100km then 50mi. Total distance in km?"
calc_units("100km + 80.47km in km")  # (50mi ≈ 80.47km)
# → 180.47 km

# "Convert 72°F to Celsius"
convert(72, "°F", "°C")
# → 22.22°C
```

---

## Data Science

### 19. Descriptive Statistics

```python
from variableplus import mean, median, variance, std

data = [23, 45, 12, 67, 34, 89, 56, 78, 21, 43]

mean(data)       # → 46.8
median(data)     # → 44.0
variance(data)   # → 540.96
std(data)        # → 23.27
```

### 20. Number Theory

```python
from variableplus import gcd, lcm, is_prime, fibonacci

# Find GCD for simplifying fractions
gcd(48, 18)   # → 6   (so 48/18 = 8/3)

# LCM for finding common denominators
lcm(4, 6)     # → 12

# Check primality
is_prime(997)  # → True
is_prime(998)  # → False

# Fibonacci sequence
[fibonacci(i) for i in range(10)]
# → [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```
