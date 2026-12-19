# Implementation Of Singly Linked List
from Data_Lib import SingleLinkedList

MyList = SingleLinkedList()
a = {
    1: ("InsertFront", MyList.InsertFront),
    2: ("InsertBack", MyList.InsertBack),
    3: ("Insert_at", MyList.Insert_at),
    4: ("Delete_Front", MyList.Delete_Front),
    5: ("Delete_value", MyList.Delete_value),
    6: ("Search", MyList.Search),
    7: ("UnderFlow", MyList.isEmpty),
    8: ("Size", MyList.Size),
    9: ("Display", None),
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
    elif b == 3:
        pos = int(input("Enter The Position For Insertion: "))
        ele = int(input("Enter The Element For Insertion: "))
        a[b][1](pos, ele)
    elif b in (5, 6):
        key = int(input("Enter The Value: "))
        print(a[b][1](key))
    elif b == 9:
        print(MyList)
    elif b in a:
        print(a[b][1]())
    else:
        print("Please Enter Valid Number!")
