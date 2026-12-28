num = int(input("Enter The Number Of Seconds for Countdown:"))
from time import perf_counter, sleep

while num:
    a=perf_counter()
    print("Time remaining:", num, "seconds")
    sleep(1+a-perf_counter())
    num -= 1
print("Time's Up!")