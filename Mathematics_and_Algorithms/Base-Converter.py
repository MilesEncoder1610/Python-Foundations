def base_convert(num, base):
    list1 = []
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    while num:
        list1.append(digits[num % base])
        num //= base
    return "".join(reversed(list1)) if list1 else "0"


def main():
    try:
        Base_org = int(input("Enter The Base in which Number will be Entered: "))
        base = int(input("Enter the Base to which You want to Convert: "))
        while Base_org < 2 or Base_org > 36:
            Base_org = int(
                input("Given Base is not in [2, 36]! Give the Correct Base Now: ")
            )
        number = int(input(f"Enter Number in Base {Base_org}: "), Base_org)
        while base < 2 or base > 36:
            base = int(
                input("Given Base is not in [2, 36]! Give the Correct Base Now: ")
            )
        while number < 0:
            number = int(
                input("Given Number is Invalid! Give the Correct Number Now: "),
                Base_org,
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
