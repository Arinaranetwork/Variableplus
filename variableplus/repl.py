"""
Variable+ Interactive REPL

A simple interactive calculator for Variable+ expressions.
"""

import sys
from typing import Any

from variableplus import calc, show_translation
from variableplus.errors import VariablePlusError


def print_help():
    """Print help message."""
    print("""
Variable+ Interactive Calculator
=================================

Commands:
  :help         Show this help message
  :vars         Show current variables
  :clear        Clear all variables
  :show <expr>  Show Python translation without evaluating
  :quit, :q     Exit the calculator

Examples:
  >>> π × r²
  (Need value for r): 5
  78.53981633974483

  >>> r = 5
  Variable 'r' set to 5

  >>> π × r²
  78.53981633974483

  >>> √(a² + b²)
  (Need value for a): 3
  (Need value for b): 4
  5.0

  >>> F = m × a
  (Need value for m): 10
  (Need value for a): 9.8
  {'F': 98.0}

Supported Symbols:
  Constants: π, e, τ, φ
  Operators: ×, ÷, −
  Powers: ², ³, ⁴...⁹ or ^n
  Functions: √, sin, cos, tan, log, ln
  Fractions: ½, ⅓, ¼, ⅔, ¾
  Greek: α, β, γ, δ, θ, λ, μ...
""")


def repl():
    """Run the interactive REPL."""
    print("Variable+ v0.2 - Interactive Calculator")
    print("Type :help for commands, :quit to exit")
    print()
    
    variables: dict[str, Any] = {}
    
    while True:
        try:
            # Get input
            try:
                line = input(">>> ").strip()
            except EOFError:
                print()
                break
            
            if not line:
                continue
            
            # Handle commands
            if line.startswith(":"):
                cmd = line[1:].strip().lower()
                
                if cmd in ("quit", "q", "exit"):
                    print("Goodbye!")
                    break
                
                elif cmd == "help":
                    print_help()
                
                elif cmd == "vars":
                    if variables:
                        print("Current variables:")
                        for name, value in variables.items():
                            print(f"  {name} = {value}")
                    else:
                        print("No variables set")
                
                elif cmd == "clear":
                    variables.clear()
                    print("Variables cleared")
                
                elif cmd.startswith("show "):
                    expr = cmd[5:].strip()
                    try:
                        translation = show_translation(expr)
                        print(f"Python: {translation}")
                    except VariablePlusError as e:
                        print(f"Error: {e}")
                
                else:
                    print(f"Unknown command: {cmd}")
                    print("Type :help for commands")
                
                continue
            
            # Handle variable assignment (simple form: x = 5)
            if "=" in line and not any(op in line for op in ["×", "÷", "+", "-", "*", "/", "√", "^"]):
                parts = line.split("=", 1)
                if len(parts) == 2:
                    var_name = parts[0].strip()
                    try:
                        value = float(parts[1].strip())
                        if value == int(value):
                            value = int(value)
                        variables[var_name] = value
                        print(f"Variable '{var_name}' set to {value}")
                        continue
                    except ValueError:
                        pass  # Not a simple assignment, try as expression
            
            # Try to evaluate expression
            try:
                result = calc(line, **variables)
                print(result)
            except VariablePlusError as e:
                # Check if it's a missing variable error
                if "Missing variable" in str(e):
                    # Try to get missing variables interactively
                    result = _interactive_eval(line, variables)
                    if result is not None:
                        print(result)
                else:
                    print(f"Error: {e}")
        
        except KeyboardInterrupt:
            print("\n(Use :quit to exit)")
            continue
        except Exception as e:
            print(f"Unexpected error: {e}")


def _interactive_eval(expression: str, variables: dict[str, Any]) -> Any:
    """Evaluate expression, prompting for missing variables."""
    local_vars = variables.copy()
    max_attempts = 10  # Prevent infinite loops
    
    for _ in range(max_attempts):
        try:
            return calc(expression, **local_vars)
        except VariablePlusError as e:
            error_msg = str(e)
            if "Missing variable" in error_msg:
                # Extract variable name
                import re
                match = re.search(r"Missing variable '(\w+)'", error_msg)
                if match:
                    var_name = match.group(1)
                    try:
                        value_str = input(f"(Need value for {var_name}): ").strip()
                        value = float(value_str)
                        if value == int(value):
                            value = int(value)
                        local_vars[var_name] = value
                        continue
                    except (ValueError, EOFError):
                        print(f"Invalid value for {var_name}")
                        return None
            
            print(f"Error: {e}")
            return None
    
    print("Too many missing variables")
    return None


def main():
    """Main entry point."""
    if len(sys.argv) > 1:
        # Evaluate expression from command line
        expression = " ".join(sys.argv[1:])
        try:
            result = calc(expression)
            print(result)
        except VariablePlusError as e:
            print(f"Error: {e}")
            sys.exit(1)
    else:
        # Run interactive REPL
        repl()


if __name__ == "__main__":
    main()
