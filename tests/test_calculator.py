"""Test calculator functionality including history and persistence.

This module demonstrates testing patterns with mocks, including:
- Mocking file operations (DataFrame.to_csv)
- Mocking configuration
- Patching datetime for deterministic timestamps
- Testing auto-save behavior
"""

from datetime import datetime
from pathlib import Path
from unittest.mock import Mock, patch

import pandas as pd
import pytest

from app.calculator import Calculator
from app.calculator_config import CalculatorConfig, CONFIG
from app.operations import OperationError


# Helper to create a mock config
def mock_config(**kwargs) -> CalculatorConfig:
    """Create a CalculatorConfig with test values."""
    defaults = {
        'LOG_DIR': Path('logs'),
        'HISTORY_DIR': Path('history'),
        'MAX_HISTORY_SIZE': 100,
        'AUTO_SAVE': False,
        'PRECISION': 2,
        'DEFAULT_ENCODING': 'utf-8'
    }
    return CalculatorConfig(**{**defaults, **kwargs})


def test_calculator_performs_operation():
    calc = Calculator()
    result = calc.perform_operation("add", 2, 3)
    assert result == 5


def test_calculator_rounds_to_config_precision():
    with patch('app.calculator.CONFIG', mock_config(PRECISION=1)):
        calc = Calculator()
        result = calc.perform_operation("div", 10, 3)
        assert result == 3.3  # rounded to 1 decimal


def test_calculator_maintains_history():
    calc = Calculator()
    calc.perform_operation("add", 2, 3)
    calc.perform_operation("mul", 4, 5)
    
    history = calc.get_history()
    assert len(history) == 2
    assert list(history['operation']) == ['add', 'mul']
    assert list(history['result']) == [5, 20]


@patch('app.calculator.CONFIG', mock_config(AUTO_SAVE=True))
@patch('pandas.DataFrame.to_csv')
def test_auto_save_enabled(mock_to_csv):
    """Test that operations auto-save when configured."""
    calc = Calculator()
    calc.perform_operation("add", 2, 3)
    
    mock_to_csv.assert_called_once()


@patch('app.calculator.CONFIG', mock_config(AUTO_SAVE=False))
@patch('pandas.DataFrame.to_csv')
def test_manual_save(mock_to_csv):
    """Test explicit history saving."""
    calc = Calculator()
    calc.perform_operation("add", 2, 3)
    calc.save_history()
    
    mock_to_csv.assert_called_once()


@patch('app.calculator.CONFIG', mock_config(MAX_HISTORY_SIZE=2, AUTO_SAVE=False))
def test_history_size_limit():
    """Test that history is truncated to MAX_HISTORY_SIZE."""
    calc = Calculator()
    
    # Add 3 operations (should keep only last 2)
    calc.perform_operation("add", 1, 2)
    calc.perform_operation("sub", 3, 4)
    calc.perform_operation("mul", 5, 6)
    
    # Save history - should truncate to last 2
    calc.save_history()
    
    # Load saved history - should only have last 2 entries
    calc = Calculator()
    calc.load_history()
    
    history = calc.get_history()
    assert len(history) == 2  # Only last 2 saved
    assert list(history['operation']) == ['sub', 'mul']


@patch('pandas.read_csv')
def test_load_history(mock_read_csv):
    """Test loading history from CSV."""
    # Prepare mock data
    mock_data = pd.DataFrame({
        'timestamp': ['2025-10-26 10:00:00'],
        'operation': ['add'],
        'operand1': [2],
        'operand2': [3],
        'result': [5]
    })
    mock_read_csv.return_value = mock_data
    
    calc = Calculator()
    calc.load_history()
    
    history = calc.get_history()
    assert len(history) == 1
    assert history.iloc[0]['operation'] == 'add'
    assert history.iloc[0]['result'] == 5


def test_save_empty_history():
    """Test saving when no operations performed."""
    calc = Calculator()
    calc.save_history()  # Should log but not error


def test_load_nonexistent_history():
    """Test loading when history file doesn't exist."""
    calc = Calculator()
    calc.load_history(Path('nonexistent.csv'))  # Should log but not error


def test_invalid_division_operands():
    """Test division with invalid operand types."""
    calc = Calculator()
    with pytest.raises(OperationError) as exc:
        calc.perform_operation("div", "not", "numbers")
    assert "invalid operands" in str(exc.value)


@patch('app.calculator_config.load_dotenv')
def test_config_without_dotenv(mock_load_dotenv):
    """Test config loads with defaults when dotenv fails."""
    mock_load_dotenv.side_effect = ImportError("No module 'dotenv'")
    config = CalculatorConfig.from_env()
    assert config.PRECISION == 2  # default value
    assert isinstance(config.LOG_DIR, Path)