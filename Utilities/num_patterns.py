k = int(input("Enter The Number Of Rows:"))
for i in range(k):
    for j in range(k - i):
        print(j + 1, end=" ")
    print()
