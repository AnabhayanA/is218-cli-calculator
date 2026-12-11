"""Command objects for calculation and history actions."""

from calculator.calculation import Calculation


class CalculateCommand:
    """Execute one calculation and record it only after it succeeds."""

    def __init__(
        self,
        calculation: Calculation,
        history: list[str],
        history_entry: str,
    ) -> None:
        self.calculation = calculation
        self.history = history
        self.history_entry = history_entry

    def execute(self) -> float:
        result = self.calculation.execute()
        self.history.append(f"{self.history_entry} = {result:g}")
        return result


class HistoryCommand:
    """Return a snapshot of successful calculations."""

    def __init__(self, history: list[str]) -> None:
        self.history = history

    def execute(self) -> list[str]:
        return self.history.copy()
