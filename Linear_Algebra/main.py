from Matrix_Lib import Matrix


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")


def read_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def time_repeated_operation(operation, repetitions):
    from time import perf_counter

    start = perf_counter()
    for _ in range(repetitions):
        # Keep the last result so the benchmark can verify correctness afterward.
        result = operation()
    return perf_counter() - start, result


workspace = {}


create_methods = {
    1: ("Identity Matrix", Matrix.I),
    2: ("Random-Entries Matrix", Matrix.RandMat),
    3: ("Manual Matrix", Matrix.input),
    4: ("From [[a,b],[c,d]] format", Matrix.StrMat),
    5: ("From File", Matrix.FromFile),
}

manage = {
    1: "List Matrices",
    2: "View a Matrix",
    3: "Delete a Matrix",
    4: "Return to Main Menu",
}

ops = {
    # 1-8: Zero-arg unary operations -> fn(a)
    1: ("Transpose", lambda a: a.T()),
    2: ("Trace", lambda a: a.Tr()),
    3: ("Determinant", lambda a: a.Det()),
    4: ("Adjoint", lambda a: a.Adj()),
    5: ("Inverse", lambda a: a.Inv()),
    6: ("RREF", lambda a: a.RREF()),
    7: ("Rank", lambda a: a.Rank()),
    8: ("PLU Decomposition", lambda a: a.PLU()),
    # 9-10: Single scalar/integer argument -> fn(a, k)
    9: ("Power (A ** k)", lambda a, k: a**k),
    10: ("Scalar Multiplication (A * k)", lambda a, k: a * k),
    # 11-12: Row and column arguments -> fn(a, r, c)
    11: ("Minor (r, c)", lambda a, r, c: a.Minor(r, c)),
    12: ("Cofactor (r, c)", lambda a, r, c: a.Cofactor(r, c)),
    # 13-16: Two-matrix operations -> fn(a, b)
    13: ("Add (A + B)", lambda a, b: a + b),
    14: ("Subtract (A - B)", lambda a, b: a - b),
    15: ("Matrix Multiply (A * B)", lambda a, b: a * b),
    16: ("Solve AX = B", lambda a, b: a.Solve(b)),
}


def create_matrix_menu(Name1=None):
    A = (
        input("Give a Name for The Matrix:") or f"A{len(workspace)}"
        if Name1 is None
        else Name1
    )
    for i, (j, _) in create_methods.items():
        print(f"{i}. {j}")
    while True:
        I = read_int("Pick Your Method:")
        if I not in create_methods:
            print("Invalid Value!")
            continue
        if I == 5:
            rows = columns = 0
        else:
            rows = read_int("Number of Rows:")
            columns = read_int("Number of Columns:") if I != 1 else 0
        if I == 1:
            workspace[A] = create_methods[1][1](rows)
        elif I == 2:
            workspace[A] = create_methods[2][1](
                rows,
                columns,
                read_int("How Many Digits in a Number?:"),
            )
        elif I == 3:
            try:
                workspace[A] = create_methods[3][1](rows, columns)
            except ValueError:
                print("Entered Values contain Non-Numeric Character!")
                continue
        elif I == 4:
            try:
                workspace[A] = create_methods[4][1](
                    input("Enter The Entire Matrix in [[1,2],[3,4]] Format:"),
                    rows,
                    columns,
                )
            except ValueError:
                print("Entered Values contain Non-Numeric Character!")
                continue
        elif I == 5:
            Name = input("Enter Name of File:").strip()
            try:
                Matrix1 = create_methods[5][1](Name)
            except ValueError:
                print("The Given File has Non-Numeric Entries!")
                continue
            if Matrix1 is None:
                continue
            workspace[A] = Matrix1
        break


def operations_menu():
    for i, (j, _) in ops.items():
        print(f"{i}. {j}")
    num = read_int("Enter Number for Operation: ")
    if num not in ops:
        print("Invalid Operation!")
        return
    A = input(f"Name of Matrix-1 for {ops[num][0]}?:")
    if A == "PLU Decomposition":
        C = read_int(
            "Enter The Number For Matrix:\n1. P-Matrix\n2. L-Matrix\n3. U-Matrix:"
        )
        if C not in (1, 2, 3):
            return print("Choose 1, 2, or 3")
    if A not in workspace:
        print("Matrix not found in workspace!")
        return
    # Unary operations occupy 1-8; the remaining groups need extra inputs.
    if num > 0 and num < 9:
        Result = (
            ops[num][1](workspace[A])
            if A != "PLU Decomposition"
            else ops[num][1](workspace[A][C - 1])
        )
        if Result is None:
            return
        if num not in (2, 3, 7):
            workspace[ops[num][0]] = Result
        print(f"{ops[num][0]} has Completed Successfully!")
        if num in (1, 4, 5, 6):
            print("The Resultant Matrix is:\n", Result)
        if num in (2, 3, 7):
            print(f"The Value of {ops[num][0]} is: {Result}")
        if num == 8:
            print(
                "The Matrices are:\nP-Matrix:\n",
                Result[0],
                "\nL-Matrix\n",
                Result[1],
                "\nU-Matrix\n",
                Result[2],
            )
    elif num == 9 or num == 10:
        k = (
            read_int(f"Enter k for {ops[num][0]}")
            if num == 9
            else read_float(f"Enter k for {ops[num][0]}")
        )
        Result = (
            ops[num][1](workspace[A], k)
            if A != "PLU Decomposition"
            else ops[num][1](workspace[A][C - 1], k)
        )
        if Result is None:
            return
        workspace[ops[num][0]] = Result
        print(f"{ops[num][0]} has Completed Successfully!")
        print(f"The Resultant Matrix is:{workspace[ops[num][0]]}")
    elif num == 11 or num == 12:
        r, c = read_int("Enter Row:"), read_int("Enter Column:")
        Result = (
            ops[num][1](workspace[A], r, c)
            if A != "PLU Decomposition"
            else ops[num][1](workspace[A][C - 1], r, c)
        )
        if Result is None:
            return
        print(f"{ops[num][0]} has Completed Successfully!")
        print(f"The {ops[num][0]} for r={r},c={c} is:{Result}")
    elif num != 17:
        B = input(f"Name of Matrix-2 for {ops[num][0]}?:")
        if B == "PLU Decomposition":
            c = read_int(
                "Enter The Number For Matrix:\n1. P-Matrix\n2. L-Matrix\n3. U-Matrix:"
            )
            if c not in (1, 2, 3):
                return print("Choose 1, 2, or 3")
        if B not in workspace:
            if B == "PLU Decomposition":
                return print("Only Possible If Already Present; Hence Return!")
            create_matrix_menu(B)
        # PLU decompositions are stored as (P, L, U), so resolve a selected
        # factor before calling the same operation used for ordinary matrices.
        if A != "PLU Decomposition":
            if B != "PLU Decomposition":
                Result = ops[num][1](workspace[A], workspace[B])
            else:
                Result = ops[num][1](workspace[A], workspace[B][c - 1])
        else:
            if B != "PLU Decomposition":
                Result = ops[num][1](workspace[A][C - 1], workspace[B])
            else:
                Result = ops[num][1](workspace[A][C - 1], workspace[B][c - 1])
        if Result is None:
            return
        workspace[ops[num][0]] = Result
        print(f"{ops[num][0]} has Completed Successfully!")
        print(f"The Resultant Matrix is: {workspace[ops[num][0]]}")


def manage_workspace_menu(choice=None):
    while True:
        for i, j in manage.items():
            print(f"{i}. {j}")
        num = read_int("Enter The Choice") if choice is None else choice
        if num not in (1, 2, 3, 4):
            print("Choose 1, 2, 3 or 4")
            continue
        if num == 3:
            Name = input("Name Of Matrix to be Deleted: ")
            if Name not in workspace:
                print("Invalid Deletion Attempted, safely continued!")
                continue
            del workspace[Name]
        elif num == 4:
            return print("Going Back!")
        elif num == 1:
            if len(workspace) == 0:
                print("The Workspace is Currently Empty!")
                continue
            for i, value in workspace.items():
                print(f"{i} - {value.__repr__()}")
                if i == "PLU Decomposition":
                    for j in range(3):
                        print(f"{i[j]} - {value[j].__repr__()}")
            return
        else:
            A = input("Which Matrix to Display?: ")
            if A not in workspace:
                print("Matrix Not Present, Try Different One!")
                continue
            if A == "PLU Decomposition":
                for i in range(3):
                    print(
                        f"{A[i]} - {workspace[A][i].__repr__()}:\n",
                        workspace[A][i],
                        "\n",
                    )
            else:
                print(f"{A} - {workspace[A].__repr__()}:\n", workspace[A])


def speed_race_menu():
    import numpy as np

    print("To Compare Performance Of Numpy against Pure Python:")
    Row_A, Column_A = (
        read_int("Enter Number Of Rows(>=2) for Random-Matrix A:"),
        read_int("Enter Number Of Columns(>=2) for Random-Matrix A:"),
    )
    Row_B, Column_B = (
        read_int("Enter Number Of Rows(>=2) for Random-Matrix B:"),
        read_int("Enter Number Of Columns(>=2) for Random-Matrix B:"),
    )
    while Column_A != Row_B:
        print("Columns in A should be equal to Rows in B for Matrix Multiplication!")
        Column_A, Row_B = (
            read_int("Enter Number Of Columns(>=2) for Random-Matrix A:"),
            read_int("Enter Number Of Rows(>=2) for Random-Matrix B:"),
        )
    A = Matrix.RandMat(Row_A, Column_A)
    B = Matrix.RandMat(Row_B, Column_B)
    print(f"Two Matrices Taken: {A.__repr__()} and {B.__repr__()}")
    np_a = np.array(A.Matrix, dtype=float).reshape(A.row, A.column)
    np_b = np.array(B.Matrix, dtype=float).reshape(B.row, B.column)
    repetitions = read_int("How many Repeated Multiplications do you want?: ")
    while repetitions <= 0:
        repetitions = read_int(
            "Only Positive Repetitions are Possible. How Many do you want?: "
        )
    py_time, py_result = time_repeated_operation(lambda: A * B, repetitions)
    np_time, np_result = time_repeated_operation(lambda: np_a @ np_b, repetitions)
    word = (
        "indeed"
        if np.allclose(
            np.array(py_result.Matrix, dtype=float).reshape(A.row, B.column), np_result
        )
        else "do not"
    )
    print(
        f"The Multiplication Operation is Complete!\nThe Operations has run {repetitions} Times!"
    )
    print(f"Time Taken By Python For Multiplication: {py_time * 1000:.3f} ms")
    print(f"Time Taken By Numpy For Multiplication: {np_time * 1000:.3f} ms")
    print(
        f"Numpy is {py_time / np_time:.3f}X faster than Pure Python, found after {repetitions} Multiplications."
        if py_time >= np_time
        else f"Pure Python is {np_time / py_time:.3f}X faster than Numpy, found after {repetitions} multiplications."
    )
    print(f"The Results {word} match!")


main_menu = {
    1: ("Create / Load Matrix", create_matrix_menu),
    2: ("View / Manage Workspace", manage_workspace_menu),
    3: ("Matrix Operations", operations_menu),
    4: ("NumPy Speed Race", speed_race_menu),
    5: ("Exit", None),
}


def main():
    while True:
        for i, (j, k) in main_menu.items():
            print(f"{i}. {j}")
        num1 = read_int("Enter The Choice:")
        if num1 == 5:
            return print("Operations Complete, Exiting From Program!")
        elif num1 not in main_menu:
            print("Invalid Choice!")
        elif num1 == 1:
            count = read_int("How Many Matrices?: ")
            if count < 0:
                print("Enter a non-negative number of matrices.")
                continue
            for _ in range(count):
                main_menu[1][1]()
        else:
            main_menu[num1][1]()


if __name__ == "__main__":
    main()
