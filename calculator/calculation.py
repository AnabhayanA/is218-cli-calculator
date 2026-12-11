"""Calculation abstractions and their concrete arithmetic implementation."""

from abc import ABC, abstractmethod
from collections.abc import Callable


class Calculation(ABC):
    """Shared contract for calculations accepted by calculation commands."""

    def __init__(
        self,
        a: float,
        b: float,
        operation: Callable[[float, float], float],
    ) -> None:
        self.a = a
        self.b = b
        self.operation = operation

    @classmethod
    def create(
        cls,
        a: float,
        b: float,
        operation: Callable[[float, float], float],
    ) -> "Calculation":
        """Factory method: build an instance of the concrete calling class."""
        return cls(a, b, operation)

    @abstractmethod
    def execute(self) -> float:  # pragma: no cover
        """Return this calculation's numeric result."""
        raise NotImplementedError


class ArithmeticCalculation(Calculation):
    """A calculation that applies its selected arithmetic function."""

    def execute(self) -> float:
        return self.operation(self.a, self.b)
