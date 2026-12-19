# Linear Algebra

A beginner-friendly matrix library and command-line program written in Python. `Matrix_Lib.py` contains the matrix implementation; `main.py` provides menus for creating matrices, running operations, managing a temporary workspace, and comparing multiplication with NumPy.

## Run the program

Open a terminal in this folder and run:

```powershell
python main.py
```

NumPy is needed only for the **NumPy Speed Race** menu option:

```powershell
python -m pip install numpy
```

## Use the matrix library

```python
from Matrix_Lib import Matrix

A = Matrix(2, 2, [1, 2, 3, 4])
B = Matrix(2, 2, [5, 6, 7, 8])

print(A * B)       # Matrix multiplication: [[19, 22], [43, 50]]
print(A.T())       # Transpose
print(A.Det())     # Determinant
print(A.Inv())     # Inverse

P, L, U = A.PLU()  # P * A = L * U
```

The constructor takes `(rows, columns, data)`. `data` is a flat, row-major list. Missing entries are filled with zero; extra entries are truncated. Matrix element indexing uses 1-based `(row, column)` indices, for example `A[1, 2]`.

`Matrix.StrMat(text, rows, columns)` parses numeric text with commas, whitespace,
and optional square brackets. `Matrix.FromFile(path)` accepts `.txt` and `.csv`
files. It infers the row count from non-empty lines and the column count from the
first non-empty line, so input files should have the same number of values on
each line.

## Matrix operations

The library supports:

- Addition, subtraction, scalar multiplication, and matrix multiplication (`*`)
- Transpose (`T`), trace (`Tr`), determinant (`Det`), minor, cofactor, and adjugate (`Adj`)
- Reduced row-echelon form (`RREF`) and rank (`Rank`)
- Inverse (`Inv`), solving `AX = B` (`Solve`), and integer matrix powers (`**`)
- Identity, random, manually entered, text-formatted, and file-loaded matrices
- PLU decomposition, returned as `(P, L, U)` with `P * A = L * U`

`Adj()` returns the **adjugate** (classical adjoint), not a complex-conjugate transpose.

The CLI stores matrices in memory for the current run. Some operation results are saved under fixed names such as `"Inverse"`; a later result of the same kind replaces the earlier one. PLU results are stored as a tuple under `"PLU Decomposition"`.

## NumPy speed race

The speed-race menu creates two random matrices, asks for compatible dimensions and a positive repetition count, then compares this library's `A * B` with NumPy's `@` operation. It checks the results with `numpy.allclose`.

The benchmark converts the matrices to NumPy arrays **before** timing, so the reported comparison measures multiplication time, not conversion time. Timings depend on matrix size, repetition count, machine, and NumPy's installed numerical backend. Very small matrices may not show NumPy's advantage; use larger matrices for a more meaningful comparison.

The displayed durations are in milliseconds and cover all requested repetitions.
The speed ratio is calculated from those total times, and the menu reports
whether NumPy or the pure-Python implementation was faster.

## Algorithms and complexity

These are dense-matrix implementations using standard algorithms:

- Elementwise operations and transpose: `O(rows * columns)` time
- Matrix multiplication: `O(rows_A * columns_A * columns_B)` time
- Determinant, PLU, inverse, and RREF for square matrices: `O(n^3)` time
- Dense matrix storage: `O(rows * columns)` space

`Solve()` currently computes the inverse and multiplies it by `B`. This is simple for learning, though direct elimination is generally preferable for solving larger systems.

## Numerical notes

The implementation uses floating-point arithmetic. RREF treats values below a fixed `1e-6` threshold as zero and rounds intermediate results; determinant and PLU calculations also round values. Very small, very large, or ill-conditioned matrices can therefore produce inaccurate results. This project is intended for learning and ordinary-sized examples, not as a numerically robust replacement for established scientific libraries.

Several invalid operations print an explanatory message and return `None`; check results before using them in further calculations.
