number = input("Enter The Number: ")
if number.isdigit():
    armstrong = sum(int(i) ** len(number) for i in number)
    print(
        "This is an Armstrong Number!"
        if armstrong == int(number)
        else "This is not an Armstrong Number!"
    )
else:
    print("Negative/Non-Numeric Data Given, Exited Safely!")