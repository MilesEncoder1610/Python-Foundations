# Implementation Of Queue
from Data_Lib import Queue

length = input("Enter Size Of Queue: ")
MyQ = Queue(int(length)) if length != "" else Queue()
a = {
    1: ("Enqueue", MyQ.Enqueue),
    2: ("Dequeue", MyQ.Dequeue),
    3: ("Peek", MyQ.Peek),
    4: ("UnderFlow", MyQ.UnderFlow),
    5: ("OverFlow", MyQ.OverFlow),
    6: ("Size", MyQ.Size),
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
