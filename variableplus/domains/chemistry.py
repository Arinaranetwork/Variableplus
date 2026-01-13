"""
Variable+ Chemistry Domain

Basic stoichiometry and chemistry support.
"""

from typing import Any, Optional
from dataclasses import dataclass


# Common atomic masses (g/mol)
ATOMIC_MASSES = {
    "H": 1.008,
    "He": 4.003,
    "Li": 6.941,
    "Be": 9.012,
    "B": 10.81,
    "C": 12.01,
    "N": 14.01,
    "O": 16.00,
    "F": 19.00,
    "Ne": 20.18,
    "Na": 22.99,
    "Mg": 24.31,
    "Al": 26.98,
    "Si": 28.09,
    "P": 30.97,
    "S": 32.07,
    "Cl": 35.45,
    "Ar": 39.95,
    "K": 39.10,
    "Ca": 40.08,
    "Fe": 55.85,
    "Cu": 63.55,
    "Zn": 65.38,
    "Ag": 107.87,
    "Au": 196.97,
}

# Avogadro's number
AVOGADRO = 6.02214076e23


@dataclass
class ChemistryDomain:
    """
    Chemistry domain with stoichiometry support.
    
    Provides basic chemical calculations.
    """
    
    # Common formulas
    MOLES_FROM_MASS = "n = m ÷ M"
    MASS_FROM_MOLES = "m = n × M"
    MOLARITY = "M = n ÷ V"
    DILUTION = "M₁ × V₁ = M₂ × V₂"
    IDEAL_GAS = "P × V = n × R × T"
    
    # Gas constant
    R = 8.314  # J/(mol·K)
    
    @staticmethod
    def moles_from_mass(mass: float, molar_mass: float) -> float:
        """Calculate moles from mass: n = m/M."""
        return mass / molar_mass
    
    @staticmethod
    def mass_from_moles(moles: float, molar_mass: float) -> float:
        """Calculate mass from moles: m = n × M."""
        return moles * molar_mass
    
    @staticmethod
    def particles_from_moles(moles: float) -> float:
        """Calculate number of particles from moles."""
        return moles * AVOGADRO
    
    @staticmethod
    def moles_from_particles(particles: float) -> float:
        """Calculate moles from number of particles."""
        return particles / AVOGADRO
    
    @staticmethod
    def molarity(moles: float, volume_liters: float) -> float:
        """Calculate molarity: M = n/V."""
        return moles / volume_liters
    
    @staticmethod
    def dilution_volume(m1: float, v1: float, m2: float) -> float:
        """Calculate final volume for dilution: V₂ = M₁V₁/M₂."""
        return (m1 * v1) / m2
    
    @staticmethod
    def dilution_concentration(m1: float, v1: float, v2: float) -> float:
        """Calculate final concentration for dilution: M₂ = M₁V₁/V₂."""
        return (m1 * v1) / v2
    
    @staticmethod
    def molecular_mass(formula: dict[str, int]) -> float:
        """
        Calculate molecular mass from formula.
        
        Args:
            formula: Dict of element symbol to count.
                     Example: {"H": 2, "O": 1} for H₂O
        
        Returns:
            Molecular mass in g/mol.
        
        Example:
            >>> ChemistryDomain.molecular_mass({"H": 2, "O": 1})
            18.016
        """
        total = 0.0
        for element, count in formula.items():
            if element not in ATOMIC_MASSES:
                raise ValueError(f"Unknown element: {element}")
            total += ATOMIC_MASSES[element] * count
        return total
    
    @staticmethod
    def ideal_gas_pressure(n: float, T: float, V: float, R: float = 8.314) -> float:
        """Calculate pressure using ideal gas law: P = nRT/V."""
        return (n * R * T) / V
    
    @staticmethod
    def ideal_gas_volume(n: float, T: float, P: float, R: float = 8.314) -> float:
        """Calculate volume using ideal gas law: V = nRT/P."""
        return (n * R * T) / P
    
    @staticmethod
    def ideal_gas_temperature(P: float, V: float, n: float, R: float = 8.314) -> float:
        """Calculate temperature using ideal gas law: T = PV/nR."""
        return (P * V) / (n * R)
    
    @staticmethod
    def ideal_gas_moles(P: float, V: float, T: float, R: float = 8.314) -> float:
        """Calculate moles using ideal gas law: n = PV/RT."""
        return (P * V) / (R * T)


def calc_chem(expression: str, **variables: Any) -> float | int | dict[str, float]:
    """
    Calculate chemistry expression with chemistry domain context.
    
    Automatically includes chemistry constants (R, NA).
    
    Args:
        expression: Chemistry expression string.
        **variables: Variable values.
        
    Returns:
        Calculation result or dict if assignment expression.
    
    Examples:
        >>> calc_chem("n = m ÷ M", m=18, M=18.016)
        {'n': 0.999}
        
        >>> calc_chem("m = n × M", n=2, M=18.016)
        {'m': 36.032}
    """
    # Import here to avoid circular import
    from variableplus import calc
    
    # Add chemistry constants to variables
    chem_vars = {
        "R": 8.314,  # Gas constant
        "NA": AVOGADRO,
    }
    
    # User variables override defaults
    combined = {**chem_vars, **variables}
    
    return calc(expression, **combined)
