### Remaining
- Document that `Binary_Search` requires sorted input and that search functions return `None` when the key is absent.
- Rename the search functions in `Searching_Lib.py` to `snake_case`; give the exact, case-insensitive `Letter_Search` a clearer name.
- Complete `Hash_Search` in `Searching_Lib.py` so the module has no syntax error. Fix the temporary `Hash` function below to handle empty lists and keys with more digits than list values; identify it as a digit-bucket approach, not a conventional hash-table search.
- Document that sorting functions in `Sorting_Lib.py` mutate their input.
- Add first/last occurrence search, lower/upper bounds with `bisect`, and binary search on the answer.
- Add quicksort and compare it and the other algorithms with Python’s `sorted()`/`.sort()`.
- Add a comparison table covering time complexity, stability, and extra space.





def Hash(list1, key):
    temp1 = list1
    for j in range(len(str(max(list1)))):
        newlist = []
        for i in range(10):
            newlist.append([])
        for k in temp1:
            c = "0" * j + str(k)
            dig = int(c[-1 - j])
            newlist[dig].append(k)
        a = "0" * j + str(key)
        b = int(a[-1 - j])
        if len(newlist[b]) == 0:
            print("No such Number Exists!")
            temp1 = []
            break
        else:
            temp1 = newlist[b]
    return len(temp1)


def index_num(list1, key):
    if Hash(list1, key) == 0:
        print("No Index Found!")
        return None
    else:
        index = 0
        for i in list1:
            if i == key:
                index += 1
                break
            else:
                index += 1
        return index
