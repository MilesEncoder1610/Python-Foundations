"""Interactive command-line demonstration of ``Queue``."""

from Data_Lib import Queue

length = input("Enter queue capacity (leave blank for unbounded): ")
MyQ = Queue(int(length)) if length != "" else Queue()
a = {
    1: ("Enqueue", MyQ.enqueue),
    2: ("Dequeue", MyQ.dequeue),
    3: ("Peek", MyQ.peek),
    4: ("Is Empty", MyQ.under_flow),
    5: ("Is Full", MyQ.over_flow),
    6: ("Size", MyQ.size),
    7: ("Exit", None),
}
print("The Operations Possible are: ")
for j, label in a.items():
    print(f"{j}. {label[0]}")
while True:
    b = int(input("Enter Number Of Operation: "))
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
