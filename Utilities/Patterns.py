from itertools import chain


def triangle_num(rows):
    for i in range(1, rows + 1):
        print(" ".join(map(str, range(i * i, i * (i + 1)))))


def char_triangle(rows, char):
    for i in range(1, rows + 1):
        print(" ".join([char] * i))


def normal_row(rows):
    for i in range(1, rows + 1):
        print(" ".join(map(str, range(1, i + 1))))


def inverted_row(rows):
    for i in range(rows):
        print(" ".join(map(str, range(1, rows - i + 1))))


def mirrored_row(rows):
    for i in range(rows):
        print(" " * (2 * (rows - i - 1)) + " ".join(map(str, range(i + 1, 0, -1))))


def mir_inv_row(rows):
    for i in range(rows):
        print(" " * 2 * i + " ".join(map(str, range(rows - i, 0, -1))))


def diamond_row(rows):
    indices = (*range(rows - 1, -1, -1), *range(1, rows))
    for i in indices:
        pad = " " * 2 * i
        num = " ".join(map(str, chain(range(rows - i, 0, -1), range(2, 1 + rows - i))))
        print(f"{pad}{num}{pad}")


def char_inv_triangle(rows, char):
    for i in range(rows):
        print(" ".join([char] * (rows - i)))


def char_mir_triangle(rows, char):
    for i in range(rows):
        print(" " * (2 * (rows - i - 1)) + " ".join([char] * (i + 1)))


def char_mir_inv_triangle(rows, char):
    for i in range(rows):
        print(" " * (2 * i) + " ".join([char] * (rows - i)))


def char_diamond_triangle(rows, char):
    indices = (*range(rows - 1, -1, -1), *range(1, rows))
    for i in indices:
        pad = " " * 2 * i
        num = " ".join([char] * (2 * (rows - i) - 1))
        print(f"{pad}{num}{pad}")


Patterns = {
    1: ("Triangular Numbers", triangle_num),
    2: ("Character Triangle", char_triangle),
    3: ("Row Printing: Normal", normal_row),
    4: ("Row Printing: Inverted", inverted_row),
    5: ("Row Printing: Mirrored", mirrored_row),
    6: ("Row Printing: Inverted Mirror", mir_inv_row),
    7: ("Row Printing: Diamond", diamond_row),
    8: ("Character Row Printing: Inverted", char_inv_triangle),
    9: ("Character Row Printing: Mirrored", char_mir_triangle),
    10: ("Character Row Printing: Inverted Mirror", char_mir_inv_triangle),
    11: ("Character Row Printing: Diamond", char_diamond_triangle),
}


def read_choice(txt):
    a = input(txt).strip()
    while not a.isdigit() or (
        int(a) not in Patterns if txt == "Enter Your Choice: " else int(a) <= 0
    ):
        a = input("Given Input Invalid! Try again: ")
    return int(a)


def main():
    print("Welcome🙏\nA Good Opportunity to enjoy the different Printing Patterns!")
    print("Which one would you like to See?: ")
    while True:
        for i, (j, _) in Patterns.items():
            print(f"{i}. {j}")
        choice = read_choice("Enter Your Choice: ")
        row = read_choice("How many Rows do you want Print?: ")
        if choice in {1, 3, 4, 5, 6, 7}:
            Patterns[choice][1](row)
        else:
            char = input("Enter The Character you want in the Triangle: ")
            Patterns[choice][1](row, char)
        inp = input("Do you want to Continue?: ").strip().lower()
        if inp not in {"yes", "y"}:
            break


if __name__ == "__main__":
    main()
