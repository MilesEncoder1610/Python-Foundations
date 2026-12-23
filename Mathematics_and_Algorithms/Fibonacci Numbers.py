from collections import deque
from functools import cache
from time import perf_counter_ns as perf_counter

import numpy as np

# Assumption: for Non-Negative Integer Inputs only


def fibo_doubling(n):
    a, b = 0, 1
    for i in bin(n)[2::]:
        a, b = a * a + b * b, b * (2 * a + b)
        if i == "0":
            a, b = b - a, a
    return a


def fibo_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def fibo_matrix(n):
    if n < 2:
        return n
    Matrix = np.array([1, 1, 1, 0], dtype=int if n <= 92 else object).reshape(2, 2)
    return np.linalg.matrix_power(Matrix, n - 1)[0, 0]


@cache
def fibo_memoized(n):
    if n < 2:
        return n
    return fibo_memoized(n - 1) + fibo_memoized(n - 2)


def fibo_recursive(n):
    if n < 2:
        return n
    return fibo_recursive(n - 1) + fibo_recursive(n - 2)


def fibo_tabulative(n):
    fibo = [0, 1]
    if n < 2:
        return fibo[n]
    for _ in range(n - 1):
        fibo.append(fibo[-1] + fibo[-2])
    return fibo[-1]


def time_count(operation):
    start = perf_counter()
    operation()
    return perf_counter() - start


def main():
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
                f"The {i}th Fibonacci Number is: {val}"
                for i, val in enumerate(fibo_iterative(n), 1)
            ),
            sep="\n",
        )
    return print("Exiting from This Comparison Method! Hope you Like it! Thank you🙏")


main()
