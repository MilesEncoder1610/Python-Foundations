"""Compare several algorithms for generating Fibonacci numbers."""

from collections import deque
from functools import cache
from time import perf_counter_ns as perf_counter

import numpy as np

# Assumption: for Non-Negative Integer Inputs only


def fibo_doubling(n):
    """Return the ``n``th Fibonacci number using fast doubling.

    Args:
        n: Nonnegative index, with ``F(0) = 0`` and ``F(1) = 1``.

    Returns:
        ``F(n)``.
    """
    a, b = 0, 1
    for i in bin(n)[2::]:
        # These formulas produce F(2k+1), F(2k+2); a zero bit shifts back once.
        a, b = a * a + b * b, b * (2 * a + b)
        if i == "0":
            a, b = b - a, a
    return a


def fibo_iterative(n):
    """Yield the first ``n`` Fibonacci values, beginning with ``F(0)``.

    Args:
        n: Number of values to yield.

    Yields:
        ``F(0)`` through ``F(n - 1)``.
    """
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def fibo_matrix(n):
    """Return the ``n``th Fibonacci number using matrix exponentiation.

    Args:
        n: Nonnegative Fibonacci index.

    Returns:
        ``F(n)``.
    """
    if n < 2:
        return n
    # NumPy's fixed-width integers overflow beyond F(92); use Python integers.
    matrix = np.array([1, 1, 1, 0], dtype=int if n <= 92 else object).reshape(2, 2)
    return np.linalg.matrix_power(matrix, n - 1)[0, 0]


@cache
def fibo_memoized(n):
    """Return ``F(n)`` using recursive calls cached by ``functools.cache``.

    Args:
        n: Nonnegative Fibonacci index.

    Returns:
        ``F(n)``.
    """
    if n < 2:
        return n
    return fibo_memoized(n - 1) + fibo_memoized(n - 2)


def fibo_recursive(n):
    """Return ``F(n)`` using uncached, exponential-time recursion.

    Args:
        n: Nonnegative Fibonacci index.

    Returns:
        ``F(n)``.
    """
    if n < 2:
        return n
    return fibo_recursive(n - 1) + fibo_recursive(n - 2)


def fibo_tabulative(n):
    """Return ``F(n)`` by building the sequence iteratively in a list.

    Args:
        n: Nonnegative Fibonacci index.

    Returns:
        ``F(n)``.
    """
    fibo = [0, 1]
    if n < 2:
        return fibo[n]
    for _ in range(n - 1):
        fibo.append(fibo[-1] + fibo[-2])
    return fibo[-1]


def time_count(operation):
    """Return the elapsed time for one zero-argument operation in nanoseconds.

    Args:
        operation: Callable to execute once.

    Returns:
        Elapsed time in nanoseconds.
    """
    start = perf_counter()
    operation()
    return perf_counter() - start


def main():
    """Run the interactive Fibonacci-method timing comparison."""
    n = int(input("Enter a Number to know which Method is Faster!: "))
    while n <= 10 or n > 40:
        n = int(
            input(
                "Too Small/Invalid number; Try again!: "
                if n <= 10
                else "Too Huge; Recursion is painfully Slow; Try again!: "
            )
        )
    dict1 = {
        1: ("Fast Doubling Method", time_count(lambda: fibo_doubling(n))),
        2: (
            "Iterative Method",
            time_count(lambda: deque(fibo_iterative(n), maxlen=0)),
        ),
        3: ("Matrix Multiplication Method", time_count(lambda: fibo_matrix(n))),
        4: ("Memoization Method", time_count(lambda: fibo_memoized(n))),
        5: ("Tabulation Method", time_count(lambda: fibo_tabulative(n))),
        6: ("Recursive Method", time_count(lambda: fibo_recursive(n))),
    }
    print(
        "Welcome to the Official Comparison between the different Fibonacci Generators🏁"
    )
    print("The Time Taken ⏱️ by each of them Methods is: ")
    for i, (j, k) in dict1.items():
        print(f"{i}. {j}: {k} ns")
    yes = input("Do You want to see The Numbers?🤔: ")
    if yes.strip().lower() in {"yes", "y"}:
        print(
            *(
                f"The Fibonacci Number {i} is: {val}"
                for i, val in enumerate(fibo_iterative(n), 1)
            ),
            sep="\n",
        )
    return print("Exiting from This Comparison Method! Hope you Like it! Thank you🙏")


main()
