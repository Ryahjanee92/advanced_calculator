# Advanced Calculator

A Python calculator package with logging, history tracking, and configuration management.

## Quick Start

```python
from app.calculator import Calculator

# Create a calculator instance
calc = Calculator()

# Perform basic operations
result = calc.perform_operation("add", 2, 3)
print(f"2 + 3 = {result}")  # Output: 2 + 3 = 5

# Operations: "add", "sub", "mul", "div"
result = calc.perform_operation("mul", 4, 2.5)
print(f"4 * 2.5 = {result}")  # Output: 4 * 2.5 = 10.0

# History is saved automatically (configurable)
history = calc.get_history()
print("Recent operations:")
print(history)
```

## Features

- Basic arithmetic operations (+, -, *, /)
- Operation history with pandas DataFrame
- Configurable logging (file + console)
- Environment-based configuration
- >95% test coverage

## Development

1. Clone and activate virtualenv:
   ```bash
   git clone https://github.com/Ryahjanee92/advanced_calculator.git
   cd advanced_calculator
   python -m venv venv
   ./venv/Scripts/Activate.ps1  # Windows
   pip install -r requirements.txt
   ```

2. Run tests:
   ```bash
   pytest -v  # verbose
   pytest -q  # quiet
   ```

3. Check coverage:
   ```bash
   pytest --cov=app --cov-report=term-missing
   ```

See `.github/copilot-instructions.md` for detailed development guidance.
