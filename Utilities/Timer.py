num = int(input("Enter The Number Of Seconds for Countdown:"))
from time import perf_counter, sleep

while num:
    a = perf_counter()
    print(f"Time remaining: {num} seconds")
    sleep()
    num -= 1
print("Time's Up!")
