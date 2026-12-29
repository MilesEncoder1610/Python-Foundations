def is_armstrong(num):
    return sum(int(i) ** len(num) for i in num) == int(num)


def main():
    number = input("Enter The Number: ")
    while not number.isdigit():
        number = input("Entered Input is Invalid! Try again: ")
    if is_armstrong(number):
        return print("The Given Number is an Armstrong Number!")
    return print("The Given Number is not an Armstrong Number!")


def actual():
    print("Welcome to The Program for Checking Armstrong Numbers🙏")
    while True:
        main()
        inp = input("Do you want to Enter more Numbers?: ")
        if inp not in {"yes", "y"}:
            return print("Exiting from Program; Bye👋")


actual()
