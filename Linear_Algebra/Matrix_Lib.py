"""A small matrix class with arithmetic and common linear algebra operations."""

from math import prod
from random import random


class Matrix:
    """A dense matrix stored as a flat, row-major list of values.

    Matrix indices are 1-based. The constructor pads short data with zeroes
    and truncates data that exceeds the requested dimensions.
    """

    def __init__(self, row=2, column=2, data=None):
        """Create a matrix with the given dimensions and optional row-major data."""
        self.row, self.column = row, column
        # Store entries in row-major order, padding short input and truncating long input.
        self.Matrix = (
            data[: min(row * column, len(data)) :]
            + [0] * max(0, row * column - len(data))
            if data is not None
            else [0] * row * column
        )

    def __str__(self):
        """Return the matrix as rows of values formatted to three decimals."""
        return "\n".join(
            " ".join(
                f"{a:>7.3f}"
                for a in self.Matrix[r * self.column : (r + 1) * self.column]
            )
            for r in range(self.row)
        )

    def __add__(self, other):
        """Return the elementwise sum, or print an error if dimensions differ."""
        if self.row != other.row or self.column != other.column:
            return print("Non-Similar Matrices; Can't Be Added!")
        return Matrix(
            self.row, self.column, [a + b for a, b in zip(self.Matrix, other.Matrix)]
        )

    def __sub__(self, other):
        """Return the elementwise difference, or print an error on shape mismatch."""
        if self.row != other.row or self.column != other.column:
            return print("Non-Similar Matrices; Can't Be Subtracted!")
        return Matrix(
            self.row, self.column, [a - b for a, b in zip(self.Matrix, other.Matrix)]
        )

    def __mul__(self, other):
        """Multiply by another matrix, or perform scalar multiplication."""
        return self.mat_mul(other) if isinstance(other, Matrix) else self.sca_mul(other)

    def __rmul__(self, other):
        """Support scalar multiplication with the scalar on the left."""
        return self.sca_mul(other)

    def __getitem__(self, key):
        """Get an entry using a 1-based ``(row, column)`` index pair."""
        if not (0 < key[0] < self.row + 1 and 0 < key[1] < self.column + 1):
            return print("Invalid Index!")
        return self.Matrix[(key[0] - 1) * self.column + (key[1] - 1)]

    def __setitem__(self, key, val):
        """Set an entry using a 1-based ``(row, column)`` index pair."""
        if not (0 < key[0] < self.row + 1 and 0 < key[1] < self.column + 1):
            return print("Invalid Index!")
        self.Matrix[(key[0] - 1) * self.column + (key[1] - 1)] = val

    def __pow__(self, exp):
        """Raise a square matrix to an integer power; negative powers use its inverse."""
        if self.row != self.column or not isinstance(exp, int):
            return print("Only definable for Square Matrices with Integer Powers!")
        if exp < 0:
            inv = self.inv()
            return inv ** (-exp) if inv else print("Hence Not Possible")
        matrix1 = Matrix.I(self.row)
        current = self
        # Exponentiation by squaring reduces the number of matrix products to O(log exp).
        while exp:
            res = exp & 1
            exp >>= 1
            matrix1 = matrix1 * current if res else matrix1
            current = current * current if exp else current
        return matrix1

    def __eq__(self, other):
        """Compare dimensions and entries using an absolute tolerance of ``1e-6``."""
        if not isinstance(other, Matrix):
            return NotImplemented
        return (
            self.row == other.row
            and self.column == other.column
            and all(abs(a - b) < 1e-6 for a, b in zip(self.Matrix, other.Matrix))
        )

    def __repr__(self):
        """Return a concise representation containing the matrix dimensions."""
        return f"Matrix({self.row}X{self.column})"

    def copy(self):
        """Return a new matrix with the same dimensions and entries."""
        return Matrix(self.row, self.column, self.Matrix)

    @staticmethod
    def I(n):  # noqa: N802
        """Return the ``n``-by-``n`` identity matrix."""
        return Matrix(n, n, [1 if i // n == i % n else 0 for i in range(n * n)])

    @staticmethod
    def rand_mat(row, column, digits=2):
        """Create a matrix of random nonnegative values scaled by ``digits``."""
        return Matrix(
            row, column, [round(random() * 10**digits, 4) for _ in range(row * column)]
        )

    @staticmethod
    def input(row, column):
        """Prompt for each entry and return the entered matrix."""
        return Matrix(
            row,
            column,
            [
                float(input(f"Enter Matrix[{i // column + 1},{i % column + 1}]"))
                for i in range(row * column)
            ],
        )

    @staticmethod
    def from_file(file_name):
        """Load plain numeric text from a ``.txt`` or ``.csv`` file.

        Return ``None`` and print a message when the file is missing, empty,
        or has an unsupported extension.
        """
        if file_name.lower().endswith((".txt", ".csv")):
            try:
                with open(file_name, "r") as file:
                    lines = [line for line in file if line.strip(" ,\t\r\n")]
                if lines:
                    row = len(lines)
                    column = len(lines[0].replace(",", " ").split())
                    return Matrix.str_mat(" ".join(lines), row, column)
                else:
                    return print("File Empty, Hence No Matrix Created!")
            except FileNotFoundError:
                return print("File Not Found!")
        else:
            return print("Invalid File Extension!")

    @staticmethod
    def str_mat(string, row, column):
        """Parse matrix entries from text, padding with zeroes or truncating extras."""
        string = string.replace("[", " ").replace("]", " ").replace(",", " ").split()
        if len(string) != row * column:
            print("Non-Exact Values Given, Zeroes if Less ; Rejected if More!")
        return Matrix(
            row,
            column,
            [float(string[a]) for a in range(min(len(string), row * column))]
            + [0] * (row * column - min(len(string), row * column)),
        )

    def T(self):  # noqa: N802
        """Return the transpose of the matrix."""
        return Matrix(
            self.column,
            self.row,
            [
                self.Matrix[j * self.column + i]
                for i in range(self.column)
                for j in range(self.row)
            ],
        )

    def tr(self):
        """Return the trace, or print an error if the matrix is not square."""
        if self.row != self.column:
            return print("Only for Square Matrices!")
        return sum(self.Matrix[i * (self.row + 1)] for i in range(self.row))

    def sca_mul(self, val):
        """Return a new matrix with every entry multiplied by ``val``."""
        return Matrix(self.row, self.column, [val * a for a in self.Matrix])

    def mat_mul(self, other):
        """Return the matrix product, or print an error for incompatible dimensions."""
        if self.column != other.row:
            return print("Not Possible!")
        matrix1 = Matrix(self.row, other.column)
        A, B, C = matrix1.Matrix, self.Matrix, other.Matrix  # noqa: N806
        for i in range(self.row):
            for k in range(self.column):
                for j in range(other.column):
                    A[i * other.column + j] += (
                        B[i * self.column + k] * C[k * other.column + j]
                    )
        return matrix1

    def det(self):
        """Return the determinant, or print an error if the matrix is not square."""
        if self.row != self.column:
            return print("Only for Square Matrices!")
        det = self.Matrix[::]
        sign = 1
        for i in range(self.row):
            if det[i * (self.row + 1)] == 0:
                # Move a nonzero entry into the pivot position; a row swap flips the determinant.
                largest = i
                for k in range(i + 1, self.row):
                    if abs(det[k * self.row + i]) > abs(det[largest * self.row + i]):
                        largest = k
                if det[largest * self.row + i] == 0:
                    return 0
                (
                    det[i * (self.row + 1) : (i + 1) * self.row],
                    det[largest * self.row + i : (largest + 1) * self.row],
                ) = (
                    det[largest * self.row + i : (largest + 1) * self.row],
                    det[i * (self.row + 1) : (i + 1) * self.row],
                )
                sign *= -1
            # Eliminate entries below this pivot; the diagonal product gives the determinant.
            for j in range(i + 1, self.row):
                val = det[j * self.row + i]
                for k in range(i, self.row):
                    det[j * self.row + k] = round(
                        det[j * self.row + k]
                        - val * det[i * self.row + k] / det[i * (self.row + 1)],
                        8,
                    )
        return sign * round(prod(det[i * (self.row + 1)] for i in range(self.row)), 8)

    def minor(self, row, column):
        """Return the determinant after removing a 1-based row and column."""
        if self.row != self.column or not (
            0 < row < self.row + 1 and 0 < column < self.column + 1
        ):
            return print("Works for Square Matrices/Valid Indices Only!")
        return Matrix(
            self.row - 1,
            self.row - 1,
            [
                self.Matrix[i * self.row + j]
                for i in range(self.row)
                for j in range(self.row)
                if (i != row - 1 and j != column - 1)
            ],
        ).det()

    def cofactor(self, row, column):
        """Return the signed minor at the given 1-based position."""
        minor = self.minor(row, column)
        return minor * (-1) ** (row + column) if minor is not None else None

    def Adj(self):  # noqa: N802
        """Return the classical adjugate of a square matrix."""
        if self.row != self.column:
            return print("Works for Square Matrices Only!")
        rank = self.rank()
        if rank == self.row:
            return self.inv().sca_mul(self.det())
        if rank < self.row - 1:
            return Matrix(self.row, self.row)
        else:
            # For rank n-1, the RREFs of A and A.T provide null vectors used
            # to construct the rank-one adjugate.
            R, R1 = self.rref(), self.T().rref()  # noqa: N806
            side_a = side_b = 0
            I = J = -1  # noqa: N806
            for i in range(self.row):
                A, B = (  # noqa: N806
                    [-R.Matrix[R.column * j + i] for j in range(R.row)],
                    [-R1.Matrix[R1.column * j + i] for j in range(R1.row)],
                )
                if A[side_a] != -1 and J == -1:
                    A[side_a] = 1
                    J, U = i, Matrix(self.row, 1, A)  # noqa: N806
                else:
                    side_a += 1
                if B[side_b] != -1 and I == -1:
                    B[side_b] = 1
                    I, V = i, Matrix(1, self.row, B)  # noqa: N806
                else:
                    side_b += 1
                if I != -1 and J != -1:
                    break
            return self.cofactor(I + 1, J + 1) * U * V

    def inv(self):
        """Return the inverse, or print an error if the matrix is singular or non-square."""
        if self.row != self.column:
            return print(
                "Only Square-Matrices with non-Zero Determinant are Invertible!"
            )
        # Gauss-Jordan elimination on [A | I] transforms the right half into A^-1.
        matrix1 = Matrix(self.row, 2 * self.row)
        for i in range(self.row):
            for j in range(2 * self.row):
                matrix1.Matrix[2 * i * self.row + j] = (
                    self.Matrix[i * self.row + j]
                    if j < self.row
                    else 1
                    if i == j - self.row
                    else 0
                )
        matrix1, rank = matrix1.rref(), 0
        for i in range(self.row):
            if 1 in matrix1.Matrix[2 * i * self.row : (2 * i + 1) * self.row]:
                rank += 1
        if rank != self.row:
            return print("The Matrix is Non-Invertible!")
        return Matrix(
            self.row,
            self.row,
            [
                matrix1.Matrix[(2 * i + 1) * self.row + j]
                for i in range(self.row)
                for j in range(self.row)
            ],
        )

    def PLU(self):  # noqa: N802
        """Return ``(P, L, U)`` such that ``P * self == L * U``."""
        if self.row != self.column:
            return print("Not Decomposable!")
        matrix1 = self.copy()
        matrix2 = Matrix.I(self.row)
        P = Matrix.I(self.row)  # noqa: N806
        for i in range(self.row - 1):
            # Swap rows when the current pivot is zero and apply the same swap to P.
            row = i
            while matrix1.Matrix[row * self.row + i] == 0:
                row += 1
                if row == self.row:
                    break
            (
                matrix1.Matrix[i * self.row : (i + 1) * self.row],
                matrix1.Matrix[row * self.row : (row + 1) * self.row],
            ) = (
                matrix1.Matrix[row * self.row : (row + 1) * self.row],
                matrix1.Matrix[i * self.row : (i + 1) * self.row],
            )
            (
                P.Matrix[i * self.row : (i + 1) * self.row],
                P.Matrix[row * self.row : (row + 1) * self.row],
            ) = (
                P.Matrix[row * self.row : (row + 1) * self.row],
                P.Matrix[i * self.row : (i + 1) * self.row],
            )
            (
                matrix2.Matrix[i * self.row : i * (self.row + 1)],
                matrix2.Matrix[row * self.row : row * self.row + i],
            ) = (
                matrix2.Matrix[row * self.row : row * self.row + i],
                matrix2.Matrix[i * self.row : i * (self.row + 1)],
            )
            for j in range(i + 1, self.row):
                # Save each elimination multiplier in L, then eliminate below the pivot in U.
                matrix2.Matrix[j * self.row + i] = round(
                    matrix1.Matrix[j * self.row + i]
                    / matrix1.Matrix[i * (self.row + 1)],
                    8,
                )
                for k in range(i, self.row):
                    matrix1.Matrix[j * self.row + k] -= (
                        matrix2.Matrix[j * self.row + i]
                        * matrix1.Matrix[i * self.row + k]
                    )
        return P, matrix2, matrix1

    def solve(self, other):
        """Solve ``self * X = other`` by multiplying ``other`` by the inverse."""
        inv = self.inv()
        return inv * other if inv else print("Unsolvable!")

    def rref(self, need=False):
        """Return the reduced row-echelon form, optionally paired with its rank."""
        matrix1 = self.copy()
        side = 0
        rank = 0
        for i in range(min(self.row, self.column)):
            row = i
            # Find a usable pivot, advancing across columns with no nonzero entry.
            while abs(matrix1.Matrix[row * self.column + side]) < 1e-6:
                row += 1
                if row == self.row:
                    row = i
                    side += 1
                    if side == self.column:
                        return (matrix1, rank) if need else matrix1
            (
                matrix1.Matrix[i * self.column + side : (i + 1) * self.column],
                matrix1.Matrix[row * self.column + side : (row + 1) * self.column],
            ) = (
                matrix1.Matrix[row * self.column + side : (row + 1) * self.column],
                matrix1.Matrix[i * self.column + side : (i + 1) * self.column],
            )
            val = matrix1.Matrix[i * self.column + side]
            rank += 1
            for k in range(self.column):
                matrix1.Matrix[i * self.column + k] = round(
                    matrix1.Matrix[i * self.column + k] / val, 8
                )
            for j in range(self.row):
                if j == i:
                    continue
                mul = matrix1.Matrix[j * self.column + side]
                for k in range(self.column):
                    matrix1.Matrix[j * self.column + k] = round(
                        matrix1.Matrix[j * self.column + k]
                        - mul * matrix1.Matrix[i * self.column + k],
                        8,
                    )
            side += 1
            if side == self.column:
                return (matrix1, rank) if need else matrix1
        return (matrix1, rank) if need else matrix1

    def rank(self):
        """Return the rank computed from the reduced row-echelon form."""
        return self.rref(True)[1]
