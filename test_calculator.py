import pytest

from calculator import add, divide, multiply, subtract


@pytest.mark.parametrize(
    ("operation", "left", "right", "expected"),
    [
        (add, 2, 3, 5),
        (subtract, 7, 4, 3),
        (multiply, 3, 4, 12),
        (divide, 8, 2, 4),
    ],
)
def test_arithmetic_operations(operation, left, right, expected):
    assert operation(left, right) == expected


def test_divide_by_zero_raises_error():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
