"""Logging configuration for the calculator package.

This module provides a pre-configured logger that outputs to both console
and file, with timestamps and operation details. Usage:

    from app.logger import get_logger
    logger = get_logger(__name__)
    logger.info('Starting calculation...')
"""

import logging
import sys
from datetime import datetime
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Optional

from app.calculator_config import CONFIG

# Configure default log file with date
DEFAULT_LOG_FILE = CONFIG.LOG_DIR / f"calculator-{datetime.now():%Y-%m-%d}.log"

def get_logger(name: str, log_file: Optional[str] = None) -> logging.Logger:
    """Get a logger instance configured for both console and file output.
    
    Args:
        name: Logger name (typically __name__ from calling module)
        log_file: Optional path to log file. If None, uses default path
                 under logs/ with current date.
    
    Returns:
        A configured logger instance with both console and file handlers.
    """
    logger = logging.getLogger(name)
    
    # Only configure if no handlers exist
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)
        
        # Format with timestamp, level, logger name
        fmt = logging.Formatter(
            "%(asctime)s | %(levelname)8s | %(name)s | %(message)s"
        )
        
        # Console handler - INFO and above
        console = logging.StreamHandler(sys.stdout)
        console.setLevel(logging.INFO)
        console.setFormatter(fmt)
        logger.addHandler(console)
        
        # File handler - DEBUG and above
        file_path = log_file or DEFAULT_LOG_FILE
        file_handler = RotatingFileHandler(
            file_path,
            maxBytes=1024 * 1024,  # 1MB
            backupCount=5
        )
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(fmt)
        logger.addHandler(file_handler)
    
    return logger

# Example usage in calculator.py:
#
# from app.logger import get_logger
# logger = get_logger(__name__)
#
# def add(a, b):
#     logger.debug(f"Adding {a} + {b}")
#     result = a + b
#     logger.info(f"Result of {a} + {b} = {result}")
#     return result