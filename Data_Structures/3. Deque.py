"""Interactive command-line demonstration of ``Deque``."""

from Data_Lib import Deque

length = input("Enter Deque capacity (Blank for unbounded): ")
my_deque = Deque(int(length)) if length != "" else Deque()
a = {
    1: ("Insert Front", my_deque.insert_front),
    2: ("Insert Rear", my_deque.insert_rear),
    3: ("Delete Front", my_deque.deletion_front),
    4: ("Delete Back", my_deque.deletion_back),
    5: ("Get Front", my_deque.get_front),
    6: ("Get Back", my_deque.get_back),
    7: ("Is Empty", my_deque.under_flow),
    8: ("Is Full", my_deque.over_flow),
    9: ("Size", my_deque.size),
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
