def Linear_Search(List1, key):
    for i, j in enumerate(List1):
        if j == key:
            return i


def Binary_Search(List1, key):
    First, Last = 0, len(List1) - 1
    while First <= Last:
        mid = (First + Last) // 2
        if List1[mid] == key:
            return mid
        elif List1[mid] > key:
            Last = mid - 1
        else:
            First = mid + 1


def Letter_Search(List1, key):
    key = key.lower()
    for idx, word in enumerate(List1):
        if key == word.lower():
            return idx

def Hash_Search(List1,key):
    