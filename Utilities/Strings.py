def string_info(str1):
    counts = {
        "Whitespaces": 0,
        "Digits": 0,
        "Uppercase Alphabets": 0,
        "Lowercase Alphabets": 0,
        "Special Characters": 0,
    }
    for i in str1:
        code = ord(i)  # gives ASCII Value of The Character
        if code in {9, 10, 11, 12, 13, 32}:
            counts["Whitespaces"] += 1
        elif 48 <= code < 58:
            counts["Digits"] += 1
        elif 64 < code <= 90:
            counts["Uppercase Alphabets"] += 1
        elif 96 < code <= 122:
            counts["Lowercase Alphabets"] += 1
        else:
            counts["Special Characters"] += 1
    return counts


def main():
    print(
        "Welcome to The Program classifying Characters!\nAnother Fun Program to interact with😁"
    )
    while True:
        str1 = input("Enter a string to classify its Characters: ")
        count = string_info(str1)
        for i, j in count.items():
            print(f"The Count of {i} is: {j}")
        inp = input("Do you want to Enter another Sentence?: ").lower()
        if inp not in {"yes", "y"}:
            return print("Exiting The Program; Bye👋")


main()
