from math import prod


def fact_recursion(n):
    if n == 0 or n == 1:
        return 1
    return n * fact_recursion(n - 1)


def fact_iteration(n):
    prod = 1
    for i in range(2, n + 1):
        prod *= i
    return prod


def prime_helper(n):
    list1 = [True] * (n - 1)
    for i in range(n - 1):
        if list1[i]:
            yield i + 2
            for j in range(i * (i + 4) + 2, n - 1, i + 2):
                list1[j] = False


def fact_primes(n):
    primes = prime_helper(n)
    expo = {}
    for i in primes:
        temp = n
        exp = 0
        while temp:
            temp //= i
            exp += temp
        expo[exp] = [i] if exp not in expo else expo[exp].append(i)
    return prod(expo[j] ** j for j in expo)
