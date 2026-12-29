"""Core linked-list, deque, queue, and stack implementations."""


class Node:
    """A node used by the linked-list implementations."""

    def __init__(self, value, next_node=None, prev=None):
        """Initialize a node with a value and optional neighboring nodes."""
        self.value = value
        self.next = next_node
        self.prev = prev


class SingleLinkedList:
    """A singly linked list with front, back, and positional operations."""

    def __init__(self):
        """Initialize an empty list."""
        self.head = None
        self._size = 0

    def __str__(self):
        """Return the list values joined by ``->``."""
        temp = self.head
        ele = []
        while temp:
            ele.append(temp.value)
            temp = temp.next
        return "->".join(str(a) for a in ele)

    def insert_front(self, ele):
        """Insert a value at the front of the list."""
        self.insert_at(1, ele)

    def insert_back(self, ele):
        """Insert a value at the back of the list."""
        self.insert_at(self._size + 1, ele)

    def insert_at(self, pos, ele):
        """Insert a value at a 1-based position, or print an error if invalid."""
        if not isinstance(pos, int) or pos < 1 or pos > self._size + 1:
            return print("Non Valid!")
        temp = self.head
        if pos == 1:
            self.head = Node(ele, self.head)
            self._size += 1
            return
        for _ in range(pos - 2):
            temp = temp.next
        temp.next = Node(ele, temp.next)
        self._size += 1

    def delete_front(self):
        """Remove the first value; return whether a value was removed."""
        if self.is_empty():
            return False
        self.head = self.head.next
        self._size -= 1
        return True

    def delete_value(self, key):
        """Remove the first matching value and report whether it was found."""
        if self.is_empty():
            return False
        temp = self.head
        if temp.value == key:
            return self.delete_front()
        while temp.next:
            if temp.next.value == key:
                temp.next = temp.next.next
                self._size -= 1
                return True
            temp = temp.next
        return False

    def size(self):
        """Return the number of values in the list."""
        return self._size

    def is_empty(self):
        """Return whether the list contains no values."""
        return self._size == 0

    def search(self, key):
        """Return whether the list contains ``key``."""
        temp = self.head
        while temp:
            if key == temp.value:
                return True
            temp = temp.next
        return False


class DoubleLinkedList:
    """A doubly linked list with constant-time operations at both ends."""

    def __init__(self):
        """Initialize an empty list."""
        self.head = None
        self.tail = None
        self._size = 0

    def __str__(self):
        """Return the list values separated by spaces."""
        temp = self.head
        elements = []
        while temp is not None:
            elements.append(temp.value)
            temp = temp.next
        return " ".join(str(ele) for ele in elements)

    def insert_front(self, ele):
        """Insert a value at the front of the list."""
        self.head = Node(ele, self.head)
        if self.head.next:
            self.head.next.prev = self.head
        else:
            self.tail = self.head
        self._size += 1

    def insert_back(self, ele):
        """Insert a value at the back of the list."""
        self.tail = Node(ele, None, self.tail)
        if self.tail.prev:
            self.tail.prev.next = self.tail
        else:
            self.head = self.tail
        self._size += 1

    def delete_front(self):
        """Remove and return the first value, or return ``False`` if empty."""
        if self.is_empty():
            return False
        val = self.head.value
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        else:
            self.tail = self.head
        self._size -= 1
        return val

    def delete_back(self):
        """Remove and return the last value, or return ``False`` if empty."""
        if self.is_empty():
            return False
        val = self.tail.value
        self.tail = self.tail.prev
        if self.tail:
            self.tail.next = None
        else:
            self.head = self.tail
        self._size -= 1
        return val

    def peek_front(self):
        """Return the first value, or ``None`` if the list is empty."""
        return self.head.value if self.head else None

    def peek_back(self):
        """Return the last value, or ``None`` if the list is empty."""
        return self.tail.value if self.tail else None

    def is_empty(self):
        """Return whether the list contains no values."""
        return self._size == 0

    def size(self):
        """Return the number of values in the list."""
        return self._size


class Deque:
    """A double-ended queue with optional maximum capacity."""

    def __init__(self, length=-1):
        """Create a deque; negative or non-integer capacity means unbounded."""
        self.deque = DoubleLinkedList()
        # A negative length means the deque has no capacity limit.
        self.length = length if isinstance(length, int) else -1

    def size(self):
        """Return the number of values in the deque."""
        return self.deque.size()

    def under_flow(self):
        """Return whether the deque is empty."""
        return self.deque.is_empty()

    def over_flow(self):
        """Return whether the deque has reached its configured capacity."""
        return self.length == self.deque.size()

    def insert_front(self, ele):
        """Insert at the front, or print an overflow error if full."""
        print("OverFlow Error!") if self.over_flow() else self.deque.insert_front(ele)

    def insert_rear(self, ele):
        """Insert at the rear, or print an overflow error if full."""
        print("OverFlow Error!") if self.over_flow() else self.deque.insert_back(ele)

    def deletion_front(self):
        """Remove and return the front value, or print an error if empty."""
        return (
            print("UnderFlow Error!")
            if self.under_flow()
            else self.deque.delete_front()
        )

    def deletion_back(self):
        """Remove and return the rear value, or print an error if empty."""
        return (
            print("UnderFlow Error!") if self.under_flow() else self.deque.delete_back()
        )

    def get_front(self):
        """Return the front value, or ``None`` if the deque is empty."""
        return self.deque.peek_front()

    def get_back(self):
        """Return the rear value, or ``None`` if the deque is empty."""
        return self.deque.peek_back()


class _Base:
    """Provide shared deque-backed status and size operations."""

    def __init__(self, length=-1):
        """Initialize the backing deque with an optional capacity."""
        self.deq = Deque(length)
        self.size = self.deq.size
        self.under_flow = self.deq.under_flow
        self.over_flow = self.deq.over_flow


class Queue(_Base):
    """A FIFO queue with optional maximum capacity.

    Supports ``enqueue``, ``dequeue``, ``peek``, ``size``, ``under_flow``,
    and ``over_flow`` operations.
    """

    def __init__(self, length=-1):
        """Initialize a queue with the given capacity; negative means unbounded."""
        super().__init__(length)
        # Opposite-end insertion and deletion preserve FIFO queue behavior.
        self.enqueue = self.deq.insert_front
        self.dequeue = self.deq.deletion_back
        self.peek = self.deq.get_back


class Stack(_Base):
    """A LIFO stack with optional maximum capacity.

    Supports ``push``, ``pop``, ``top``, ``size``, ``under_flow``, and
    ``over_flow`` operations.
    """

    def __init__(self, length=-1):
        """Initialize a stack with the given capacity; negative means unbounded."""
        super().__init__(length)
        self.push = self.deq.insert_front
        self.pop = self.deq.deletion_front
        self.top = self.deq.get_front
