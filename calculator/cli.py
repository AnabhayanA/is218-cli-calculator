"""Input loop and user-facing command handling."""

from calculator.calculation import ArithmeticCalculation
from calculator.commands import CalculateCommand, HistoryCommand
from calculator.operations import Operations

OPERATIONS = {
    "add": Operations.add,
    "subtract": Operations.subtract,
    "multiply": Operations.multiply,
    "divide": Operations.divide,
}


def _format_number(value: float) -> str:
    """Format integral results without a trailing decimal point."""
    return f"{value:g}"


def _run_calculation(parts: list[str], history: list[str]) -> None:
    command_name = parts[0]
    if len(parts) != 3:
        print(f"Usage: {command_name} <number> <number>")
        return

    try:
        a = float(parts[1])
        b = float(parts[2])
    except ValueError:
        print("Invalid number: enter two valid numbers.")
        return

    operation = OPERATIONS[command_name]
    calculation = ArithmeticCalculation.create(a, b, operation)
    # Input selects a strategy, the factory creates a calculation, and the
    # command executes it and records the successful result in history.
    history_entry = f"{command_name} {_format_number(a)} {_format_number(b)}"
    command = CalculateCommand(calculation, history, history_entry)
    try:
        print(f"Result: {_format_number(command.execute())}")
    except ValueError as error:
        print(error)


def main() -> None:
    """Read commands until exit or end-of-input."""
    history: list[str] = []
    print("CLI Calculator. Commands: add, subtract, multiply, divide, history, exit.")

    while True:
        try:
            line = input("> ")
        except EOFError:
            print("Goodbye!")
            return

        parts = line.split()
        if not parts:
            continue

        command_name = parts[0].lower()
        if command_name == "exit":
            if len(parts) != 1:
                print("Usage: exit")
                continue
            print("Goodbye!")
            return
        if command_name == "history":
            if len(parts) != 1:
                print("Usage: history")
                continue
            entries = HistoryCommand(history).execute()
            if entries:
                print("History:")
                for entry in entries:
                    print(entry)
            else:
                print("History is empty.")
            continue
        if command_name not in OPERATIONS:
            print(f"Unknown command: {command_name}")
            continue
        _run_calculation([command_name, *parts[1:]], history)
