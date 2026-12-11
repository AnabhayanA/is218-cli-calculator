import pytest

from calculator.operations import Operations


@pytest.mark.parametrize(
    ("method", "a", "b", "expected"),
    [
        (Operations.add, 5, 3, 8),
        (Operations.add, 1.5, 2.25, 3.75),
        (Operations.add, -5, 0, -5),
        (Operations.subtract, 5, 3, 2),
        (Operations.subtract, -2.5, -1, -1.5),
        (Operations.multiply, 5, 3, 15),
        (Operations.multiply, -2, 3, -6),
        (Operations.divide, 6, 3, 2),
        (Operations.divide, 5, 2, 2.5),
        (Operations.divide, 0, 5, 0),
    ],
)
def test_operations(method, a, b, expected):
    assert method(a, b) == expected


def test_divide_by_zero_raises_helpful_error():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        Operations.divide(4, 0)
