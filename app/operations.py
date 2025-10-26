
"""Basic arithmetic operations and a factory for creating operation callables.

This module provides a tiny `OperationFactory` used by tests and the calculator
orchestrator. Keep implementations simple and deterministic so unit tests stay
small and fast.

Public API:
- OperationError: Exception raised for invalid operations or invalid inputs.
- OperationFactory.create(name): return a callable f(a, b) -> result

Supported operation names: 'add', 'sub', 'mul', 'div'.
"""

from typing import Callable
from app.logger import get_logger


logger = get_logger(__name__)


class OperationError(Exception):
    """Raised when an invalid operation is requested or an operation fails."""


class OperationFactory:
    """Create arithmetic operation callables by name.

    Example:
        add = OperationFactory.create('add')
        assert add(1, 2) == 3
    """

    @staticmethod
    def create(name: str) -> Callable[[float, float], float]:
        key = (name or "").strip().lower()
        logger.debug(f"Creating operation: {key}")

        if key == "add":
            def _add(a, b):
                logger.debug(f"Adding {a} + {b}")
                result = a + b
                logger.info(f"Result of {a} + {b} = {result}")
                return result
            return _add

        if key == "sub":
            def _sub(a, b):
                logger.debug(f"Subtracting {a} - {b}")
                result = a - b
                logger.info(f"Result of {a} - {b} = {result}")
                return result
            return _sub

        if key == "mul":
            def _mul(a, b):
                logger.debug(f"Multiplying {a} * {b}")
                result = a * b
                logger.info(f"Result of {a} * {b} = {result}")
                return result
            return _mul

        if key == "div":
            def _div(a, b):
                logger.debug(f"Dividing {a} / {b}")
                try:
                    if b == 0:
                        msg = "division by zero"
                        logger.error(msg)
                        raise OperationError(msg)
                    result = a / b
                    logger.info(f"Result of {a} / {b} = {result}")
                    return result
                except TypeError as e:
                    msg = "invalid operands for division"
                    logger.error(f"{msg}: {e}")
                    raise OperationError(msg)

            return _div

        msg = f"unsupported operation: {name!s}"
        logger.error(msg)
        raise OperationError(msg)
