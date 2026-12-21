def linear_solver(a, b):
    return -b / a if a else not b


def EqnSolver(n, var):
    for i in n:
        if i == var or i == 1:
            continue
        n[1] -= n[i] * float(input(f"Enter Value of {i}: "))
    return n[1] / n[var] if n[var] else not n[1]


def simul_eqn_solver(n, arr):
    np_A = arr[:, :-1]
    np_b = arr[:, -1]
    np_Aug_rank = np.linalg.matrix_rank(arr)
    Soln, _, np_A_rank, _ = np.linalg.lstsq(np_A, np_b)
    condn = None if np_A_rank == n else not np_A_rank < np_Aug_rank
    return Soln, condn


def quadratic_solver(a, b, c):
    if a == 0:
        return linear_solver(b, c), True
    return (-b + (b**2 - 4 * a * c) ** (0.5)) / (2 * a), (
        -b - (b**2 - 4 * a * c) ** (0.5)
    ) / (2 * a)


def exponential_solver(a, m, c, b):
    from math import log

    if a == 1:
        return b == 1
    return linear_solver(m, c - log(b, a))


ops = {
    1: "Linear Equations: {ax + b = 0}",
    2: "Give 2 values,Solve for 3rd: {ax + by + cz = n}",
    3: "Simultaneous Linear Equations: {AX = B}",
    4: "Quadratic Equations: {ax^2 + bx + c = 0}",
    5: "Exponential Equations: {a^(mx + c) = b}",
    6: "Exit",
}
while True:
    print("Yo Broski!👋\nFollowing Types Of Equations are Solvable:")
    for i, j in ops.items():
        print(f"{i}. {j}")
    try:
        M = int(input("Enter Your Choice: "))
        if M == 1:
            print("Linear Equation Of The Form {ax + b = 0}")
            a = float(input("Enter value of a: "))
            b = float(input("Enter value of b: "))
            ans = linear_solver(a, b)
            if not isinstance(ans, bool):
                print(f"The unique solution for x is: {ans:.6zg}")
                continue
            print(
                "Division by Zero huh?😏\nI guess I have some answer: ",
                "Truly Infinite Solutions!😁" if ans else "No Solution! 😞",
            )
        elif M == 2:
            print("Linear Equation Of The Form {ax + by + cz = n}")
            set1 = {
                "x": float(input("Enter value of a: ")),
                "y": float(input("Enter value of b: ")),
                "z": float(input("Enter value of c: ")),
                1: float(input("Enter value of n: ")),
            }
            var = input("Which Variable do you want to solve for?🤔: ").lower()
            ans = EqnSolver(set1, var) if var in set1 else None
            if not isinstance(ans, bool):
                print(
                    "No such Variable; Try Again!"
                    if ans is None
                    else f"The value of {var} is: {ans:.6zg}"
                )
                continue
            print(
                "You sure you want an Answer?😏",
                "Every Value Works😁" if ans else "None Work😞",
            )
        elif M == 3:
            import numpy as np

            n = int(input("How Many variables do you plan to calculate?: "))
            sub = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
            eqn = int(input("How Many Equations do you have?: "))
            if n <= 0 or eqn <= 0:
                raise ValueError
            print(
                f"Solving The System of {eqn} Equations in The Form: {' + '.join(f'a{str(i + 1).translate(sub)}x{str(i + 1).translate(sub)}' for i in range(n))} = b"
            )
            np_Aug = np.zeros((eqn, n + 1), dtype=float)
            for i in range(eqn):
                a = input(
                    f"Enter Coefficents and Constant-Term of Equation {i + 1} (separated By space): "
                ).split()
                while len(a) != n + 1:
                    a = input(
                        f"{'Less' if len(a) < n + 1 else 'More'} Data Detected! Enter for Equation {i + 1} again...: "
                    ).split()
                np_Aug[i] = list(map(float, a))
            Ans, Cond = simul_eqn_solver(n, np_Aug)
            if Cond is False:
                print("The Given System Has No Solutions.... 😞")
                continue
            print(
                f"The Given System Has {'a Unique Solution! 😀' if Cond is None else 'Infinite Solutions! 😁\nThis is one of Them That Works.....'}"
            )
            print(
                ", ".join(
                    f"x{str(i + 1).translate(sub)} = {Ans[i]:.6zg}" for i in range(n)
                )
            )
        elif M == 4:
            print("Quadratic Equation Of The Form: ax^2 + bx + c = 0")
            a = float(input("Enter value of a: "))
            b = float(input("Enter value of b: "))
            c = float(input("Enter value of c: "))
            Ans1, Ans2 = quadratic_solver(a, b, c)
            if Ans2 is True:
                print("Coefficient of x² is 0. Hence Reduces to Linear Equation....")
                print(
                    f"The Unique Solution of x is: {Ans1:.6zg}"
                    if not isinstance(Ans1, bool)
                    else "Truly Infinite Solutions!😁"
                    if Ans1
                    else "No Solutions...😞"
                )
                continue
            if Ans1 - Ans2:
                print(
                    f"The Roots of the Equation are {'Complex' if isinstance(Ans1, complex) else 'Real'} and Distinct!\nx₁ = {Ans1:.6zg}, x₂ = {Ans2:.6zg}"
                )
            else:
                print(
                    f"The Roots of the Equation are Real and Equal!\nx₁ = x₂ = {Ans1:.6zg}"
                )
        elif M == 5:
            print("Exponential Equation Of The Form: a^(mx + c) = b")
            a = float(input("Enter Value for a: "))
            m = float(input("Enter Value for m: "))
            c = float(input("Enter Value for c: "))
            b = float(input("Enter Value for b: "))
            ans = exponential_solver(a, m, c, b) if (a > 0 and b > 0) else None
            if not isinstance(ans, bool):
                print(
                    "Invalid Base/Argument; Hence No Answer!"
                    if ans is None
                    else f"The Unique solution for x is: {ans:.6zg}"
                )
                continue
            print(
                f"No term of x huh? No worries...\n{'Truly Infinite Solutions exist!😁' if ans else 'No Solution! 😞'}"
            )
        elif M == 6:
            print("Solving Complete; I depart....")
            break
        else:
            raise ValueError
    except ValueError:
        print(
            "You stupid idiot;\nThe Value given by you is Non-Numeric/does not exist.Try again Fresh!"
        )
        continue
