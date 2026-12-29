from time import perf_counter


def bubble_sort(list1):
    for i in range(len(list1) - 1):
        swapped = False
        for j in range(len(list1) - 1 - i):
            if list1[j] > list1[j + 1]:
                list1[j], list1[j + 1] = list1[j + 1], list1[j]
                swapped = True
        if not swapped:
            break


def inv_bubble_sort(list1):
    for i in range(len(list1) - 1):
        swapped = False
        for j in range(len(list1) - 1, i, -1):
            if list1[j] < list1[j - 1]:
                list1[j - 1], list1[j] = list1[j], list1[j - 1]
                swapped = True
        if not swapped:
            break


def selection_sort(list1):
    for i in range(len(list1) - 1):
        min_idx = i
        for j in range(i + 1, len(list1)):
            if list1[j] < list1[min_idx]:
                min_idx = j
        list1[min_idx], list1[i] = list1[i], list1[min_idx]


def max_selection_sort(list1):
    for i in range(len(list1) - 1):
        max_idx = 0
        for j in range(1, len(list1) - i):
            if list1[j] > list1[max_idx]:
                max_idx = j
        list1[max_idx], list1[len(list1) - 1 - i] = (
            list1[len(list1) - 1 - i],
            list1[max_idx],
        )


def insertion_sort(list1):
    for i in range(len(list1) - 1):
        key, j = list1[i + 1], i
        while j >= 0 and key < list1[j]:
            list1[j + 1] = list1[j]
            j -= 1
        list1[j + 1] = key


def inv_insertion_sort(list1):
    for i in range(len(list1) - 1):
        key, j = list1[-2 - i], len(list1) - 2 - i
        while j < len(list1) - 1 and key > list1[j + 1]:
            list1[j] = list1[j + 1]
            j += 1
        list1[j] = key


def binary_insertion_sort(list1):
    for i in range(len(list1) - 1):
        first, last = 0, i
        ans = i + 1
        while first <= last:
            mid = (first + last) // 2
            if list1[mid] <= list1[i + 1]:
                first = mid + 1
            else:
                ans = mid
                last = mid - 1
        key = list1[i + 1]
        for j in range(i + 1, ans, -1):
            list1[j] = list1[j - 1]
        list1[ans] = key


def merge_sort(list1, first=0, last=None):
    if not list1:
        return []
    if last is None:
        last = len(list1) - 1
    if first == last:
        return [list1[first]]
    l1 = merge_sort(list1, first, ((first + last) >> 1))
    l2 = merge_sort(list1, 1 + ((first + last) >> 1), last)
    i1, i2 = 0, 0
    list2 = []
    while i1 < len(l1) and i2 < len(l2):
        if l1[i1] > l2[i2]:
            list2.append(l2[i2])
            i2 += 1
        else:
            list2.append(l1[i1])
            i1 += 1
    for j in range(i1, len(l1)):
        list2.append(l1[j])
    for j in range(i2, len(l2)):
        list2.append(l2[j])
    return list2


def read_choice(text):
    a = input(text)
    while not a.isdigit() or (
        int(a) not in {1, 2, 3}
        if text == "Enter your Choice for List-Making: "
        else int(a) not in {1, 2, 3, 4, 5, 6, 7, 8}
    ):
        a = input("The Given Choice is Invalid! Try again: ")
    return int(a)


def read_num(text):
    while True:
        try:
            return float(input(text)) if "Enter Number" in text else int(input(text))
        except ValueError:
            print("The Entered Value is Invalid; Try again!")


def create_list(choice):
    if choice in {1, 2}:
        length = read_num("How many Numbers do you want?: ")
    if choice == 1:
        from random import random

        rand_list = [int(random() * 10**2) for _ in range(length)]
        print(
            f"Successfully created a List of Random Entries containing {length} 2-digit Numbers!\nThe List is: {rand_list}"
        )
        return rand_list
    elif choice == 2:
        man_list = [read_num(f"Enter number {i + 1}: ") for i in range(length)]
        print(
            f"Successfully created a List of Your Entries containing {length} Numbers!\nThe List is: {man_list}"
        )
        return man_list
    elif choice == 3:
        strlist = list(
            map(
                float,
                input("Enter Your List as Follows -> [a b c]: ")
                .strip("[]")
                .replace(",", " ")
                .split(),
            )
        )
        print(
            f"Successfully created a List of Your Entries Containing {len(strlist)} Numbers!\nThe List is: {strlist}"
        )
        return strlist


list_methods = {1: "Random List Entry", 2: "Manual List Entry", 3: "String List Entry"}
sorting_methods = {
    1: ("Normal Bubble sort", bubble_sort),
    2: ("Inverted Bubble sort", inv_bubble_sort),
    3: ("Normal Selection Sort", selection_sort),
    4: ("Maximum Selection Sort", max_selection_sort),
    5: ("Insertion Sort", insertion_sort),
    6: ("Binary Insertion Sort", binary_insertion_sort),
    7: ("Merge Sort", merge_sort),
    8: ("Inverted Insertion Sort", inv_insertion_sort),
}


def main():
    for i, j in list_methods.items():
        print(f"{i}. {j}")
    req_list = create_list(read_choice("Enter your Choice for List-Making: "))
    print("This is a comparison of Different Sorting Algorithms: ")
    for i, (j, _) in sorting_methods.items():
        print(f"{i}. {j}")
    print("We will Run a Test to see How Each Algorithm Performs: ")
    time_rec = {}
    for i, j in sorting_methods.values():
        temp = req_list[::]
        t = perf_counter()
        j(temp)
        time_rec[i] = (perf_counter() - t) * 1e6
    print(f"All Tests Complete!\nThe Sorted List is: {temp}")
    print("The Algorithms have Performed as Follows: ")
    for i, j in time_rec.items():
        print(f"{i}: {j} µs")


def actual():
    print(
        "Welcome🙏\nDedicated to Testing and Learning the different sorting algorithms!\nHow do you want to create your List?"
    )
    while True:
        main()
        inp = input("Do you want to try again with different inputs?: ").lower()
        if inp not in {"yes", "y"}:
            break


if __name__ == "__main__":
    actual()
