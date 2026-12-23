from math import prod
from random import random


class Matrix:
    def __init__(self, row=2, column=2, data=None):
        self.row, self.column = row, column
        # Store entries in row-major order, padding short input and truncating long input.
        self.Matrix = (
            data[: min(row * column, len(data)) :]
            + [0] * max(0, row * column - len(data))
            if data is not None
            else [0] * row * column
        )

    def __str__(self):
        return "\n".join(
            " ".join(
                f"{a:>7.3f}"
                for a in self.Matrix[r * self.column : (r + 1) * self.column]
            )
            for r in range(self.row)
        )

    def __add__(self, other):
        if self.row != other.row or self.column != other.column:
            return print("Non-Similar Matrices; Can't Be Added!")
        return Matrix(
            self.row, self.column, [a + b for a, b in zip(self.Matrix, other.Matrix)]
        )

    def __sub__(self, other):
        if self.row != other.row or self.column != other.column:
            return print("Non-Similar Matrices; Can't Be Subtracted!")
        return Matrix(
            self.row, self.column, [a - b for a, b in zip(self.Matrix, other.Matrix)]
        )

    def __mul__(self, other):
        return self.MatMul(other) if isinstance(other, Matrix) else self.ScaMul(other)

    def __rmul__(self, other):
        return self.ScaMul(other)

    def __getitem__(self, key):
        if not (0 < key[0] < self.row + 1 and 0 < key[1] < self.column + 1):
            return print("Invalid Index!")
        return self.Matrix[(key[0] - 1) * self.column + (key[1] - 1)]

    def __setitem__(self, key, val):
        if not (0 < key[0] < self.row + 1 and 0 < key[1] < self.column + 1):
            return print("Invalid Index!")
        self.Matrix[(key[0] - 1) * self.column + (key[1] - 1)] = val

    def __pow__(self, exp):
        if self.row != self.column or not isinstance(exp, int):
            return print("Only definable for Square Matrices with Integer Powers!")
        if exp < 0:
            inv = self.Inv()
            return inv ** (-exp) if inv else print("Hence Not Possible")
        Matrix1 = Matrix.I(self.row)
        current = self
        # Exponentiation by squaring reduces the number of matrix products to O(log exp).
        while exp:
            res = exp & 1
            exp >>= 1
            Matrix1 = Matrix1 * current if res else Matrix1
            current = current * current if exp else current
        return Matrix1

    def __eq__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        return (
            self.row == other.row
            and self.column == other.column
            and all(abs(a - b) < 1e-6 for a, b in zip(self.Matrix, other.Matrix))
        )

    def __repr__(self):
        return f"Matrix({self.row}X{self.column})"

    def copy(self):
        return Matrix(self.row, self.column, self.Matrix)

    @staticmethod
    def I(n):
        return Matrix(n, n, [1 if i // n == i % n else 0 for i in range(n * n)])

    @staticmethod
    def RandMat(row, column, digits=2):
        return Matrix(
            row, column, [round(random() * 10**digits, 4) for _ in range(row * column)]
        )

    @staticmethod
    def input(row, column):
        return Matrix(
            row,
            column,
            [
                float(input(f"Enter Matrix[{i // column + 1},{i % column + 1}]"))
                for i in range(row * column)
            ],
        )

    @staticmethod
    def FromFile(file_name):
        if file_name.lower().endswith((".txt", ".csv")):
            try:
                with open(file_name, "r") as file:
                    lines = [line for line in file if line.strip(" ,\t\r\n")]
                if lines:
                    row = len(lines)
                    column = len(lines[0].replace(",", " ").split())
                    return Matrix.StrMat(" ".join(lines), row, column)
                else:
                    return print("File Empty, Hence No Matrix Created!")
            except FileNotFoundError:
                return print("File Not Found!")
        else:
            return print("Invalid File Extension!")

    @staticmethod
    def StrMat(string, row, column):
        string = string.replace("[", " ").replace("]", " ").replace(",", " ").split()
        if len(string) != row * column:
            print("Non-Exact Values Given, Zeroes if Less ; Rejected if More!")
        return Matrix(
            row,
            column,
            [float(string[a]) for a in range(min(len(string), row * column))]
            + [0] * (row * column - min(len(string), row * column)),
        )

    def T(self):
        return Matrix(
            self.column,
            self.row,
            [
                self.Matrix[j * self.column + i]
                for i in range(self.column)
                for j in range(self.row)
            ],
        )

    def Tr(self):
        if self.row != self.column:
            return print("Only for Square Matrices!")
        return sum(self.Matrix[i * (self.row + 1)] for i in range(self.row))

    def ScaMul(self, val):
        return Matrix(self.row, self.column, [val * a for a in self.Matrix])

    def MatMul(self, other):
        if self.column != other.row:
            return print("Not Possible!")
        Matrix1 = Matrix(self.row, other.column)
        A, B, C = Matrix1.Matrix, self.Matrix, other.Matrix
        for i in range(self.row):
            for k in range(self.column):
                for j in range(other.column):
                    A[i * other.column + j] += (
                        B[i * self.column + k] * C[k * other.column + j]
                    )
        return Matrix1

    def Det(self):
        if self.row != self.column:
            return print("Only for Square Matrices!")
        Det = self.Matrix[::]
        sign = 1
        for i in range(self.row):
            if Det[i * (self.row + 1)] == 0:
                # Move a nonzero entry into the pivot position; a row swap flips the determinant.
                largest = i
                for k in range(i + 1, self.row):
                    if abs(Det[k * self.row + i]) > abs(Det[largest * self.row + i]):
                        largest = k
                if Det[largest * self.row + i] == 0:
                    return 0
                (
                    Det[i * (self.row + 1) : (i + 1) * self.row],
                    Det[largest * self.row + i : (largest + 1) * self.row],
                ) = (
                    Det[largest * self.row + i : (largest + 1) * self.row],
                    Det[i * (self.row + 1) : (i + 1) * self.row],
                )
                sign *= -1
            # Eliminate entries below this pivot; the diagonal product gives the determinant.
            for j in range(i + 1, self.row):
                val = Det[j * self.row + i]
                for k in range(i, self.row):
                    Det[j * self.row + k] = round(
                        Det[j * self.row + k]
                        - val * Det[i * self.row + k] / Det[i * (self.row + 1)],
                        8,
                    )
        return sign * round(prod(Det[i * (self.row + 1)] for i in range(self.row)), 8)

    def Minor(self, row, column):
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
        ).Det()

    def Cofactor(self, row, column):
        Minor = self.Minor(row, column)
        return Minor * (-1) ** (row + column) if Minor is not None else None

    def Adj(self):
        if self.row != self.column:
            return print("Works for Square Matrices Only!")
        rank = self.Rank()
        if rank == self.row:
            return self.Inv().ScaMul(self.Det())
        if rank < self.row - 1:
            return Matrix(self.row, self.row)
        else:
            # For rank n-1, the RREFs of A and A.T provide null vectors used
            # to construct the rank-one adjugate.
            R, R1 = self.RREF(), self.T().RREF()
            sideA = sideB = 0
            I = J = -1
            for i in range(self.row):
                A, B = (
                    [-R.Matrix[R.column * j + i] for j in range(R.row)],
                    [-R1.Matrix[R1.column * j + i] for j in range(R1.row)],
                )
                if A[sideA] != -1 and J == -1:
                    A[sideA] = 1
                    J, U = i, Matrix(self.row, 1, A)
                else:
                    sideA += 1
                if B[sideB] != -1 and I == -1:
                    B[sideB] = 1
                    I, V = i, Matrix(1, self.row, B)
                else:
                    sideB += 1
                if I != -1 and J != -1:
                    break
            return self.Cofactor(I + 1, J + 1) * U * V

    def Inv(self):
        if self.row != self.column:
            return print(
                "Only Square-Matrices with non-Zero Determinant are Invertible!"
            )
        # Gauss-Jordan elimination on [A | I] transforms the right half into A^-1.
        Matrix1 = Matrix(self.row, 2 * self.row)
        for i in range(self.row):
            for j in range(2 * self.row):
                Matrix1.Matrix[2 * i * self.row + j] = (
                    self.Matrix[i * self.row + j]
                    if j < self.row
                    else 1
                    if i == j - self.row
                    else 0
                )
        Matrix1, rank = Matrix1.RREF(), 0
        for i in range(self.row):
            if 1 in Matrix1.Matrix[2 * i * self.row : (2 * i + 1) * self.row]:
                rank += 1
        if rank != self.row:
            return print("The Matrix is Non-Invertible!")
        return Matrix(
            self.row,
            self.row,
            [
                Matrix1.Matrix[(2 * i + 1) * self.row + j]
                for i in range(self.row)
                for j in range(self.row)
            ],
        )

    def PLU(self):
        if self.row != self.column:
            return print("Not Decomposable!")
        Matrix1 = self.copy()
        Matrix2 = Matrix.I(self.row)
        P = Matrix.I(self.row)
        for i in range(self.row - 1):
            # Swap rows when the current pivot is zero and apply the same swap to P.
            row = i
            while Matrix1.Matrix[row * self.row + i] == 0:
                row += 1
                if row == self.row:
                    break
            (
                Matrix1.Matrix[i * self.row : (i + 1) * self.row],
                Matrix1.Matrix[row * self.row : (row + 1) * self.row],
            ) = (
                Matrix1.Matrix[row * self.row : (row + 1) * self.row],
                Matrix1.Matrix[i * self.row : (i + 1) * self.row],
            )
            (
                P.Matrix[i * self.row : (i + 1) * self.row],
                P.Matrix[row * self.row : (row + 1) * self.row],
            ) = (
                P.Matrix[row * self.row : (row + 1) * self.row],
                P.Matrix[i * self.row : (i + 1) * self.row],
            )
            (
                Matrix2.Matrix[i * self.row : i * (self.row + 1)],
                Matrix2.Matrix[row * self.row : row * self.row + i],
            ) = (
                Matrix2.Matrix[row * self.row : row * self.row + i],
                Matrix2.Matrix[i * self.row : i * (self.row + 1)],
            )
            for j in range(i + 1, self.row):
                # Save each elimination multiplier in L, then eliminate below the pivot in U.
                Matrix2.Matrix[j * self.row + i] = round(
                    Matrix1.Matrix[j * self.row + i]
                    / Matrix1.Matrix[i * (self.row + 1)],
                    8,
                )
                for k in range(i, self.row):
                    Matrix1.Matrix[j * self.row + k] -= (
                        Matrix2.Matrix[j * self.row + i]
                        * Matrix1.Matrix[i * self.row + k]
                    )
        return P, Matrix2, Matrix1

    def Solve(self, other):
        inv = self.Inv()
        return inv * other if inv else print("Unsolvable!")

    def RREF(self, need=False):
        Matrix1 = self.copy()
        side = 0
        rank = 0
        for i in range(min(self.row, self.column)):
            row = i
            # Find a usable pivot, advancing across columns with no nonzero entry.
            while abs(Matrix1.Matrix[row * self.column + side]) < 1e-6:
                row += 1
                if row == self.row:
                    row = i
                    side += 1
                    if side == self.column:
                        return (Matrix1, rank) if need else Matrix1
            (
                Matrix1.Matrix[i * self.column + side : (i + 1) * self.column],
                Matrix1.Matrix[row * self.column + side : (row + 1) * self.column],
            ) = (
                Matrix1.Matrix[row * self.column + side : (row + 1) * self.column],
                Matrix1.Matrix[i * self.column + side : (i + 1) * self.column],
            )
            val = Matrix1.Matrix[i * self.column + side]
            rank += 1
            for k in range(self.column):
                Matrix1.Matrix[i * self.column + k] = round(
                    Matrix1.Matrix[i * self.column + k] / val, 8
                )
            for j in range(self.row):
                if j == i:
                    continue
                mul = Matrix1.Matrix[j * self.column + side]
                for k in range(self.column):
                    Matrix1.Matrix[j * self.column + k] = round(
                        Matrix1.Matrix[j * self.column + k]
                        - mul * Matrix1.Matrix[i * self.column + k],
                        8,
                    )
            side += 1
            if side == self.column:
                return (Matrix1, rank) if need else Matrix1
        return (Matrix1, rank) if need else Matrix1

    def Rank(self):
        return self.RREF(True)[1]
