def Digit_count(str1):
    for i in str1:
        if i.isdigit():
            break
    else:
        return print("The string does not contain any digits.")
    return print("The string contains at least one digit.")


def main():
    str1 = input("Enter a string:")
    Digit_count(str1)


main()