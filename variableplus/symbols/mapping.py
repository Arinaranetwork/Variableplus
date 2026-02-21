"""
Variable+ Symbol Mapping

Loads and provides access to the symbol translation table.
"""

import json
from pathlib import Path
from typing import Optional
from functools import lru_cache
import threading


class SymbolMapper:
    """Manages symbol-to-Python mappings."""
    
    def __init__(self, table_path: Optional[Path] = None):
        if table_path is None:
            table_path = Path(__file__).parent / "table.json"
        
        with open(table_path, "r", encoding="utf-8") as f:
            self._table = json.load(f)
        
        # Build reverse lookup for quick access
        self._constants = self._table.get("constants", {})
        self._operators = self._table.get("operators", {})
        self._powers = self._table.get("powers", {})
        self._subscripts = self._table.get("subscripts", {})
        self._functions = self._table.get("functions", {})
        self._greek = set(self._table.get("greek_letters", []))
        self._grouping = self._table.get("grouping", {})
        self._physics = self._table.get("physics_constants", {})
        self._fractions = self._table.get("fractions", {})
        self._math_constants = self._table.get("math_constants", {})
        
        # All known symbols for quick lookup
        self._all_symbols = (
            set(self._constants.keys()) |
            set(self._operators.keys()) |
            set(self._powers.keys()) |
            set(self._subscripts.keys()) |
            set(self._functions.keys()) |
            self._greek |
            set(self._grouping.keys()) |
            set(self._fractions.keys())
        )
    
    def is_constant(self, symbol: str) -> bool:
        """Check if symbol is a mathematical constant."""
        return symbol in self._constants
    
    def is_operator(self, symbol: str) -> bool:
        """Check if symbol is an operator."""
        return symbol in self._operators
    
    def is_power(self, symbol: str) -> bool:
        """Check if symbol is a superscript power."""
        return symbol in self._powers
    
    def is_subscript(self, symbol: str) -> bool:
        """Check if symbol is a subscript."""
        return symbol in self._subscripts
    
    def is_function(self, symbol: str) -> bool:
        """Check if symbol is a function."""
        return symbol in self._functions
    
    def is_greek(self, symbol: str) -> bool:
        """Check if symbol is a Greek letter."""
        return symbol in self._greek
    
    def is_grouping(self, symbol: str) -> bool:
        """Check if symbol is a grouping character."""
        return symbol in self._grouping
    
    def is_known(self, symbol: str) -> bool:
        """Check if symbol is recognized by Variable+."""
        return symbol in self._all_symbols
    
    def is_fraction(self, symbol: str) -> bool:
        """Check if symbol is a fraction."""
        return symbol in self._fractions
    
    def get_constant(self, symbol: str) -> Optional[str]:
        """Get Python equivalent for a constant."""
        return self._constants.get(symbol)
    
    def get_operator(self, symbol: str) -> Optional[str]:
        """Get Python equivalent for an operator."""
        return self._operators.get(symbol)
    
    def get_power(self, symbol: str) -> Optional[str]:
        """Get Python equivalent for a power."""
        return self._powers.get(symbol)
    
    def get_subscript(self, symbol: str) -> Optional[str]:
        """Get Python equivalent for a subscript."""
        return self._subscripts.get(symbol)
    
    def get_function(self, symbol: str) -> Optional[dict]:
        """Get function info (name and type)."""
        return self._functions.get(symbol)
    
    def get_physics_constant(self, symbol: str) -> Optional[str]:
        """Get physics constant value."""
        return self._physics.get(symbol)
    
    def get_fraction(self, symbol: str) -> Optional[str]:
        """Get Python equivalent for a fraction."""
        return self._fractions.get(symbol)
    
    def translate_symbol(self, symbol: str) -> Optional[str]:
        """
        Translate any known symbol to Python equivalent.
        Returns None if symbol is unknown.
        """
        # Check each category
        if result := self.get_constant(symbol):
            return result
        if result := self.get_operator(symbol):
            return result
        if result := self.get_power(symbol):
            return result
        if result := self.get_subscript(symbol):
            return result
        if result := self.get_fraction(symbol):
            return result
        if func := self.get_function(symbol):
            return func["name"]
        if symbol in self._greek:
            return symbol  # Greek letters are valid identifiers
        if result := self._grouping.get(symbol):
            return result
        
        return None

# Global mapper instance (thread-safe singleton)
_mapper_instance: Optional[SymbolMapper] = None
_mapper_lock = threading.Lock()


def get_mapper() -> SymbolMapper:
    """Get the global SymbolMapper instance (thread-safe)."""
    global _mapper_instance
    if _mapper_instance is None:
        with _mapper_lock:
            if _mapper_instance is None:
                _mapper_instance = SymbolMapper()
    return _mapper_instance
