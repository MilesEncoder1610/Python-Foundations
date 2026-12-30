# Mathematics and Algorithms

This folder contains small, independent Python programs for exploring number
theory, sequences, equation solving, and numerical methods. Each script provides
an interactive command-line demonstration of its topic.

## Programs

| File | What it does |
|---|---|
| `Armstrong Numbers.py` | Checks whether entered nonnegative integers are Armstrong numbers. |
| `Base-Converter.py` | Converts nonnegative integers between bases 2 and 36. |
| `Basic Equation Solver.py` | Solves linear, simultaneous linear, quadratic, and exponential equations. |
| `Factorials.py` | Compares recursive, iterative, and prime-factorization factorial algorithms. |
| `Fibonacci Numbers.py` | Times six methods of generating Fibonacci numbers and can display a sequence. |
| `Pascal's Triangle.py` | Displays a selected row or a requested number of rows of Pascal's triangle. |
| `Taylor Steps.py` | Studies float64 Taylor-series convergence for powers and compares results with a Stirling-based estimate. |

## Requirements

- Python 3.12 or newer. `Taylor Steps.py` uses f-string syntax introduced in
  Python 3.12.
- The standard library is enough for Armstrong numbers, base conversion,
  factorials, and Pascal's triangle.
- NumPy is required for simultaneous equation solving and Fibonacci matrix
  exponentiation.
- `Taylor Steps.py` requires NumPy, Matplotlib, pandas, and an Excel writer
  engine such as `openpyxl`.

To install the packages needed to run every program:

```powershell
python -m pip install numpy matplotlib pandas openpyxl
```

## Quick start

From the repository root, run any one of the programs:

```powershell
python ".\Mathematics_and_Algorithms\Armstrong Numbers.py"
python ".\Mathematics_and_Algorithms\Base-Converter.py"
python ".\Mathematics_and_Algorithms\Basic Equation Solver.py"
python ".\Mathematics_and_Algorithms\Factorials.py"
python ".\Mathematics_and_Algorithms\Fibonacci Numbers.py"
python ".\Mathematics_and_Algorithms\Pascal's Triangle.py"
python ".\Mathematics_and_Algorithms\Taylor Steps.py"
```

These are separate interactive programs; run them one at a time and follow the
prompts.

## Notes

- The Pascal's triangle menu numbers rows starting at 1. Its second option
  takes a row count, also starting from the first row containing `1`.
- The base converter accepts source and target bases from 2 through 36. Output
  uses uppercase letters for digit values 10 through 35.
- The factorial benchmark accepts values from 0 through 15,000. A recursive
  run that exceeds Python's recursion limit is reported as skipped. Timings
  vary by machine and input.
- The Fibonacci comparison accepts indices from 11 through 40 to keep the
  uncached recursive method manageable. Its timings are reported in
  nanoseconds and are machine-dependent.
- The Taylor experiment writes a text report and an Excel summary using the
  names entered at the prompts, then displays a plot. Its output files are
  created relative to the current working directory. Results describe
  floating-point convergence and can vary with the selected ranges and step
  sizes; very large exponent-base products can overflow float64.
