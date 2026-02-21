# Changelog

All notable changes to Variable+ will be documented here.

## [0.5.0] - 2026-02-21

### Added
- **Equation Solver**: `solve("2x + 3 = 7")` → 2, `solve("x² + 2x - 3 = 0")` → [1, -3]
- **LaTeX Input**: `from_latex(r"\frac{a}{b}")` → `(a) ÷ (b)`, `calc_latex(r"\pi r^2", r=5)`
- **Unit Awareness**: `convert(100, "°F", "°C")`, `calc_units("5km + 300m in km")` → 5.3 km
- 100+ unit definitions across 10 categories (length, mass, time, speed, area, volume, energy, power, pressure, data)
- Temperature conversion with non-linear handling (°C, °F, K)
- Safe math wrappers: `sec()`, `csc()`, `cot()`, `sign()`, `cbrt()`, `fourthrt()`
- `py.typed` marker for PEP 561

### Fixed
- **Security**: Removed dangerous builtins from eval sandbox (`list`, `tuple`, `zip`, `range`, `enumerate`, `len`)
- **Security**: Fixed `sign` function lambda injection in table.json
- **Bug**: `sec/csc/cot` now work correctly (were generating invalid Python)
- **Bug**: `∛` (cube root) and `∜` (fourth root) now work correctly
- **Bug**: `e` constant no longer conflicts with variable `e`
- **Bug**: `%` tokenizer conflict resolved (percent vs modulo)
- **Bug**: Removed invalid `±`, `∓` operator mappings
- **Bug**: Removed misleading `≈` → `==` mapping
- **Bug**: Fixed `φ` constant/greek letter overlap
- **Config**: Fixed all GitHub URLs to correct repository
- **Config**: Fixed version strings in REPL and demo
- **Thread Safety**: SymbolMapper singleton now uses double-check locking
- **Code Quality**: Moved inline `import re` to top-level in REPL

## [0.4.0] - 2026-01-13

### Added
- **Complex numbers**: `i`, `j`, `ⅈ`, `ⅉ` for imaginary unit
- **Summation function**: `sigma(1, 5, lambda i: i)` → 15
- **Product function**: `product(1, 5, lambda i: i)` → 120
- **Vector operations**: `dot()`, `cross()`, `magnitude()`, `normalize()`, `angle()`
- **Combinatorics**: `permutation()`, `combination()`, `binomial()`
- **Statistics**: `mean()`, `variance()`, `std()`, `median()`
- **Number theory**: `gcd()`, `lcm()`, `is_prime()`, `fibonacci()`
- Extended evaluator whitelist: `range`, `len`, `list`, `tuple`, `zip`

## [0.3.0] - 2026-01-13

### Added
- **Factorial notation**: `5!` → 120
- **Percent notation**: `25%` → 0.25, `25% × 200` → 50.0
- **Absolute value bars**: `|x|` → abs(x), `|-5|` → 5
- 9 new integration tests for v0.3 features
- Updated demo script with all features

### Changed
- README improved with better formatting and examples

## [0.2.0] - 2026-01-13

### Added
- **Fractions**: `½`, `⅓`, `¼`, `⅔`, `¾` etc.
- **Extended trig functions**: asin, acos, atan, sinh, cosh, tanh
- **Conversion functions**: deg(), rad()
- **Interactive REPL**: `python -m variableplus.repl` or `vplus`
- CLI entry point for quick calculations

### Changed
- Expanded symbol table to 90+ mappings
- Added physics constants: ε₀, μ₀, me, mp, eV

## [0.1.0] - 2026-01-13

### Added
- Initial release
- Core engine: tokenizer, translator, evaluator
- Unicode symbols: π, √, ², ³, ×, ÷, −
- Caret notation: `x^2`
- Domain modules: math, physics, chemistry
- Security: AST validation, sandboxed evaluation
- 79 unit tests
