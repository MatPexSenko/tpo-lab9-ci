import pytest

from calculator import Calculator


@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [
        pytest.param(2, 3, 5, id="positive-integers"),
        pytest.param(-2, -3, -5, id="negative-integers"),
        pytest.param(-7, 4, -3, id="mixed-signs"),
        pytest.param(9, 0, 9, id="one-zero"),
        pytest.param(0, 0, 0, id="both-zero"),
        pytest.param(1.25, 0.5, 1.75, id="positive-fractions"),
        pytest.param(-1.25, -0.5, -1.75, id="negative-fractions"),
        pytest.param(2, -0.5, 1.5, id="integer-and-fraction"),
    ],
)
def test_add(left, right, expected):
    assert Calculator().add(left, right) == expected


@pytest.mark.parametrize(
    ("dividend", "divisor", "expected"),
    [
        pytest.param(12, 3, 4, id="whole-result"),
        pytest.param(7, 2, 3.5, id="fractional-result"),
        pytest.param(-9, 2, -4.5, id="negative-dividend"),
        pytest.param(6, -4, -1.5, id="negative-divisor"),
        pytest.param(-12, -3, 4, id="both-negative"),
        pytest.param(0, 5, 0, id="zero-dividend"),
        pytest.param(3.75, 1.5, 2.5, id="fractional-operands"),
    ],
)
def test_divide(dividend, divisor, expected):
    assert Calculator().divide(dividend, divisor) == expected


@pytest.mark.parametrize(
    ("dividend", "divisor"),
    [
        pytest.param(5, 0, id="integer-zero"),
        pytest.param(0, 0, id="zero-over-zero"),
        pytest.param(1.5, 0.0, id="floating-point-zero"),
        pytest.param(-1, -0.0, id="negative-floating-point-zero"),
    ],
)
def test_divide_by_zero_raises_error(dividend, divisor):
    with pytest.raises(ZeroDivisionError):
        Calculator().divide(dividend, divisor)


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        pytest.param(-7, False, id="negative"),
        pytest.param(0, False, id="zero"),
        pytest.param(1, False, id="one"),
        pytest.param(2, True, id="smallest-prime"),
        pytest.param(3, True, id="odd-prime"),
        pytest.param(4, False, id="even-composite"),
        pytest.param(9, False, id="square-of-three"),
        pytest.param(15, False, id="odd-composite"),
        pytest.param(25, False, id="square-of-five"),
        pytest.param(29, True, id="two-digit-prime"),
        pytest.param(49, False, id="square-of-seven"),
        pytest.param(121, False, id="square-of-eleven"),
        pytest.param(143, False, id="odd-composite-with-larger-factors"),
        pytest.param(104729, True, id="large-prime"),
    ],
)
def test_is_prime_number(number, expected):
    assert Calculator().is_prime_number(number) is expected
