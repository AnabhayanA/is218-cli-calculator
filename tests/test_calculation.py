import pytest

from calculator.calculation import ArithmeticCalculation, Calculation
from calculator.operations import Operations


def test_factory_creates_concrete_calculation_with_given_values_and_operation():
    calculation = ArithmeticCalculation.create(7, 2, Operations.subtract)

    assert isinstance(calculation, ArithmeticCalculation)
    assert calculation.a == 7
    assert calculation.b == 2
    assert calculation.operation is Operations.subtract
    assert calculation.execute() == 5


def test_abstract_calculation_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Calculation(1, 2, Operations.add)


@pytest.mark.parametrize(
    ("operation", "expected"),
    [(Operations.add, 8), (Operations.multiply, 15)],
)
def test_calculation_uses_the_supplied_strategy(operation, expected):
    calculation = ArithmeticCalculation.create(5, 3, operation)

    assert calculation.execute() == expected
