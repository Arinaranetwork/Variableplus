# API Reference: Unit Awareness

Convert between physical units and perform arithmetic with unit-aware values.

---

## convert()

```python
def convert(
    value: float,
    from_unit: str,
    to_unit: str
) -> float
```

Convert a numeric value from one unit to another.

### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `value` | `float` | The numeric value to convert |
| `from_unit` | `str` | Source unit symbol (e.g., `"km"`, `"°F"`, `"lb"`) |
| `to_unit` | `str` | Target unit symbol |

### Returns

**`float`** — The converted value.

### Raises

| Exception | When |
|-----------|------|
| `InvalidExpressionError` | Unknown unit symbol or incompatible unit categories |

### Examples

```python
from variableplus import convert

# Length
convert(1, "km", "m")         # → 1000.0
convert(5280, "ft", "mi")     # → 1.0
convert(1, "mi", "km")        # → 1.609344
convert(100, "cm", "in")      # → 39.3701...

# Mass
convert(1, "kg", "lb")        # → 2.20462...
convert(16, "oz", "lb")       # → 1.00...
convert(1000, "g", "kg")      # → 1.0

# Temperature (non-linear conversion)
convert(100, "°C", "°F")      # → 212.0
convert(0, "°F", "°C")        # → -17.78
convert(373.15, "K", "°C")    # → 100.0
convert(100, "°C", "K")       # → 373.15

# Speed
convert(100, "km/h", "mph")   # → 62.137...
convert(1, "m/s", "km/h")     # → 3.6

# Energy
convert(1, "kWh", "J")        # → 3600000.0
convert(1000, "cal", "kcal")  # → 1.0

# Data
convert(1, "GB", "MB")        # → 1024.0
convert(1, "TB", "GB")        # → 1024.0
```

---

## calc_units()

```python
def calc_units(expression: str) -> UnitValue
```

Calculate an expression involving physical units.

### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `expression` | `str` | Expression with values and units |

### Returns

**`UnitValue`** — An object with `.value`, `.unit`, and `.category` attributes.

### Supported Syntax

| Pattern | Example | Description |
|---------|---------|-------------|
| `ValueUnit + ValueUnit` | `5km + 300m` | Add compatible units |
| `ValueUnit - ValueUnit` | `10kg - 500g` | Subtract compatible units |
| `ValueUnit to Unit` | `100°F to °C` | Convert between units |
| `ValueUnit in Unit` | `5km + 300m in km` | Result in specified unit |
| `ValueUnit → Unit` | `100°F → °C` | Convert (Unicode arrow) |
| `ValueUnit -> Unit` | `100°F -> °C` | Convert (ASCII arrow) |

### Examples

```python
from variableplus.units import calc_units

# Addition of compatible units
calc_units("5km + 300m")           # → 5.3 km
calc_units("1000g + 500g")         # → 1500 g
calc_units("2h + 30min")           # → 2.5 h

# With target unit
calc_units("5km + 300m in m")      # → 5300 m
calc_units("1000g + 500g in kg")   # → 1.5 kg
calc_units("1h + 30min in min")    # → 90 min

# Subtraction
calc_units("10km - 3km")           # → 7 km
calc_units("1kg - 200g in g")      # → 800 g

# Direct conversion
calc_units("100°F to °C")          # → 37.7778 °C
calc_units("1mi to km")            # → 1.60934 km
calc_units("500ml to L")           # → 0.5 L
```

### UnitValue Object

```python
result = calc_units("5km + 300m in km")
result.value     # → 5.3
result.unit      # → "km"
result.category  # → "length"
str(result)      # → "5.3 km"
```

---

## list_units()

```python
def list_units(category: str | None = None) -> dict[str, list[str]]
```

List all available units, optionally filtered by category.

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `category` | `str \| None` | `None` | Category to filter (e.g., `"length"`, `"mass"`) |

### Returns

**`dict[str, list[str]]`** — Dictionary mapping category names to lists of unit symbols.

### Examples

```python
from variableplus import list_units

# All categories
list_units()
# → {"length": ["mm", "cm", "m", "km", ...], "mass": [...], ...}

# Specific category
list_units("length")
# → {"length": ["mm", "cm", "m", "km", "in", "ft", "yd", "mi", ...]}
```

---

## Complete Unit Tables

### Length (Base: meters)

| Symbol | Name | Factor to SI |
|--------|------|--------------|
| `nm` | nanometer | 10⁻⁹ m |
| `um` / `μm` | micrometer | 10⁻⁶ m |
| `mm` | millimeter | 0.001 m |
| `cm` | centimeter | 0.01 m |
| `m` | meter | 1 m (SI base) |
| `km` | kilometer | 1,000 m |
| `in` | inch | 0.0254 m |
| `ft` | foot | 0.3048 m |
| `yd` | yard | 0.9144 m |
| `mi` | mile | 1,609.344 m |
| `au` | astronomical unit | 1.496 × 10¹¹ m |
| `ly` | light-year | 9.461 × 10¹⁵ m |

### Mass (Base: kilograms)

| Symbol | Name | Factor to SI |
|--------|------|--------------|
| `mg` | milligram | 10⁻⁶ kg |
| `g` | gram | 0.001 kg |
| `kg` | kilogram | 1 kg (SI base) |
| `t` | metric tonne | 1,000 kg |
| `oz` | ounce | 0.0283495 kg |
| `lb` | pound | 0.453592 kg |

### Time (Base: seconds)

| Symbol | Name | Factor to SI |
|--------|------|--------------|
| `ms` | millisecond | 0.001 s |
| `s` | second | 1 s (SI base) |
| `min` | minute | 60 s |
| `h` / `hr` | hour | 3,600 s |
| `day` | day | 86,400 s |
| `week` | week | 604,800 s |
| `yr` | year | 31,557,600 s |

### Speed (Base: m/s)

| Symbol | Name | Factor to SI |
|--------|------|--------------|
| `m/s` | meter per second | 1 m/s (SI base) |
| `km/h` / `kph` | kilometer per hour | 0.2778 m/s |
| `mph` | miles per hour | 0.44704 m/s |
| `knot` / `kn` | knot | 0.514444 m/s |

### Area (Base: m²)

| Symbol | Name | Factor to SI |
|--------|------|--------------|
| `mm²` | square millimeter | 10⁻⁶ m² |
| `cm²` | square centimeter | 10⁻⁴ m² |
| `m²` | square meter | 1 m² (SI base) |
| `km²` | square kilometer | 10⁶ m² |
| `ha` | hectare | 10,000 m² |
| `acre` | acre | 4,046.86 m² |
| `ft²` | square foot | 0.092903 m² |

### Volume (Base: m³)

| Symbol | Name | Factor to SI |
|--------|------|--------------|
| `ml` | milliliter | 10⁻⁶ m³ |
| `L` / `l` | liter | 0.001 m³ |
| `m³` | cubic meter | 1 m³ (SI base) |
| `gal` | gallon (US) | 0.00378541 m³ |
| `qt` | quart | 0.000946353 m³ |
| `cup` | cup | 0.000236588 m³ |
| `fl_oz` | fluid ounce | 2.9574 × 10⁻⁵ m³ |

### Energy (Base: joules)

| Symbol | Name | Factor to SI |
|--------|------|--------------|
| `J` | joule | 1 J (SI base) |
| `kJ` | kilojoule | 1,000 J |
| `cal` | calorie | 4.184 J |
| `kcal` | kilocalorie | 4,184 J |
| `Wh` | watt-hour | 3,600 J |
| `kWh` | kilowatt-hour | 3,600,000 J |
| `eV` | electron volt | 1.602 × 10⁻¹⁹ J |
| `BTU` | British thermal unit | 1,055.06 J |

### Power (Base: watts)

| Symbol | Name | Factor to SI |
|--------|------|--------------|
| `W` | watt | 1 W (SI base) |
| `kW` | kilowatt | 1,000 W |
| `MW` | megawatt | 1,000,000 W |
| `hp` | horsepower | 745.7 W |

### Pressure (Base: pascals)

| Symbol | Name | Factor to SI |
|--------|------|--------------|
| `Pa` | pascal | 1 Pa (SI base) |
| `kPa` | kilopascal | 1,000 Pa |
| `bar` | bar | 100,000 Pa |
| `atm` | atmosphere | 101,325 Pa |
| `psi` | pounds per sq inch | 6,894.76 Pa |
| `mmHg` | millimeters of mercury | 133.322 Pa |

### Data (Base: bytes)

| Symbol | Name | Factor to SI |
|--------|------|--------------|
| `B` | byte | 1 B |
| `KB` | kilobyte | 1,024 B |
| `MB` | megabyte | 1,048,576 B |
| `GB` | gigabyte | 1,073,741,824 B |
| `TB` | terabyte | 1,099,511,627,776 B |

### Temperature (Non-linear)

| Symbol | Aliases | Description |
|--------|---------|-------------|
| `°C` | `C`, `celsius` | Celsius |
| `°F` | `F`, `fahrenheit` | Fahrenheit |
| `K` | `kelvin` | Kelvin |

Temperature uses non-linear conversion formulas:
- °C ↔ K: `K = °C + 273.15`
- °F ↔ K: `K = (°F - 32) × 5/9 + 273.15`

---

## Limitations

- **No compound units:** Cannot compute with complex derived units like `kg⋅m/s²` (Newtons). Use the numeric value directly.
- **No unit multiplication/division:** `5m × 3m` will not produce `15m²`. It only handles addition/subtraction of compatible units and direct conversion.
- **No currency:** Currency conversion is not supported (exchange rates change).
- **US gallon:** The gallon unit uses US gallon (3.785 L), not Imperial (4.546 L).
- **Binary data units:** Uses binary prefixes (1 KB = 1024 B), not decimal (1 kB = 1000 B).
