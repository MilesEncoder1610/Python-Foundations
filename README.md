# Algorithms & Data Structures in Python 🐍🧮

A modular, well-structured library of algorithms, linear data structures, mathematical simulations, and linear algebra routines implemented in pure Python. Designed as a foundational sandbox for **Mathematics & Computing (MnC)** students and computer science enthusiasts.

---

## 📌 Repository Overview

This repository aggregates foundational Python implementations covering:
- **Data Structures**: Linked lists, stacks, queues, and deques with interactive CLI menus and capacity checks.
- **Searching & Sorting**: Linear Search, Binary Search, Modified Hash/Bucket Search, Bubble Sort, Selection Sort, Insertion Sort.
- **Linear Algebra & Matrices**: A matrix library and interactive CLI with arithmetic, row reduction, determinants, inverses, PLU decomposition, and a NumPy multiplication benchmark.
- **Mathematical Computing**: Iterative Fibonacci sequences, Pascal's Triangle ($nCr$), Power Series expansions, Armstrong Numbers, Quadratic Equation roots, Factorials, Base Conversions, and solvers for equations including $x+y+z=N$.
- **Utilities**: Countdown Timer, Random Number Generators, String/Digit manipulation, and CLI visual star patterns.

---

## 📁 Repository Structure

```
.
├── 📂 Data_Structures/
│   ├── Data_Lib.py                 # Linked-list, deque, queue, and stack implementations
│   ├── 1. Linked-List.py           # Interactive singly linked-list menu
│   ├── 2. Doubly Linked-List.py    # Interactive doubly linked-list menu
│   ├── 3. Deque.py                 # Interactive double-ended queue menu
│   ├── 4. Stack.py                 # Interactive stack menu
│   ├── 5. Queue.py                 # Interactive queue menu
│   └── README.md                  # Data structure API and usage documentation
│
├── 📂 Searching_and_Sorting/
│   ├── binary_search.py
│   ├── linear_search.py
│   ├── modified_hash_search.py
│   ├── bubble_sort.py
│   ├── selection_sort.py
│   ├── insertion_sort.py
│   └── letter_search.py
│
├── 📂 Linear_Algebra/
│   ├── Matrix_Lib.py          # Matrix class and linear algebra operations
│   ├── main.py                # Interactive matrix CLI and NumPy speed race
│   └── README.md              # Matrix library and CLI documentation
│
├── 📂 Mathematics_and_Algorithms/
│   ├── armstrong_number.py
│   ├── base_conversion.py
│   ├── equation_solver.py
│   ├── factorial.py
│   ├── fibonacci.py
│   ├── interbase_conversion.py
│   ├── pascal's_triangle.py
│   ├── power_series.py
│   ├── Power_Series.xlsx
│   └── quadratic_roots.py
│
└── 📂 Utilities/
    ├── countdown_timer.py
    ├── digits_in_string.py
    ├── num_patterns.py
    ├── random_generator.py
    └── star_patterns.py
```

---

## 🚀 Detailed Module Descriptions

### 1. 🗂️ Data Structures
- See [Data Structures documentation](Data_Structures/README.md) for the API, complexity, examples, and capacity behavior.
- **Linked lists**: `1. Linked-List.py` runs the singly linked-list menu; `2. Doubly Linked-List.py` runs the doubly linked-list menu.
- **Stack (`4. Stack.py`)**, **Queue (`5. Queue.py`)**, and **Deque (`3. Deque.py`)**: Interactive examples backed by `Data_Lib.py`.

### 2. 🔍 Searching & Sorting
- **Binary Search**: Fast $O(\log N)$ search on sorted arrays using array midpoint partitioning.
- **Linear Search**: $O(N)$ linear scan returning 1-based element indices.
- **Modified Hash Search**: Digit-bucket hashing partitioning elements into 0–9 buckets across digit place values.
- **Sorting Algorithms**: Pure Python implementations of **Bubble Sort**, **Selection Sort**, and **Insertion Sort**.

### 3. 📐 Linear Algebra & Matrix Computing
- **`Matrix_Lib.py`**: Dense matrix construction and arithmetic, transpose, trace, determinant, minor/cofactor/adjugate, RREF, rank, inverse, solving, powers, and PLU decomposition.
- **`main.py`**: Interactive creation/loading, workspace management, matrix operations, and a NumPy multiplication speed race.
- See [Linear Algebra documentation](Linear_Algebra/README.md) for setup, examples, and numerical limitations.

### 4. 🧮 Mathematical Logic & Numerical Methods
- **Fibonacci Series**: Builds the requested sequence iteratively in $O(N)$ time and $O(N)$ space, and reports the generation time.
- **Pascal's Triangle**: Evaluates combinatorial rows using $nCr = \frac{n!}{r!(n-r)!}$.
- **Base Conversions**: Conversion utilities for decimal-to-base and inter-base conversion.
- **Equations**: Solver evaluating combinations of linear equations, quadratic equations, and equations of the form $x + y + z = N$.

---

## 🛠️ Usage & Execution

Most scripts use standard **Python 3** without third-party dependencies. The NumPy Speed Race in `Linear_Algebra/main.py` requires NumPy.

To run any script interactively:
```powershell
python ".\Data_Structures\4. Stack.py"
python .\Searching_and_Sorting\binary_search.py
python .\Mathematics_and_Algorithms\fibonacci.py
python .\Linear_Algebra\main.py
```

Install NumPy if you want to use the speed-race menu option:

```powershell
python -m pip install numpy
```

---

## 📈 Roadmap & Next Steps
- [ ] Migrate algorithm solutions to **C++** using **The Ideal Two-Step Workflow**.
- [ ] Expand CodeForces problem solutions into dedicated subfolders.
- [ ] Implement STL container equivalents (`std::vector`, `std::unordered_map`, `std::deque`) in C++.
