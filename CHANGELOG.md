# Changelog

All notable changes to Variable+ will be documented here.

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
