"""Interactive command-line demonstration of ``Stack``."""

from Data_Lib import Stack

length = input("Enter Stack capacity (Blank for unbounded): ")
GlassStack = Stack(int(length)) if length != "" else Stack()
a = {
    1: ("Push", GlassStack.push),
    2: ("Pop", GlassStack.pop),
    3: ("Top", GlassStack.top),
    4: ("Is Empty", GlassStack.under_flow),
    5: ("Is Full", GlassStack.over_flow),
    6: ("Size", GlassStack.size),
    7: ("Exit", None),
}
print("The Operations Possible are: ")
for j, label in a.items():
    print(f"{j}. {label[0]}")
while True:
    b = int(input("Enter Number For Operation:"))
    if b == 7:
        print("Operations Complete, Exiting From Program!")
        break
    elif b == 1:
        ele = int(input("Enter The Element For Insertion:"))
        a[b][1](ele)
    elif b in a:
        print(a[b][1]())
    else:
        print("Please Enter Valid Number!")
