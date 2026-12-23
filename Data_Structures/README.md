# Data Structures

This folder contains pure-Python implementations of singly and doubly linked lists, a deque, a FIFO queue, and a LIFO stack. `Data_Lib.py` provides the reusable classes; five separate scripts provide interactive command-line demonstrations.

## Features

- Singly linked list with front, back, and positional insertion; deletion, search, and display
- Doubly linked list with O(1) operations at both ends and front/back peeking
- Deque with insertion, deletion, and peeking at both ends
- Queue (FIFO) and stack (LIFO) interfaces built on the deque
- Optional fixed capacity for deque, queue, and stack; unbounded by default
- Interactive menus demonstrating each data structure

## Requirements

- Python 3.3 or newer
- No third-party packages are required

## Quick start

From the repository root, run any one of the interactive examples:

```powershell
python ".\Data_Structures\1. Linked-List.py"
python ".\Data_Structures\2. Doubly Linked-List.py"
python ".\Data_Structures\3. Deque.py"
python ".\Data_Structures\4. Stack.py"
python ".\Data_Structures\5. Queue.py"
```

Each script runs its own menu and exits when you select its Exit option. These
are separate programs; run them one at a time.

## Usage

Import the reusable classes from the repository root:

```python
from Data_Structures.Data_Lib import (
    Deque,
    DoubleLinkedList,
    Queue,
    SingleLinkedList,
    Stack,
)
```

### Singly linked list

`SingleLinkedList` provides `InsertFront(value)`, `InsertBack(value)`,
`Insert_at(position, value)`, `Delete_Front()`, `Delete_value(value)`,
`Search(value)`, `isEmpty()`, `Size()`, and string display. `Insert_at` uses
1-based positions. `Search` returns a boolean. Deletion methods return `True`
when they remove an item and `False` when the requested item cannot be removed;
`Delete_value` removes the first matching value.

```python
items = SingleLinkedList()
items.InsertFront(10)
items.InsertBack(20)
items.Insert_at(2, 15)

assert str(items) == "10->15->20"
assert items.Search(15)
assert items.Size() == 3
```

### Doubly linked list

`DoubleLinkedList` provides `InsertFront(value)`, `InsertBack(value)`,
`Delete_Front()`, `Delete_Back()`, `PeekFront()`, `PeekBack()`, `isEmpty()`,
`Size()`, and string display. It keeps both head and tail pointers, so insertion,
deletion, and peeking at either end take O(1) time. Deletion returns the removed
value, or `False` if the list is empty; peeking returns `None` when empty.

```python
items = DoubleLinkedList()
items.InsertBack(10)
items.InsertBack(20)

assert items.PeekFront() == 10
assert items.PeekBack() == 20
assert items.Delete_Front() == 10
assert items.Delete_Back() == 20
```

### Deque, queue, and stack

`Deque(Length=-1)` provides `InsertFront(value)`, `InsertRear(value)`,
`DeletionFront()`, `DeletionBack()`, `GetFront()`, `GetBack()`, `UnderFlow()`,
`OverFlow()`, and `Size()`.

`Queue(Length=-1)` exposes `Enqueue(value)`, `Dequeue()`, `Peek()`,
`UnderFlow()`, `OverFlow()`, and `Size()`. It follows FIFO order.

`Stack(Length=-1)` exposes `Push(value)`, `Pop()`, `Top()`, `UnderFlow()`,
`OverFlow()`, and `Size()`. It follows LIFO order.

```python
deque = Deque(2)
deque.InsertFront(10)
deque.InsertRear(20)
assert (deque.GetFront(), deque.GetBack()) == (10, 20)
assert deque.DeletionFront() == 10
assert deque.DeletionBack() == 20

queue = Queue()
queue.Enqueue(10)
queue.Enqueue(20)
assert queue.Peek() == 10
assert (queue.Dequeue(), queue.Dequeue()) == (10, 20)

stack = Stack()
stack.Push(10)
stack.Push(20)
assert stack.Top() == 20
assert (stack.Pop(), stack.Pop()) == (20, 10)
```

### Operation complexity

| Structure | Operations | Time |
|---|---|---|
| Singly linked list | Front insertion/deletion | O(1) |
| Singly linked list | Back/positional insertion, value deletion, search | O(n) |
| Doubly linked list | Front/back insertion, deletion, and peeking | O(1) |
| Deque | Front/rear insertion, deletion, and peeking | O(1) |
| Queue | Enqueue, dequeue, and peek | O(1) |
| Stack | Push, pop, and top | O(1) |

The structures use O(n) space for n stored elements. Size and emptiness checks
are O(1).

## Input formats

The library classes accept Python values as elements; they do not restrict
elements to numbers. The interactive scripts convert inserted values (and
search/deletion keys for the singly linked-list menu) to integers.

`Insert_at(position, value)` accepts 1-based positions from `1` through
`Size() + 1`. Invalid positions print `"Non Valid!"` and leave the list
unchanged.

The deque, queue, and stack capacity is passed as `Length`. A negative integer
(the default is `-1`) means unbounded; a positive integer sets a maximum size,
and `0` creates a structure that cannot accept elements. The interactive
scripts prompt for a capacity; pressing Enter selects the unbounded default.

## Behavior and limitations

- `UnderFlow()` returns whether the structure is empty; `OverFlow()` returns
  whether a bounded structure is at capacity. For an unbounded structure,
  `OverFlow()` is always false.
- Inserting into a full deque, queue, or stack prints `"OverFlow Error!"` and
  does not add the value.
- Removing from an empty deque, queue, or stack prints `"UnderFlow Error!"` and
  returns `None`. Its peek operation also returns `None` when empty.
- Empty linked-list deletions return `False` rather than printing an error.
  Singly linked-list deletion returns a success boolean; doubly linked-list
  deletion returns the removed value.
- Passing a non-integer `Length` directly to a library constructor silently
  selects the unbounded default. The interactive scripts convert entered
  capacities and menu choices with `int()` and do not catch invalid text, so
  non-numeric input can raise `ValueError`.