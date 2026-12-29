"""Interactive command-line interface for the matrix library."""

from Matrix_Lib import Matrix


def read_int(prompt):
    """Prompt repeatedly until the user enters a valid integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")


def read_float(prompt):
    """Prompt repeatedly until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def time_repeated_operation(operation, repetitions):
    """Time repeated calls and return elapsed seconds and the last result.

    ``repetitions`` must be positive so that a result is produced.
    """
    from time import perf_counter

    start = perf_counter()
    for _ in range(repetitions):
        # Keep the last result so the benchmark can verify correctness afterward.
        result = operation()
    return perf_counter() - start, result


workspace = {}


create_methods = {
    1: ("Identity Matrix", Matrix.I),
    2: ("Random-Entries Matrix", Matrix.rand_mat),
    3: ("Manual Matrix", Matrix.input),
    4: ("From [[a,b],[c,d]] format", Matrix.str_mat),
    5: ("From File", Matrix.from_file),
}

manage = {
    1: "List Matrices",
    2: "View a Matrix",
    3: "Delete a Matrix",
    4: "Return to Main Menu",
}

ops = {
    # 1-8: Zero-arg unary operations -> fn(A)
    1: ("Transpose", lambda A: A.T()),  # noqa: N803
    2: ("Trace", lambda A: A.tr()),  # noqa: N803
    3: ("Determinant", lambda A: A.det()),  # noqa: N803
    4: ("Adjoint", lambda A: A.Adj()),  # noqa: N803
    5: ("Inverse", lambda A: A.inv()),  # noqa: N803
    6: ("RREF", lambda A: A.rref()),  # noqa: N803
    7: ("Rank", lambda A: A.rank()),  # noqa: N803
    8: ("PLU Decomposition", lambda A: A.PLU()),  # noqa: N803
    # 9-10: Single scalar/integer argument -> fn(A, k)
    9: ("Power (A ** k)", lambda A, k: A**k),  # noqa: N803
    10: ("Scalar Multiplication (A * k)", lambda A, k: A * k),  # noqa: N803
    # 11-12: Row and column arguments -> fn(A, r, c)
    11: ("Minor (r, c)", lambda A, r, c: A.minor(r, c)),  # noqa: N803
    12: ("Cofactor (r, c)", lambda A, r, c: A.cofactor(r, c)),  # noqa: N803
    # 13-16: Two-matrix operations -> fn(A, B)
    13: ("Add (A + B)", lambda A, B: A + B),  # noqa: N803
    14: ("Subtract (A - B)", lambda A, B: A - B),  # noqa: N803
    15: ("Matrix Multiply (A * B)", lambda A, B: A * B),  # noqa: N803
    16: ("Solve AX = B", lambda A, B: A.solve(B)),  # noqa: N803
}


def create_matrix_menu(name1=None):
    """Create a matrix through the CLI and store it in the workspace.

    If ``name1`` is provided, use it as the workspace name; otherwise prompt
    for a name and suggest one based on the current workspace size.
    """
    matrix_name = (
        input("Give a Name for The Matrix:") or f"A{len(workspace)}"
        if name1 is None
        else name1
    )
    for i, (j, _) in create_methods.items():
        print(f"{i}. {j}")
    while True:
        method = read_int("Pick Your Method:")
        if method not in create_methods:
            print("Invalid Value!")
            continue
        if method == 5:
            rows = columns = 0
        else:
            rows = read_int("Number of Rows:")
            columns = read_int("Number of Columns:") if method != 1 else 0
        if method == 1:
            workspace[matrix_name] = create_methods[1][1](rows)
        elif method == 2:
            workspace[matrix_name] = create_methods[2][1](
                rows,
                columns,
                read_int("How Many Digits in a Number?:"),
            )
        elif method == 3:
            try:
                workspace[matrix_name] = create_methods[3][1](rows, columns)
            except ValueError:
                print("Entered Values contain Non-Numeric Character!")
                continue
        elif method == 4:
            try:
                workspace[matrix_name] = create_methods[4][1](
                    input("Enter The Entire Matrix in [[1,2],[3,4]] Format:"),
                    rows,
                    columns,
                )
            except ValueError:
                print("Entered Values contain Non-Numeric Character!")
                continue
        elif method == 5:
            name = input("Enter Name of File:").strip()
            try:
                matrix1 = create_methods[5][1](name)
            except ValueError:
                print("The Given File has Non-Numeric Entries!")
                continue
            if matrix1 is None:
                continue
            workspace[matrix_name] = matrix1
        break


def operations_menu():
    """Prompt for a matrix operation and display its result."""
    for i, (j, _) in ops.items():
        print(f"{i}. {j}")
    num = read_int("Enter Number for Operation: ")
    if num not in ops:
        print("Invalid Operation!")
        return
    A = input(f"Name of Matrix-1 for {ops[num][0]}?:")  # noqa: N806
    if A == "PLU Decomposition":
        c = read_int(
            "Enter The Number For Matrix:\n1. P-Matrix\n2. L-Matrix\n3. U-Matrix:"
        )
        if c not in (1, 2, 3):
            return print("Choose 1, 2, or 3")
    if A not in workspace:
        print("Matrix not found in workspace!")
        return
    # Unary operations occupy 1-8; the remaining groups need extra inputs.
    if num > 0 and num < 9:
        result = (
            ops[num][1](workspace[A])
            if A != "PLU Decomposition"
            else ops[num][1](workspace[A][c - 1])
        )
        if result is None:
            return
        if num not in (2, 3, 7):
            workspace[ops[num][0]] = result
        print(f"{ops[num][0]} has Completed Successfully!")
        if num in (1, 4, 5, 6):
            print("The Resultant Matrix is:\n", result)
        if num in (2, 3, 7):
            print(f"The Value of {ops[num][0]} is: {result}")
        if num == 8:
            print(
                "The Matrices are:\nP-Matrix:\n",
                result[0],
                "\nL-Matrix\n",
                result[1],
                "\nU-Matrix\n",
                result[2],
            )
    elif num == 9 or num == 10:
        k = (
            read_int(f"Enter k for {ops[num][0]}")
            if num == 9
            else read_float(f"Enter k for {ops[num][0]}")
        )
        result = (
            ops[num][1](workspace[A], k)
            if A != "PLU Decomposition"
            else ops[num][1](workspace[A][c - 1], k)
        )
        if result is None:
            return
        workspace[ops[num][0]] = result
        print(f"{ops[num][0]} has Completed Successfully!")
        print(f"The Resultant Matrix is:{workspace[ops[num][0]]}")
    elif num == 11 or num == 12:
        r, c = read_int("Enter Row:"), read_int("Enter Column:")
        result = (
            ops[num][1](workspace[A], r, c)
            if A != "PLU Decomposition"
            else ops[num][1](workspace[A][c - 1], r, c)
        )
        if result is None:
            return
        print(f"{ops[num][0]} has Completed Successfully!")
        print(f"The {ops[num][0]} for r={r},c={c} is:{result}")
    elif num != 17:
        B = input(f"Name of Matrix-2 for {ops[num][0]}?:")  # noqa: N806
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
                result = ops[num][1](workspace[A], workspace[B])
            else:
                result = ops[num][1](workspace[A], workspace[B][c - 1])
        else:
            if B != "PLU Decomposition":
                result = ops[num][1](workspace[A][c - 1], workspace[B])
            else:
                result = ops[num][1](workspace[A][c - 1], workspace[B][c - 1])
        if result is None:
            return
        workspace[ops[num][0]] = result
        print(f"{ops[num][0]} has Completed Successfully!")
        print(f"The Resultant Matrix is: {workspace[ops[num][0]]}")


def manage_workspace_menu(choice=None):
    """List, display, or delete matrices in the workspace."""
    while True:
        for i, j in manage.items():
            print(f"{i}. {j}")
        num = read_int("Enter The Choice") if choice is None else choice
        if num not in (1, 2, 3, 4):
            print("Choose 1, 2, 3 or 4")
            continue
        if num == 3:
            name = input("Name Of Matrix to be Deleted: ")
            if name not in workspace:
                print("Invalid Deletion Attempted, safely continued!")
                continue
            del workspace[name]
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
            A = input("Which Matrix to Display?: ")  # noqa: N806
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
    """Compare repeated pure-Python and NumPy matrix multiplication timings."""
    import numpy as np

    print("To Compare Performance Of Numpy against Pure Python:")
    row_a, column_a = (
        read_int("Enter Number Of Rows(>=2) for Random-Matrix A:"),
        read_int("Enter Number Of Columns(>=2) for Random-Matrix A:"),
    )
    row_b, column_b = (
        read_int("Enter Number Of Rows(>=2) for Random-Matrix B:"),
        read_int("Enter Number Of Columns(>=2) for Random-Matrix B:"),
    )
    while column_a != row_b:
        print("Columns in A should be equal to Rows in B for Matrix Multiplication!")
        column_a, row_b = (
            read_int("Enter Number Of Columns(>=2) for Random-Matrix A:"),
            read_int("Enter Number Of Rows(>=2) for Random-Matrix B:"),
        )
    A = Matrix.rand_mat(row_a, column_a)  # noqa: N806
    B = Matrix.rand_mat(row_b, column_b)  # noqa: N806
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
    """Run the main menu until the user chooses to exit."""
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
