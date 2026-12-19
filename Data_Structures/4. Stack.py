# Implementation Of Stack
from Data_Lib import Stack

length = input("Enter The Size Of Desired Stack:")
GlassStack = Stack(int(length)) if length != "" else Stack()
a = {
    1: ("Push", GlassStack.Push),
    2: ("Pop", GlassStack.Pop),
    3: ("Top", GlassStack.Top),
    4: ("UnderFlow", GlassStack.UnderFlow),
    5: ("OverFlow", GlassStack.OverFlow),
    6: ("Size", GlassStack.Size),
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
