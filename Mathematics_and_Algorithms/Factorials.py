"""Compare recursive, iterative, and prime-factorial implementations.

The interactive benchmark accepts integers from 0 through 15,000. Timings are
machine-dependent, and recursive runs that exceed the recursion limit are
reported as skipped.
"""

import sys
from time import perf_counter

# Permit deeper recursive benchmarks; individual runs may still exceed the limit.
sys.setrecursionlimit(15000)


def prime_helper(n):
    """Yield primes from 2 through the inclusive upper bound ``n``.

    Args:
        n: Inclusive upper bound for the generated primes.

    Yields:
        Prime integers in ascending order.
    """
    # Index i represents the integer i + 2.
    sieve = [True] * (n - 1)
    for i in range(n - 1):
        if sieve[i]:
            yield i + 2
            for j in range((i + 2) * (i + 2) - 2, n - 1, (i + 2)):
                sieve[j] = False


def fact_recursion(n):
    """Return ``n!`` using direct recursion.

    Args:
        n: A nonnegative integer.

    Returns:
        The factorial of ``n``.

    Raises:
        RecursionError: If the recursive call depth exceeds Python's limit.
    """
    if n == 0 or n == 1:
        return 1
    return n * fact_recursion(n - 1)


def fact_iteration(n):
    """Return ``n!`` by multiplying the integers from 2 through ``n``.

    Args:
        n: A nonnegative integer.

    Returns:
        The factorial of ``n``.
    """
    fact = 1
    for i in range(2, n + 1):
        fact *= i
    return fact


def fact_primes(n):
    """Return ``n!`` using prime exponents and pairwise factor products.

    Args:
        n: A nonnegative integer.

    Returns:
        The factorial of ``n``.
    """
    if n <= 2:
        return 1 if n < 2 else 2
    primes = prime_helper(n)
    arr, arr1 = [], []
    for prime in primes:
        temp = n
        exp = 0
        # Legendre's formula sums floor(n / prime**k), the exponent in n!.
        while temp:
            temp //= prime
            exp += temp
        if prime == 2:
            exp2 = exp
        else:
            arr.extend([prime] * exp)
    # Opposite-end pairing keeps the intermediate products closer in size.
    while len(arr) != 1:
        if len(arr) % 2:
            arr1.append(arr[len(arr) // 2])
        for j in range(len(arr) // 2):
            arr1.append(arr[j] * arr[len(arr) - j - 1])
        arr, arr1 = arr1, []
    return arr[0] << exp2  # Restore the removed power of two.


def read_num(txt):
    """Prompt until the user enters an integer from 0 through 15,000.

    Args:
        txt: Prompt shown before each input attempt.

    Returns:
        The validated integer.
    """
    a = input(txt)
    while not a.isdigit() or int(a) < 0 or int(a) > 15000:
        a = input("Given Data is Invalid/Too High; Try again!")
    return int(a)


Methods = {
    1: ("Naive Recursion", fact_recursion),
    2: ("Classic Iteration", fact_iteration),
    3: ("Prime Factorization", fact_primes),
}


def main():
    """Run the interactive factorial timing benchmark."""
    print("Welcome To The Playground for Testing the Different Factorial Algorithms!")
    print(
        "The Given Program aims to Show the speed with which Factorials can be computed..."
    )
    while True:
        print("\n".join(f"{i}. {j}" for i, (j, _) in Methods.items()))
        num = read_num("Enter The Number to find its Factorial: ")
        time = {}
        for j in Methods.values():
            t = perf_counter()
            try:
                # Scale repetitions inversely with n; use a larger batch for n = 0.
                for _ in range(100000 // num if num else 1000000):
                    j[1](num)
                time[j[0]] = (perf_counter() - t) / (100000 // num if num else 1000000)
            except RecursionError:
                time[j[0]] = "skipped"
        print(
            "Methods have been tested!\nThe Benchmark results obtained is as follows: "
        )
        print(
            "\n".join(
                f"{i}: {j} {'sec' if j != 'skipped' else ''}" for i, j in time.items()
            )
        )
        inp = input("Do you want to test again?: ")
        if inp not in {"yes", "y"}:
            break


if __name__ == "__main__":
    main()
