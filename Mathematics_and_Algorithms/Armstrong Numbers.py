"""Check user-entered nonnegative integers for the Armstrong property."""


def is_armstrong(num):
    """Return whether a decimal digit string is an Armstrong number.

    Args:
        num: A nonempty string containing decimal digits.

    Returns:
        ``True`` if the sum of each digit raised to the string length equals
        the represented integer; otherwise, ``False``.
    """
    return sum(int(i) ** len(num) for i in num) == int(num)


def main():
    """Prompt for numbers and report whether each is an Armstrong number."""
    print("Welcome to The Program for Checking Armstrong Numbers🙏")
    while True:
        number = input("Enter Your desired Number: ")
        while not number.isdigit():
            number = input("Entered Input is Invalid! Try again: ")
        print(
            f"The Number of yours is {'' if is_armstrong(number) else 'not '}an Armstrong Number!"
        )
        inp = input("Do you want to Enter more Numbers?: ")
        if inp not in {"yes", "y"}:
            return print("Exiting from Program; Bye👋")


main()
