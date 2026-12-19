# Implementation Of Doubly Linked List
from Data_Lib import DoubleLinkedList

MyList = DoubleLinkedList()
a = {
    1: ("InsertFront", MyList.InsertFront),
    2: ("InsertBack", MyList.InsertBack),
    3: ("Delete_Front", MyList.Delete_Front),
    4: ("Delete_Back", MyList.Delete_Back),
    5: ("PeekFront", MyList.PeekFront),
    6: ("PeekBack", MyList.PeekBack),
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
    elif b == 9:
        print(MyList)
    elif b in a:
        print(a[b][1]())
    else:
        print("Please Enter Valid Number!")
