"""Calculator implementation with operation history and persistence.

This module provides the main Calculator class that combines operations
with history tracking and optional persistence to CSV files.
"""

from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

import pandas as pd

from app.calculator_config import CONFIG
from app.logger import get_logger
from app.operations import OperationFactory, OperationError

logger = get_logger(__name__)


class Calculator:
    """A calculator that tracks operation history.
    
    The calculator uses OperationFactory for arithmetic and maintains
    a history of operations that can be saved to/loaded from CSV.
    
    Example:
        calc = Calculator()
        result = calc.perform_operation("add", 2, 3)
        calc.save_history()  # auto-saves if CONFIG.AUTO_SAVE is True
    """
    
    def __init__(self):
        """Initialize an empty calculator history."""
        self._history: List[Dict[str, Any]] = []
        
    def perform_operation(
        self,
        operation: str,
        a: Union[int, float],
        b: Union[int, float]
    ) -> float:
        """Perform an arithmetic operation and record it in history.
        
        Args:
            operation: Operation name ('add', 'sub', 'mul', 'div')
            a: First operand
            b: Second operand
            
        Returns:
            Result of the operation
            
        Raises:
            OperationError: If operation is invalid or fails
        """
        try:
            op = OperationFactory.create(operation)
            result = round(op(a, b), CONFIG.PRECISION)
            
            # Record in history
            self._history.append({
                'timestamp': datetime.now(),
                'operation': operation,
                'operand1': a,
                'operand2': b,
                'result': result
            })
            
            if CONFIG.AUTO_SAVE:
                self.save_history()
                
            return result
            
        except OperationError:
            raise
        except Exception as e:
            raise OperationError(f"Operation failed: {e}")
    
    def get_history(self) -> pd.DataFrame:
        """Get operation history as a pandas DataFrame."""
        return pd.DataFrame(self._history)
    
    def save_history(self, filepath: Optional[Path] = None) -> None:
        """Save operation history to CSV file.
        
        Args:
            filepath: Optional specific save path. If None, uses
                     CONFIG.HISTORY_DIR/history.csv
        """
        if not self._history:
            logger.info("No history to save")
            return
            
        filepath = filepath or (CONFIG.HISTORY_DIR / "history.csv")
        df = self.get_history()
        
        # Limit size if needed
        if len(df) > CONFIG.MAX_HISTORY_SIZE:
            df = df.tail(CONFIG.MAX_HISTORY_SIZE)
            
        df.to_csv(
            filepath,
            index=False,
            encoding=CONFIG.DEFAULT_ENCODING
        )
        logger.info(f"Saved {len(df)} records to {filepath}")
    
    def load_history(self, filepath: Optional[Path] = None) -> None:
        """Load operation history from CSV file.
        
        Args:
            filepath: Optional specific file to load. If None, uses
                     CONFIG.HISTORY_DIR/history.csv
        """
        filepath = filepath or (CONFIG.HISTORY_DIR / "history.csv")
        
        if not filepath.exists():
            logger.info(f"No history file at {filepath}")
            return
            
        df = pd.read_csv(
            filepath,
            encoding=CONFIG.DEFAULT_ENCODING
        )
        self._history = df.to_dict('records')
        logger.info(f"Loaded {len(self._history)} records from {filepath}")
