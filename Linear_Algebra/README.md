# Linear Algebra

A beginner-friendly, pure-Python matrix library and command-line program. `Matrix_Lib.py` implements matrix operations, while `main.py` provides menus for creating matrices, running operations, managing a temporary workspace, and benchmarking multiplication against NumPy.

## Features

- Dense matrices stored in row-major order, with 1-based `(row, column)` indexing
- Matrix addition, subtraction, scalar multiplication, and matrix multiplication
- Transpose, trace, determinant, minors, cofactors, and adjugate
- Reduced row-echelon form, rank, inverse, integer powers, and PLU decomposition
- Solve `AX = B` for square invertible `A`
- Menu-driven matrix creation and management, plus an optional NumPy speed race

## Requirements

- Python 3.8 or newer
- NumPy is optional and is only needed for the **NumPy Speed Race** menu option

## Quick start

Open a terminal in this folder and start the command-line program:

```powershell
python main.py
```

To enable the NumPy benchmark, install NumPy:

```powershell
python -m pip install numpy
```

## Usage

Use the library directly from Python:

```python
from Matrix_Lib import Matrix

A = Matrix(2, 2, [1, 2, 3, 4])
B = Matrix(2, 2, [5, 6, 7, 8])

print(A * B)  # Product entries in row-major order: 19, 22, 43, 50
print(A.T())  # Transpose
print(A.det())  # Determinant
print(A.inv())  # Inverse

P, L, U = A.PLU()  # P * A = L * U
```

Matrix variables use uppercase letters in these examples. The conventional
short names `I()`, `T()`, `Adj()`, and `PLU()` are retained; other named
operations use `snake_case`.

The constructor defaults to a zero-filled 2-by-2 matrix. Other creation helpers are `Matrix.I(n)` for an identity matrix, `Matrix.rand_mat(row, column, digits=2)` for random entries, and `Matrix.input(row, column)` for interactive entry. `Matrix.str_mat(string, row, column)` and `Matrix.from_file(file_name)` accept text input as described below.

The library also provides `T()` (transpose), `tr()` (trace), `minor()`, `cofactor()`, `Adj()` (adjugate), `rref()`, `rank()`, `inv()`, `solve()`, and integer matrix powers with `**`. `PLU()` returns the permutation, lower-triangular, and upper-triangular matrices. Addition and subtraction require equal dimensions; matrix multiplication requires the left matrix's column count to match the right matrix's row count. Multiplication by a number performs scalar multiplication. Powers require a square matrix, and negative powers require an invertible matrix. `Adj()` means the classical adjugate, not a complex-conjugate transpose.

The CLI main menu provides matrix creation/loading, workspace management, matrix operations, and the NumPy Speed Race. Creation options are identity, random, manually entered, text-formatted, and file-loaded matrices. Workspace contents exist only for the current run. Some operation results are saved under fixed names such as `"Inverse"`; a later result of the same kind replaces the earlier one. PLU results are stored as a tuple under `"PLU Decomposition"`.

The NumPy Speed Race creates compatible random matrices, converts them to NumPy arrays before timing, compares repeated multiplication times, and checks the results with `numpy.allclose`. Reported times are in milliseconds, include all requested repetitions, and exclude array conversion; the displayed speed ratio uses those total times. Results depend on matrix size, repetition count, machine, and NumPy's numerical backend.

Approximate time complexity for the dense algorithms:

- Elementwise operations and transpose: `O(rows * columns)`
- Matrix multiplication: `O(rows_A * columns_A * columns_B)`
- Determinant, PLU, inverse, and RREF for square matrices: `O(n^3)`
- Storage: `O(rows * columns)`

## Input formats

The constructor signature is `Matrix(row=2, column=2, data=None)`. When `data` is supplied, it must be a flat, row-major list; missing entries are filled with zero and extra entries are truncated. Element indexing uses 1-based `(row, column)` indices, for example `A[1, 2]`.

`Matrix.str_mat(string, row, column)` parses numbers separated by commas or whitespace, with optional square brackets. If the number of parsed values does not match the requested dimensions, it prints a warning and pads with zeroes or truncates excess values.

`Matrix.from_file(file_name)` accepts `.txt` and `.csv` files containing plain numeric text, not general CSV features such as headers or quoted fields. It infers the row count from non-empty lines and the column count from the first non-empty line. Values are then flattened and fitted to those dimensions, so inconsistent row lengths can shift values between rows or cause trailing values to be padded with zeroes or discarded. Use the same number of values on every line.

## Numerical behavior and limitations

The library accepts ordinary numeric values; several algorithms use floating-point intermediate results and rounding. `rref()` uses a fixed `1e-6` threshold when searching for pivots and rounds intermediate results; determinant and PLU calculations also round values. Very small, very large, or ill-conditioned matrices can therefore produce inaccurate results. This project is intended for learning and ordinary-sized examples, not as a numerically robust replacement for established scientific libraries.

Matrix equality (`==`) compares corresponding entries using a fixed absolute tolerance of `1e-6`, so it is not scale-relative.

`solve()` currently computes `A.inv() * B`, so it requires a square, invertible `A` and a right-hand-side matrix `B` with the same number of rows. It is less suitable than direct elimination for larger systems. PLU pivot handling is limited: if elimination reaches a column with no usable pivot, the method can raise an exception instead of reporting that decomposition failed.

Error handling varies between operations. Some invalid operations print a message and return `None`; some unsupported or singular cases can raise exceptions. Check results before using them in further calculations.
