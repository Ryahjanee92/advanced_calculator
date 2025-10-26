"""Configuration settings for the calculator package.

This module provides a central location for all calculator configuration,
loaded from environment variables with sensible defaults. Values can be
overridden via environment variables or .env file.

Usage:
    from app.calculator_config import CONFIG
    print(f"Saving history to {CONFIG.HISTORY_DIR}")
"""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Union

try:
    from dotenv import load_dotenv
    load_dotenv()  # load from .env if available
except ImportError:
    pass  # dotenv is optional


@dataclass(frozen=True)
class CalculatorConfig:
    """Immutable calculator configuration loaded from environment."""
    
    # Directory paths (relative to project root or absolute)
    LOG_DIR: Path
    HISTORY_DIR: Path
    
    # History settings
    MAX_HISTORY_SIZE: int
    AUTO_SAVE: bool
    
    # Calculation settings
    PRECISION: int
    DEFAULT_ENCODING: str
    
    @classmethod
    def from_env(cls) -> 'CalculatorConfig':
        """Create config instance from environment variables with defaults."""
        
        # Helper to convert relative paths to absolute from project root
        def normalize_path(path: Union[str, Path]) -> Path:
            path = Path(path)
            if not path.is_absolute():
                path = Path(__file__).parent.parent / path
            return path
        
        return cls(
            LOG_DIR=normalize_path(
                os.getenv("CALCULATOR_LOG_DIR", "logs")
            ),
            HISTORY_DIR=normalize_path(
                os.getenv("CALCULATOR_HISTORY_DIR", "history")
            ),
            MAX_HISTORY_SIZE=int(
                os.getenv("CALCULATOR_MAX_HISTORY_SIZE", 100)
            ),
            AUTO_SAVE=os.getenv(
                "CALCULATOR_AUTO_SAVE", "true"
            ).lower() == "true",
            PRECISION=int(
                os.getenv("CALCULATOR_PRECISION", 2)
            ),
            DEFAULT_ENCODING=os.getenv(
                "CALCULATOR_DEFAULT_ENCODING", "utf-8"
            ),
        )


# Global config instance - import this to access settings
CONFIG = CalculatorConfig.from_env()

# Create required directories
CONFIG.LOG_DIR.mkdir(parents=True, exist_ok=True)
CONFIG.HISTORY_DIR.mkdir(parents=True, exist_ok=True)