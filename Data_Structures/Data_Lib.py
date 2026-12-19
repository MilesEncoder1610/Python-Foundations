class Node:
    def __init__(self, value, next=None, prev=None):
        self.value = value
        self.next = next
        self.prev = prev


class SingleLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def __str__(self):
        temp = self.head
        ele = []
        while temp:
            ele.append(temp.value)
            temp = temp.next
        return "->".join(str(a) for a in ele)

    def InsertFront(self, ele):
        self.Insert_at(1, ele)

    def InsertBack(self, ele):
        self.Insert_at(self.size + 1, ele)

    def Insert_at(self, pos, ele):
        if not isinstance(pos, int) or pos < 1 or pos > self.size + 1:
            return print("Non Valid!")
        temp = self.head
        if pos == 1:
            self.head = Node(ele, self.head)
            self.size += 1
            return
        for _ in range(pos - 2):
            temp = temp.next
        temp.next = Node(ele, temp.next)
        self.size += 1

    def Delete_Front(self):
        if self.isEmpty():
            return False
        self.head = self.head.next
        self.size -= 1
        return True

    def Delete_value(self, key):
        temp = self.head
        if self.isEmpty():
            return False
        if temp.value == key:
            return self.Delete_Front()
        while temp.next:
            if temp.next.value == key:
                temp.next = temp.next.next
                self.size -= 1
                return True
            temp = temp.next
        return False

    def Size(self):
        return self.size

    def isEmpty(self):
        return self.size == 0

    def Search(self, key):
        temp = self.head
        while temp:
            if key == temp.value:
                return True
            temp = temp.next
        return False


class DoubleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __str__(self):
        temp = self.head
        list1 = []
        while temp != None:
            list1.append(temp.value)
            temp = temp.next
        return " ".join(str(ele) for ele in list1)

    def InsertFront(self, ele):
        self.head = Node(ele, self.head)
        if self.head.next:
            self.head.next.prev = self.head
        else:
            self.tail = self.head
        self.size += 1

    def InsertBack(self, ele):
        self.tail = Node(ele, None, self.tail)
        if self.tail.prev:
            self.tail.prev.next = self.tail
        else:
            self.head = self.tail
        self.size += 1

    def Delete_Front(self):
        if self.isEmpty():
            return False
        val = self.head.value
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        else:
            self.tail = self.head
        self.size -= 1
        return val

    def Delete_Back(self):
        if self.isEmpty():
            return False
        val = self.tail.value
        self.tail = self.tail.prev
        if self.tail:
            self.tail.next = None
        else:
            self.head = self.tail
        self.size -= 1
        return val

    def PeekFront(self):
        return self.head.value if self.head else None

    def PeekBack(self):
        return self.tail.value if self.tail else None

    def isEmpty(self):
        return self.size == 0

    def Size(self):
        return self.size


class Deque:
    def __init__(self, Length=-1):
        self.deque = DoubleLinkedList()
        # A negative length means the deque has no capacity limit.
        self.length = Length if isinstance(Length, int) else -1

    def Size(self):
        return self.deque.Size()

    def UnderFlow(self):
        return self.deque.isEmpty()

    def OverFlow(self):
        return self.length == self.deque.Size()

    def InsertFront(self, ele):
        print("OverFlow Error!") if self.OverFlow() else self.deque.InsertFront(ele)

    def InsertRear(self, ele):
        print("OverFlow Error!") if self.OverFlow() else self.deque.InsertBack(ele)

    def DeletionFront(self):
        return (
            print("UnderFlow Error!") if self.UnderFlow() else self.deque.Delete_Front()
        )

    def DeletionBack(self):
        return (
            print("UnderFlow Error!") if self.UnderFlow() else self.deque.Delete_Back()
        )

    def GetFront(self):
        return self.deque.PeekFront()

    def GetBack(self):
        return self.deque.PeekBack()


class _Base:
    def __init__(self, Length=-1):
        self.deq = Deque(Length)
        self.Size = self.deq.Size
        self.UnderFlow = self.deq.UnderFlow
        self.OverFlow = self.deq.OverFlow


class Queue(_Base):
    def __init__(self, Length=-1):
        super().__init__(Length)
        # Opposite-end insertion and deletion preserve FIFO queue behavior.
        self.Enqueue = self.deq.InsertFront
        self.Dequeue = self.deq.DeletionBack
        self.Peek = self.deq.GetBack


class Stack(_Base):
    def __init__(self, Length=-1):
        super().__init__(Length)
        self.Push = self.deq.InsertFront
        self.Pop = self.deq.DeletionFront
        self.Top = self.deq.GetFront
