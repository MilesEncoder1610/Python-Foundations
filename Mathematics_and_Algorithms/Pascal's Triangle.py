"""Generate and display rows of Pascal's triangle."""

from math import comb

ops = {1: "Get The Pascal Triangle's Row", 2: "Print Pascal's Triangle upto given Rows"}


def pascal_print(row):
    """Yield centered, formatted rows from row zero through ``row``.

    Args:
        row: Zero-based index of the last row to include.

    Yields:
        One formatted string for each row.
    """
    w = len(str(comb(row, row // 2))) + 1
    for i in range(row + 1):
        yield "".join(f"{n:^{w}}" for n in pascal_row(i)).center(w * row)


def pascal_row(row):
    """Return the coefficients in a zero-based row of Pascal's triangle.

    Args:
        row: Zero-based row index.

    Returns:
        The row's coefficients as decimal strings.
    """
    num = 1
    line = ["1"]
    for j in range(row // 2):
        num = num * (row - j) // (j + 1)
        line.append(str(num))
    # Reflect the computed half, excluding the center when the row has one.
    return line + line[(-1 - (row + 1) % 2) :: -1]


def read_int(prompt):
    """Prompt until the user enters a positive integer.

    Args:
        prompt: Prompt shown before each input attempt.

    Returns:
        The validated positive integer.
    """
    val = input(prompt)
    while not val.isdigit() or not int(val):
        val = input("Invalid Input; Enter Again!: ")
    return int(val)


def main():
    """Run the interactive Pascal's triangle menu."""
    print("The Following Operations are Possible: ")
    for i, j in ops.items():
        print(f"{i}. {j}")
    choice = read_int("Which Option would you like? ")
    if choice == 1:
        row = read_int("Enter The Row Number From Pascal's Triangle: ")
        print(
            f"The {row}{'st' if row == 1 else 'nd' if row == 2 else 'rd' if row == 3 else 'th'} Row of Pascal's Triangle is: {' '.join(pascal_row(row - 1))}"
        )
    elif choice == 2:
        row = read_int("Enter The Number of Rows in Pascal's Triangle: ")
        print("\n".join(pascal_print(row - 1)))
    else:
        return print("No Correct Option Selected")


while True:
    main()
    val = input("Do You want to Try again?: ").lower()
    if val in {"yes", "y"}:
        continue
    break
