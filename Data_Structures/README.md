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

- Python 3.6 or newer (the interactive scripts use f-strings)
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

Methods use `snake_case`; class names use CapWords, following standard Python
conventions.

### Singly linked list

`SingleLinkedList` provides `insert_front(value)`, `insert_back(value)`,
`insert_at(position, value)`, `delete_front()`, `delete_value(value)`,
`search(value)`, `is_empty()`, `size()`, and string display. `insert_at` uses
1-based positions. `search` returns a boolean. Deletion methods return `True`
when they remove an item and `False` when the requested item cannot be removed;
`delete_value` removes the first matching value.

```python
items = SingleLinkedList()
items.insert_front(10)
items.insert_back(20)
items.insert_at(2, 15)

assert str(items) == "10->15->20"
assert items.search(15)
assert items.size() == 3
```

### Doubly linked list

`DoubleLinkedList` provides `insert_front(value)`, `insert_back(value)`,
`delete_front()`, `delete_back()`, `peek_front()`, `peek_back()`, `is_empty()`,
`size()`, and string display. It keeps both head and tail pointers, so insertion,
deletion, and peeking at either end take O(1) time. Deletion returns the removed
value, or `False` if the list is empty; peeking returns `None` when empty.

```python
items = DoubleLinkedList()
items.insert_back(10)
items.insert_back(20)

assert items.peek_front() == 10
assert items.peek_back() == 20
assert items.delete_front() == 10
assert items.delete_back() == 20
```

### Deque, queue, and stack

`Deque(length=-1)` provides `insert_front(value)`, `insert_rear(value)`,
`deletion_front()`, `deletion_back()`, `get_front()`, `get_back()`,
`under_flow()`, `over_flow()`, and `size()`.

`Queue(length=-1)` exposes `enqueue(value)`, `dequeue()`, `peek()`,
`under_flow()`, `over_flow()`, and `size()`. It follows FIFO order.

`Stack(length=-1)` exposes `push(value)`, `pop()`, `top()`, `under_flow()`,
`over_flow()`, and `size()`. It follows LIFO order.

```python
deque = Deque(2)
deque.insert_front(10)
deque.insert_rear(20)
assert (deque.get_front(), deque.get_back()) == (10, 20)
assert deque.deletion_front() == 10
assert deque.deletion_back() == 20

queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
assert queue.peek() == 10
assert (queue.dequeue(), queue.dequeue()) == (10, 20)

stack = Stack()
stack.push(10)
stack.push(20)
assert stack.top() == 20
assert (stack.pop(), stack.pop()) == (20, 10)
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

`insert_at(position, value)` accepts 1-based positions from `1` through
`size() + 1`. Invalid positions print `"Non Valid!"` and leave the list
unchanged.

The deque, queue, and stack capacity is passed as `length`. A negative integer
(the default is `-1`) means unbounded; a positive integer sets a maximum size,
and `0` creates a structure that cannot accept elements. The interactive
scripts prompt for a capacity; pressing Enter selects the unbounded default.

## Behavior and limitations

- `under_flow()` returns whether the structure is empty; `over_flow()` returns
  whether a bounded structure is at capacity. For an unbounded structure,
  `over_flow()` is always false.
- Inserting into a full deque, queue, or stack prints `"OverFlow Error!"` and
  does not add the value.
- Removing from an empty deque, queue, or stack prints `"UnderFlow Error!"` and
  returns `None`. Its peek operation also returns `None` when empty.
- Empty linked-list deletions return `False` rather than printing an error.
  Singly linked-list deletion returns a success boolean; doubly linked-list
  deletion returns the removed value.
- Passing a non-integer `length` directly to a library constructor silently
  selects the unbounded default. The interactive scripts convert entered
  capacities and menu choices with `int()` and do not catch invalid text, so
  non-numeric input can raise `ValueError`.