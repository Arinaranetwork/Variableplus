"""
Variable+ Domain Modules

Mathematics, Physics, and Chemistry domain support.
"""

from .math import MathDomain, calc_math
from .physics import PhysicsDomain, calc_physics
from .chemistry import ChemistryDomain, calc_chem

__all__ = [
    "MathDomain", "calc_math",
    "PhysicsDomain", "calc_physics", 
    "ChemistryDomain", "calc_chem"
]
