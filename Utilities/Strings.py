def string_info(str1):
    counts = [0, 0, 0, 0, 0]
    for i in str1:
        code=ord(i)
        if code in {9,10,11,12,13,32}:  # WhiteSpace
            counts[0] += 1
        elif 48 <= code < 58:  # Digits/Numerals
            counts[1] += 1
        elif 64 < code <= 90:  # Uppercase Letters
            counts[2] += 1
        elif 96 < code <= 122:  # LowerCase Letters
            counts[3] += 1
        else:  # Special Characters
            counts[4] += 1
    return counts

def Strength_Password(str1):
    

def main():
    str1 = input("Enter a string:")
    count = Digit_count(str1)
    if count:
        print(f"The Given Input Consists of {count} digits!")
    else:
        print("The Given Input Contains no digits!")


def actual():
    print(
        "Welcome to The Digit Count Testing Program!\nAnother Fun Program to interact with"
    )


main()
