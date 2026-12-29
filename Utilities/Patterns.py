from itertools import chain


def Triangle_Num(rows):
    for i in range(1, rows + 1):
        print(" ".join(map(str, range(i * i, i * (i + 1)))))


def Char_Triangle(rows, Char):
    for i in range(1, rows + 1):
        print(" ".join([Char] * i))


def Normal_Row(rows):
    for i in range(1, rows + 1):
        print(" ".join(map(str, range(1, i + 1))))


def Inverted_Row(rows):
    for i in range(rows):
        print(" ".join(map(str, range(1, rows - i + 1))))


def Mirrored_Row(rows):
    for i in range(rows):
        print(" " * (2 * (rows - i - 1)) + " ".join(map(str, range(i + 1, 0, -1))))


def MirInv_Row(rows):
    for i in range(rows):
        print(" " * 2 * i + " ".join(map(str, range(rows - i, 0, -1))))


def Diamond_Row(rows):
    indices = (*range(rows - 1, -1, -1), *range(1, rows))
    for i in indices:
        pad = " " * 2 * i
        num = " ".join(map(str, chain(range(rows - i, 0, -1), range(2, 1 + rows - i))))
        print(f"{pad}{num}{pad}")


def Char_Inv_Triangle(rows, Char):
    for i in range(rows):
        print(" ".join([Char] * (rows - i)))


def Char_Mir_Triangle(rows, Char):
    for i in range(rows):
        print(" " * (2 * (rows - i - 1)) + " ".join([Char] * (i + 1)))


def Char_MirInv_Triangle(rows, Char):
    for i in range(rows):
        print(" " * (2 * i) + " ".join([Char] * (rows - i)))


def Char_Diamond_Triangle(rows, Char):
    indices = (*range(rows - 1, -1, -1), *range(1, rows))
    for i in indices:
        pad = " " * 2 * i
        num = " ".join([Char] * (2 * (rows - i) - 1))
        print(f"{pad}{num}{pad}")


Patterns = {
    1: ("Triangular Numbers", Triangle_Num),
    2: ("Character Triangle", Char_Triangle),
    3: ("Row Printing: Normal", Normal_Row),
    4: ("Row Printing: Inverted", Inverted_Row),
    5: ("Row Printing: Mirrored", Mirrored_Row),
    6: ("Row Printing: Inverted Mirror", MirInv_Row),
    7: ("Row Printing: Diamond", Diamond_Row),
    8: ("Character Row Printing: Inverted", Char_Inv_Triangle),
    9: ("Character Row Printing: Mirrored", Char_Mir_Triangle),
    10: ("Character Row Printing: Inverted Mirror", Char_MirInv_Triangle),
    11: ("Character Row Printing: Diamond", Char_Diamond_Triangle),
}


def read_choice(txt):
    a = input(txt).strip()
    while not a.isdigit() or (
        int(a) not in Patterns if txt == "Enter Your Choice: " else int(a) <= 0
    ):
        a = input("Given Input Invalid! Try again: ")
    return int(a)


def main():
    for i, (j, _) in Patterns.items():
        print(f"{i}. {j}")
    choice = read_choice("Enter Your Choice: ")
    row = read_choice("How many Rows do you want Print?: ")
    if choice in {1, 3, 4, 5, 6, 7}:
        Patterns[choice][1](row)
    else:
        char = input("Enter The Character you want in the Triangle: ")
        Patterns[choice][1](row, char)


def actual():
    print("Welcome🙏\nA Good Opportunity to enjoy the different Printing Patterns!")
    print("Which one would you like to See?: ")
    while True:
        main()
        inp = input("Do you want to Continue?: ").strip().lower()
        if inp not in {"yes", "y"}:
            break


if __name__ == "__main__":
    actual()
