# CLI Calculator: OOP, Design Patterns, and Testing

## Setup and use

Use Python 3.12 or newer. From the project folder, run:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m calculator
```

On macOS or Linux, activate the environment with `source .venv/bin/activate`.

Commands:

```text
add 5 3       -> Result: 8
subtract 5 2  -> Result: 3
multiply 3 4  -> Result: 12
divide 6 2    -> Result: 3
history       -> lists successful calculations
exit          -> ends the program
```

The calculator accepts decimal and negative values. It reports invalid commands, operand counts, invalid numbers, and division by zero, then keeps running. End-of-input also exits cleanly. Only successful calculations enter history.

Run the full test and coverage check with:

```powershell
python -m pytest --cov=calculator --cov-report=term-missing --cov-fail-under=100
```

## Design notes

### OOP ideas

- **Encapsulation:** `ArithmeticCalculation` stores the two values and the selected function it needs to execute. `HistoryCommand` returns a copy so callers cannot mutate the stored history through its result.
- **Abstraction:** `Calculation` is an abstract contract requiring `execute()`; commands can work with a calculation that follows that contract.
- **Inheritance:** `ArithmeticCalculation` inherits the shared initializer and `create()` factory from `Calculation`.
- **Polymorphism:** `CalculateCommand` calls `execute()` on its calculation, so another compatible `Calculation` implementation can supply its own behavior.
- **Composition:** `CalculateCommand` contains a calculation, and the calculation contains an operation function.

### SOLID ideas

- **Single responsibility:** `Operations` performs arithmetic, `ArithmeticCalculation` applies an operation, command objects coordinate actions, and `cli.main()` handles input and output.
- **Open/closed:** A new arithmetic function can be added to `Operations` and registered in `OPERATIONS` without changing calculation or command execution.
- **Liskov substitution:** Any concrete calculation used by `CalculateCommand` must honor `execute()` by returning a number or raising an appropriate error.
- **Interface segregation:** The calculation contract requires only `execute()`; it does not force unrelated methods on implementations.
- **Dependency inversion:** `CalculateCommand` depends on the `Calculation` contract, while a calculation receives its operation as a callable rather than hard-coding addition.

### Methods and patterns

- **Static methods:** `Operations.add`, `subtract`, `multiply`, and `divide` use only their arguments, so they do not need instance or class state.
- **Class method:** `Calculation.create()` uses `cls` to build the concrete class that calls it. This is the Factory Method used by the program.
- **Instance method:** `ArithmeticCalculation.execute()` uses this calculation's saved values and operation.
- **Strategy:** The CLI maps the user's operation name to a function, and the calculation invokes that selected function.
- **Command:** `CalculateCommand` represents a calculation action and records it after success. `HistoryCommand` represents a request to read history.

Subtraction, multiplication, and division use the same calculation execution path as addition. The CLI chooses a different function, while `ArithmeticCalculation.execute()` remains unchanged.

## Coverage exclusions

`Calculation.execute()` has `# pragma: no cover` because an abstract placeholder has no concrete behavior to execute. The concrete implementation is covered by tests. No working module is excluded.

## GitHub Actions run

After creating a public repository and pushing this project, open its **Actions** tab and verify that the latest **Calculator tests** run passes. Add the link to the successful run here before submitting:

Actions run: https://github.com/AnabhayanA/is218-cli-calculator/actions/runs/48695703117

## Submission

Submit this repository's GitHub URL in Canvas after pushing all files and confirming the latest Actions run passes. Do not submit the instructor's repository URL or only the Actions URL.
