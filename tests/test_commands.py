import pytest

from calculator.calculation import ArithmeticCalculation
from calculator.commands import CalculateCommand, HistoryCommand


def test_calculate_command_returns_result_and_records_success():
    history = []
    calculation = ArithmeticCalculation.create(5, 3, lambda a, b: a + b)
    command = CalculateCommand(calculation, history, "add 5 3")

    assert command.execute() == 8
    assert history == ["add 5 3 = 8"]


def test_calculate_command_does_not_record_failed_calculation():
    history = []

    def fail(a, b):
        raise ValueError("calculation failed")

    command = CalculateCommand(
        ArithmeticCalculation.create(1, 0, fail), history, "divide 1 0"
    )
    with pytest.raises(ValueError, match="calculation failed"):
        command.execute()
    assert history == []


def test_history_command_returns_copy_of_history():
    history = ["add 5 3 = 8"]
    result = HistoryCommand(history).execute()

    assert result == ["add 5 3 = 8"]
    assert result is not history
    result.append("changed")
    assert history == ["add 5 3 = 8"]


def test_history_command_returns_empty_copy():
    history = []
    result = HistoryCommand(history).execute()

    assert result == []
    assert result is not history
