import pytest

from pythonsqa.fizzbuzz import fizzbuzz, fizzbuzz_range


@pytest.mark.parametrize(
    "n, expected",
    [
        (1, "1"),
        (2, "2"),
        (3, "Fizz"),
        (4, "4"),
        (5, "Buzz"),
        (6, "Fizz"),
        (10, "Buzz"),
        (15, "FizzBuzz"),
        (30, "FizzBuzz"),
        (98, "98"),
        (99, "Fizz"),
        (100, "Buzz"),
    ],
)
def test_fizzbuzz_values(n, expected):
    assert fizzbuzz(n) == expected


def test_fizzbuzz_type_error():
    with pytest.raises(TypeError):
        fizzbuzz("3")  # type: ignore[arg-type]


@pytest.mark.parametrize("bad", [0, -1, -15])
def test_fizzbuzz_non_positive(bad):
    with pytest.raises(ValueError):
        fizzbuzz(bad)


def test_fizzbuzz_range_basic():
    assert fizzbuzz_range(1, 5) == ["1", "2", "Fizz", "4", "Buzz"]


def test_fizzbuzz_range_includes_both_ends():
    out = fizzbuzz_range(14, 16)
    assert out == ["14", "FizzBuzz", "16"]


@pytest.mark.parametrize("start, stop", [(0, 5), (1, 0), (-3, 5)])
def test_fizzbuzz_range_positive_only(start, stop):
    with pytest.raises(ValueError):
        fizzbuzz_range(start, stop)


def test_fizzbuzz_range_start_le_stop():
    with pytest.raises(ValueError):
        fizzbuzz_range(10, 1)
