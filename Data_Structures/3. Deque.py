# Implementation Of Deque
from Data_Lib import Deque

length = input("Enter Size Of Deque: ")
MyD = Deque(int(length)) if length != "" else Deque()
a = {
    1: ("InsertFront", MyD.InsertFront),
    2: ("InsertRear", MyD.InsertRear),
    3: ("DeletionFront", MyD.DeletionFront),
    4: ("DeletionBack", MyD.DeletionBack),
    5: ("GetFront", MyD.GetFront),
    6: ("GetBack", MyD.GetBack),
    7: ("UnderFlow", MyD.UnderFlow),
    8: ("OverFlow", MyD.OverFlow),
    9: ("Size", MyD.Size),
    10: ("Exit", None),
}
print("The Operations Possible are: ")
for j, label in a.items():
    print(f"{j}. {label[0]}")
while True:
    b = int(input("Enter Number For Operation: "))
    if b == 10:
        print("Operations Complete, Exiting From Program!")
        break
    elif b in (1, 2):
        ele = int(input("Enter The Element For Insertion: "))
        a[b][1](ele)
    elif b in a:
        print(a[b][1]())
    else:
        print("Please Enter Valid Number!")
