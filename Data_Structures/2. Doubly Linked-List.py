"""Interactive command-line demonstration of ``DoubleLinkedList``."""

from Data_Lib import DoubleLinkedList

my_list = DoubleLinkedList()
a = {
    1: ("Insert Front", my_list.insert_front),
    2: ("Insert Back", my_list.insert_back),
    3: ("Delete Front", my_list.delete_front),
    4: ("Delete Back", my_list.delete_back),
    5: ("Peek Front", my_list.peek_front),
    6: ("Peek Back", my_list.peek_back),
    7: ("Is Empty", my_list.is_empty),
    8: ("Size", my_list.size),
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
        print(my_list)
    elif b in a:
        print(a[b][1]())
    else:
        print("Please Enter Valid Number!")
