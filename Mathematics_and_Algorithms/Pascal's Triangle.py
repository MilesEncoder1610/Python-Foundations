from math import comb

ops = {1: "Get The Pascal Triangle's Row", 2: "Print Pascal's Triangle upto given Rows"}


def Pascal_print(row):
    w = len(str(comb(row, row // 2))) + 1
    for i in range(row + 1):
        yield "".join(f"{n:^{w}}" for n in Pascal_row(i)).center(w * row)


def Pascal_row(row):
    num = 1
    line = ["1"]
    for j in range(row // 2):
        num = num * (row - j) // (j + 1)
        line.append(str(num))
    return line + line[(-1 - (row + 1) % 2) :: -1]


def read_int(prompt):
    val = input(prompt)
    while not val.isdigit() or not int(val):
        val = input("Invalid Input; Enter Again!: ")
    return int(val)


def main():
    print("The Following Operations are Possible: ")
    for i, j in ops.items():
        print(f"{i}. {j}")
    choice = read_int("Which Option would you like? ")
    if choice == 1:
        row = read_int("Enter The Row Number From Pascal's Triangle: ")
        print(
            f"The {row}{'st' if row == 1 else 'nd' if row == 2 else 'rd' if row == 3 else 'th'} Row of Pascal's Triangle is: {' '.join(Pascal_row(row - 1))}"
        )
    elif choice == 2:
        row = read_int("Enter The Number of Rows in Pascal's Triangle: ")
        print("\n".join(Pascal_print(row - 1)))
    else:
        return print("No Correct Option Selected")


while True:
    main()
    val = input("Do You want to Try again?: ").lower()
    if val in {"yes", "y"}:
        continue
    break
