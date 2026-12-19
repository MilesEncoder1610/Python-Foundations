# Data Structures

This directory contains reusable linked-list, deque, queue, and stack implementations in
`Data_Lib.py`, plus interactive CLI examples.

## Usage

From the repository root:

```python
from Data_Structures.Data_Lib import Deque, Queue, Stack
```

To use the linked lists, import them separately:

```python
from Data_Structures.Data_Lib import DoubleLinkedList, SingleLinkedList
```

Run interactive examples:

```powershell
python ".\Data_Structures\1. Linked-List.py"
python ".\Data_Structures\2. Doubly Linked-List.py"
python ".\Data_Structures\3. Deque.py"
python ".\Data_Structures\4. Stack.py"
python ".\Data_Structures\5. Queue.py"
```

`1. Linked-List.py` runs the singly linked-list menu, while
`2. Doubly Linked-List.py` runs the doubly linked-list menu.

## Complexity

| Structure | Operation | Time complexity |
|---|---|---|
| Singly linked list | Front insertion/deletion | O(1) |
| Singly linked list | Back insertion, positional insertion, value deletion, search | O(n) |
| Doubly linked list | Front/back insertion and deletion | O(1) |
| Deque | Front/rear insertion and deletion, peek | O(1) |
| Queue | Enqueue, dequeue, peek | O(1) |
| Stack | Push, pop, top | O(1) |

## `SingleLinkedList`

Positions used by `Insert_at` are 1-based. Valid positions are `1` through
`Size() + 1`.

The `1. Linked-List.py` interactive menu exposes insertion, deletion,
search, emptiness, size, and display operations.

```python
items = SingleLinkedList()
items.InsertFront(10)
items.InsertBack(20)
items.Insert_at(2, 15)

assert str(items) == "10->15->20"
assert items.Search(15)
assert items.Size() == 3
```

`Delete_Front()` removes the head and returns `True` on success or `False` when
the list is empty. `Delete_value(key)` removes the first matching node and returns
`True`; it returns `False` if the list is empty or the key is not found. These
methods report success rather than returning the removed value.

Pass an integer position to `Insert_at`. Positions outside the valid range, and
non-integer positions, print `"Non Valid!"` and leave the list unchanged.

## `DoubleLinkedList`

Front and back operations are O(1), and the list tracks both head and tail pointers.
Deleting the only node clears both pointers.

`Delete_Front()` and `Delete_Back()` return the removed value, or `False` when the
list is empty. `PeekFront()` and `PeekBack()` return `None` when the list is empty.
The `2. Doubly Linked-List.py` interactive menu exposes both-end insertion/deletion,
front/back peeking, emptiness, size, and display operations.

```python
items = DoubleLinkedList()
items.InsertBack(10)
items.InsertBack(20)

assert items.PeekFront() == 10
assert items.PeekBack() == 20
assert items.Delete_Front() == 10
assert items.Delete_Back() == 20
```

## `Deque`

```python
deque = Deque(2)
deque.InsertFront(10)
deque.InsertRear(20)

assert deque.GetFront() == 10
assert deque.GetBack() == 20
assert deque.DeletionFront() == 10
assert deque.DeletionBack() == 20
```

`Deque()`, `Queue()`, and `Stack()` default to `Length=-1`, which means unbounded.
Use `Length=0` for a structure that accepts no elements, or a positive integer
for a fixed capacity. At capacity, insertion prints `"OverFlow Error!"` and does
not add the element. A non-integer capacity silently falls back to the
unbounded default.

## `Queue`

A queue is FIFO: new elements are added at the rear and removed from the front.

```python
queue = Queue(2)
queue.Enqueue(10)
queue.Enqueue(20)

assert queue.Peek() == 10
assert queue.Dequeue() == 10
assert queue.Dequeue() == 20
```

## `Stack`

A stack is LIFO: elements are pushed to and popped from the top.

```python
stack = Stack(2)
stack.Push(10)
stack.Push(20)

assert stack.Top() == 20
assert stack.Pop() == 20
assert stack.Pop() == 10
```

## Overflow and Underflow

Overflow and underflow operations print messages and do not raise exceptions:

- Overflow: `"OverFlow Error!"`
- Underflow: `"UnderFlow Error!"`

`OverFlow()` and `UnderFlow()` return booleans and are useful for checking state
before an insertion or deletion.

On an empty deque, `DeletionFront()` and `DeletionBack()` print the underflow
message and return `None`.
