"""
Variable+ Demo Script v0.3

Demonstrates all features of Variable+.
"""

from variableplus import calc, calc_physics, show_translation
from variableplus.domains import MathDomain, PhysicsDomain, ChemistryDomain
import math


def main():
    print("=" * 50)
    print("Variable+ v0.4.0 - Symbolic Computation Layer")
    print("=" * 50)
    print()
    
    # === BASIC MATH ===
    print("BASIC MATHEMATICS")
    print("-" * 40)
    
    print(f"Circle area: π × r² (r=5)")
    print(f"  → {calc('π × r²', r=5):.4f}")
    
    print(f"Pythagorean: √(a² + b²) (a=3, b=4)")
    print(f"  → {calc('√(a² + b²)', a=3, b=4)}")
    
    print(f"Quadratic: x² + 2x + 1 (x=3)")
    print(f"  → {calc('x² + 2x + 1', x=3)}")
    print()
    
    # === v0.3 FEATURES ===
    print("v0.3 NEW FEATURES")
    print("-" * 40)
    
    print("Factorial: 5!")
    print(f"  → {calc('5!')}")
    
    print("Factorial: 10!")
    print(f"  → {calc('10!')}")
    
    print("Percent: 25% × 200")
    print(f"  → {calc('25% × 200')}")
    
    print("Percent: 50% + 50%")
    print(f"  → {calc('50% + 50%')}")
    
    print("Absolute: |-10|")
    print(f"  → {calc('|-10|')}")
    
    print("Absolute: |x - y| (x=3, y=8)")
    print(f"  → {calc('|x - y|', x=3, y=8)}")
    
    print("Combined: 3! + |−5|")
    print(f"  → {calc('3! + |−5|')}")
    print()
    
    # === PHYSICS ===
    print("PHYSICS")
    print("-" * 40)
    
    result = calc("F = m × a", m=10, a=9.8)
    print(f"Newton: F = m × a (m=10, a=9.8)")
    print(f"  → {result}")
    
    result = calc_physics("E = m × c²", m=1)
    print(f"Einstein: E = m × c² (m=1, c=auto)")
    print(f"  → E = {result['E']:.2e} J")
    print()
    
    # === TRIGONOMETRY ===
    print("TRIGONOMETRY")
    print("-" * 40)
    
    print(f"sin(π/2) = {calc('sin(θ)', θ=math.pi/2)}")
    print(f"cos(0) = {calc('cos(0)')}")
    print(f"asin(1) = {calc('asin(1)'):.4f} (≈π/2)")
    print(f"deg(π) = {calc('deg(x)', x=math.pi)}°")
    print()
    
    # === DOMAIN METHODS ===
    print("DOMAIN METHODS")
    print("-" * 40)
    
    print(f"MathDomain.pythagorean(3, 4) = {MathDomain.pythagorean(3, 4)}")
    
    x1, x2 = MathDomain.quadratic(1, -5, 6)
    print(f"MathDomain.quadratic(1, -5, 6) = ({x1}, {x2})")
    
    print(f"PhysicsDomain.kinetic_energy(10, 5) = {PhysicsDomain.kinetic_energy(10, 5)} J")
    
    print(f"ChemistryDomain.molecular_mass(H₂O) = {ChemistryDomain.molecular_mass({'H': 2, 'O': 1})} g/mol")
    print()
    
    # === TRANSLATIONS ===
    print("TRANSLATIONS (show_translation)")
    print("-" * 40)
    
    examples = [
        "π × r²",
        "√(a² + b²)",
        "5!",
        "25%",
        "|x|",
    ]
    for expr in examples:
        print(f"  {expr:15} → {show_translation(expr)}")
    print()
    
    print("=" * 50)
    print("Demo complete!")
    print("=" * 50)


if __name__ == "__main__":
    main()
