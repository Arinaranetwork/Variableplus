"""
Variable+ Physics Domain

Basic mechanics and physics formulas.
"""

from typing import Any
from dataclasses import dataclass


# Physics constants
SPEED_OF_LIGHT = 299_792_458  # m/s
GRAVITATIONAL_CONSTANT = 6.67430e-11  # m³/(kg·s²)
PLANCK_CONSTANT = 6.62607015e-34  # J·s
BOLTZMANN_CONSTANT = 1.380649e-23  # J/K
AVOGADRO_NUMBER = 6.02214076e23  # mol⁻¹
STANDARD_GRAVITY = 9.80665  # m/s²


@dataclass
class PhysicsDomain:
    """
    Physics domain with mechanics formulas and constants.
    
    Provides pre-defined formulas for basic physics calculations.
    """
    
    # Mechanics formulas
    FORCE = "F = m × a"
    VELOCITY = "v = s ÷ t"
    ACCELERATION = "a = (v − u) ÷ t"
    MOMENTUM = "p = m × v"
    KINETIC_ENERGY = "KE = (1/2) × m × v²"
    POTENTIAL_ENERGY = "PE = m × g × h"
    WORK = "W = F × d"
    POWER = "P = W ÷ t"
    
    # Einstein's mass-energy
    MASS_ENERGY = "E = m × c²"
    
    # Newton's gravitation
    GRAVITATIONAL_FORCE = "F = G × (m₁ × m₂) ÷ r²"
    
    # Wave mechanics
    WAVE_VELOCITY = "v = f × λ"
    
    # Electricity
    OHMS_LAW = "V = I × R"
    POWER_ELECTRIC = "P = V × I"
    
    # Constants as class attributes
    c = SPEED_OF_LIGHT
    G = GRAVITATIONAL_CONSTANT
    h = PLANCK_CONSTANT
    g = STANDARD_GRAVITY
    
    @staticmethod
    def force(mass: float, acceleration: float) -> float:
        """Calculate force: F = ma."""
        return mass * acceleration
    
    @staticmethod
    def velocity(distance: float, time: float) -> float:
        """Calculate velocity: v = s/t."""
        return distance / time
    
    @staticmethod
    def acceleration(initial_velocity: float, final_velocity: float, time: float) -> float:
        """Calculate acceleration: a = (v - u) / t."""
        return (final_velocity - initial_velocity) / time
    
    @staticmethod
    def momentum(mass: float, velocity: float) -> float:
        """Calculate momentum: p = mv."""
        return mass * velocity
    
    @staticmethod
    def kinetic_energy(mass: float, velocity: float) -> float:
        """Calculate kinetic energy: KE = ½mv²."""
        return 0.5 * mass * velocity ** 2
    
    @staticmethod
    def potential_energy(mass: float, height: float, g: float = STANDARD_GRAVITY) -> float:
        """Calculate gravitational potential energy: PE = mgh."""
        return mass * g * height
    
    @staticmethod
    def work(force: float, distance: float) -> float:
        """Calculate work: W = Fd."""
        return force * distance
    
    @staticmethod
    def power_mechanical(work: float, time: float) -> float:
        """Calculate mechanical power: P = W/t."""
        return work / time
    
    @staticmethod
    def mass_energy(mass: float) -> float:
        """Calculate energy from mass: E = mc²."""
        return mass * SPEED_OF_LIGHT ** 2
    
    @staticmethod
    def gravitational_force(m1: float, m2: float, distance: float) -> float:
        """Calculate gravitational force: F = G(m₁m₂)/r²."""
        return GRAVITATIONAL_CONSTANT * (m1 * m2) / (distance ** 2)
    
    @staticmethod
    def ohms_law_voltage(current: float, resistance: float) -> float:
        """Calculate voltage: V = IR."""
        return current * resistance
    
    @staticmethod
    def ohms_law_current(voltage: float, resistance: float) -> float:
        """Calculate current: I = V/R."""
        return voltage / resistance
    
    @staticmethod
    def ohms_law_resistance(voltage: float, current: float) -> float:
        """Calculate resistance: R = V/I."""
        return voltage / current
    
    @staticmethod
    def power_electric(voltage: float, current: float) -> float:
        """Calculate electric power: P = VI."""
        return voltage * current


def calc_physics(expression: str, **variables: Any) -> float | int | dict[str, float]:
    """
    Calculate physics expression with physics domain context.
    
    Automatically includes physics constants (c, G, g, h).
    
    Args:
        expression: Physics expression string.
        **variables: Variable values.
        
    Returns:
        Calculation result or dict if assignment expression.
    
    Examples:
        >>> calc_physics("F = m × a", m=10, a=9.8)
        {'F': 98.0}
        
        >>> calc_physics("E = m × c²", m=1)
        {'E': 8.987551787368176e+16}
    """
    # Import here to avoid circular import
    from variableplus import calc
    
    # Add physics constants to variables (if not overridden)
    physics_vars = {
        "c": SPEED_OF_LIGHT,
        "G": GRAVITATIONAL_CONSTANT,
        "g": STANDARD_GRAVITY,
        "h": PLANCK_CONSTANT,
    }
    
    # User variables override physics constants
    combined = {**physics_vars, **variables}
    
    return calc(expression, **combined)
