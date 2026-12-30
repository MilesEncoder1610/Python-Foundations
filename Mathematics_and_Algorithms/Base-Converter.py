"""Convert nonnegative integers between bases 2 through 36."""


def base_convert(num, base):
    """Represent a nonnegative integer in the requested base.

    Args:
        num: Nonnegative integer to convert.
        base: Target base from 2 through 36.

    Returns:
        The converted number as an uppercase string.
    """
    list1 = []
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    # Repeated division yields least-significant digits first.
    while num:
        list1.append(digits[num % base])
        num //= base
    return "".join(reversed(list1)) if list1 else "0"


def main():
    """Prompt for a number and bases, then print the converted representation."""
    try:
        base_org = int(input("Enter The Base in which Number will be Entered: "))
        base = int(input("Enter the Base to which You want to Convert: "))
        while base_org < 2 or base_org > 36:
            base_org = int(
                input("Given Base is not in [2, 36]! Give the Correct Base Now: ")
            )
        number = int(input(f"Enter Number in Base {base_org}: "), base_org)
        while base < 2 or base > 36:
            base = int(
                input("Given Base is not in [2, 36]! Give the Correct Base Now: ")
            )
        while number < 0:
            number = int(
                input("Given Number is Invalid! Give the Correct Number Now: "),
                base_org,
            )
    except ValueError:
        return print("Non-Numeric Data Entered! Exiting From Program....")
    ans = base_convert(number, base)
    print(f"The Final Number in Base {base} is: {ans}")


while True:
    main()
    var = input("Do you want to Run this program again?: ").lower()
    if var in {"yes", "y"}:
        continue
    break
