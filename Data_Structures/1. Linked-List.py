"""Interactive command-line demonstration of ``SingleLinkedList``."""

from Data_Lib import SingleLinkedList

my_list = SingleLinkedList()
a = {
    1: ("Insert Front", my_list.insert_front),
    2: ("Insert Back", my_list.insert_back),
    3: ("Insert At Position", my_list.insert_at),
    4: ("Delete Front", my_list.delete_front),
    5: ("Delete Value", my_list.delete_value),
    6: ("Search", my_list.search),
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
    elif b == 3:
        pos = int(input("Enter The Position For Insertion: "))
        ele = int(input("Enter The Element For Insertion: "))
        a[b][1](pos, ele)
    elif b in (5, 6):
        key = int(input("Enter the value: "))
        print(a[b][1](key))
    elif b == 9:
        print(my_list)
    elif b in a:
        print(a[b][1]())
    else:
        print("Please Enter Valid Number!")
