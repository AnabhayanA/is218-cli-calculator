import builtins
import runpy

import pytest

from calculator import cli


def run_cli(monkeypatch, capsys, commands):
    inputs = iter(commands)
    monkeypatch.setattr(builtins, "input", lambda _prompt="": next(inputs))
    cli.main()
    return capsys.readouterr().out


def test_cli_calculates_all_operations_and_records_history(monkeypatch, capsys):
    output = run_cli(
        monkeypatch,
        capsys,
        ["add 5 3", "subtract 5 2", "multiply 3 4", "divide 6 2", "history", "exit"],
    )

    assert "Result: 8" in output
    assert "Result: 3" in output
    assert "Result: 12" in output
    assert "History:" in output
    assert "add 5 3 = 8" in output
    assert "subtract 5 2 = 3" in output
    assert "multiply 3 4 = 12" in output
    assert "divide 6 2 = 3" in output
    assert output.endswith("Goodbye!\n")


def test_cli_handles_unknown_command_and_continues(monkeypatch, capsys):
    output = run_cli(monkeypatch, capsys, ["power 2 3", "add 2 3", "exit"])

    assert "Unknown command: power" in output
    assert "Result: 5" in output


def test_cli_accepts_decimal_and_negative_operands(monkeypatch, capsys):
    output = run_cli(monkeypatch, capsys, ["add -1.5 2.25", "exit"])

    assert "Result: 0.75" in output


@pytest.mark.parametrize(
    ("command", "message"),
    [
        ("add 4", "Usage: add <number> <number>"),
        ("add 4 2 1", "Usage: add <number> <number>"),
        ("add nope 2", "Invalid number"),
        ("divide 5 0", "Cannot divide by zero"),
        ("history extra", "Usage: history"),
        ("exit now", "Usage: exit"),
    ],
)
def test_cli_reports_errors_and_keeps_running(monkeypatch, capsys, command, message):
    output = run_cli(monkeypatch, capsys, [command, "add 1 1", "exit"])

    assert message in output
    assert "Result: 2" in output


def test_cli_skips_blank_lines_and_shows_empty_history(monkeypatch, capsys):
    output = run_cli(monkeypatch, capsys, ["   ", "history", "exit"])

    assert "History is empty." in output


def test_cli_ends_cleanly_on_eof(monkeypatch, capsys):
    monkeypatch.setattr(builtins, "input", lambda _prompt="": (_ for _ in ()).throw(EOFError))

    cli.main()

    assert capsys.readouterr().out.endswith("Goodbye!\n")


def test_module_entry_point_starts_cli(monkeypatch, capsys):
    monkeypatch.setattr(builtins, "input", lambda _prompt="": "exit")

    runpy.run_module("calculator.__main__", run_name="__main__")

    assert "CLI Calculator" in capsys.readouterr().out
