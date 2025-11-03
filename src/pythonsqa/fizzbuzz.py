def fizzbuzz(n: int) -> str:
    """
    Return "Fizz" for multiples of 3, "Buzz" for multiples of 5,
    "FizzBuzz" for multiples of both, else the number as a string.

    Raises:
        TypeError: if n is not an int
        ValueError: if n <= 0
    """
    if not isinstance(n, int):
        raise TypeError("n must be an int")
    if n <= 0:
        raise ValueError("n must be a positive integer")

    out = ""
    if n % 3 == 0:
        out += "Fizz"
    if n % 5 == 0:
        out += "Buzz"
    return out or str(n)


def fizzbuzz_range(start: int, stop: int) -> list[str]:
    """
    Inclusive start, inclusive stop — returns a list of fizzbuzz strings.

    Example:
        fizzbuzz_range(1, 5) -> ["1", "2", "Fizz", "4", "Buzz"]

    Raises:
        ValueError: if start <= 0, stop <= 0, or start > stop
    """
    if start <= 0 or stop <= 0:
        raise ValueError("start and stop must be positive integers")
    if start > stop:
        raise ValueError("start must be <= stop")

    return [fizzbuzz(i) for i in range(start, stop + 1)]
