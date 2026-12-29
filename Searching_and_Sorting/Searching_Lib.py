def linear_search(list1, key):
    for i, j in enumerate(list1):
        if j == key:
            return i


def binary_search(list1, key):
    first, last = 0, len(list1) - 1
    while first <= last:
        mid = (first + last) // 2
        if list1[mid] == key:
            return mid
        elif list1[mid] > key:
            last = mid - 1
        else:
            first = mid + 1


def letter_search(list1, key):
    key = key.lower()
    for idx, word in enumerate(list1):
        if key == word.lower():
            return idx
