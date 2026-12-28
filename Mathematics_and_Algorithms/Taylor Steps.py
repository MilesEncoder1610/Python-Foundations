"""
Taylor Series Convergence Benchmark (b^y via e^(y * ln(b)))

Measures the exact number of Taylor series terms required for IEEE 754 float64
convergence when computing powers b^y, and compares the empirical modal step
counts against a theoretical bound derived from Stirling's approximation.

Usage Constraints & Input Requirements:
    - Base (max_base): Must be >= 1.0 (since ln(b) < 0 for b < 1 causes domain
      errors in the Stirling Newton-Raphson solver).
    - Exponent (max_exp): Must be > 0.0.
    - Step Sizes (base_size, exp_size): Must be > 0.0.
    - Overflow Note: For x = y * ln(b) > ~709.78, float64 overflows to inf;
      step counting halts safely at overflow.
    - Python Version: Requires Python 3.12+ (uses nested single quotes inside
      f-strings during file export).
"""

from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def exp_grid(max_exp, exp_size):
    return np.round(
        np.arange(1, round(max_exp / exp_size) + 1) * exp_size, len(f"{exp_size}")
    )


def Log_grid(max_base, base_size):
    return np.log(
        1
        + np.arange(round(1 + (max_base - 1) / base_size, len(f"{max_base}")))
        * base_size
    )


def steps_conv(log_arr, exp):
    x = log_arr * exp
    terms = np.ones_like(log_arr, dtype=float)
    total = np.ones_like(log_arr, dtype=float)
    steps = np.ones_like(log_arr, dtype=int)
    condn = (x != 0) & np.isfinite(x)
    while np.any(condn):
        terms[condn] *= x[condn] / steps[condn]
        steps[condn] += 1
        total[condn] += terms[condn]
        condn[condn] = np.isfinite(total[condn]) & (
            total[condn] - terms[condn] != total[condn]
        )
    return steps


def Stirling(Log_Base, exp):
    x = Log_Base * exp
    if not x:
        return 1.0
    C1, C2 = np.log(2 * np.pi) / 2 + np.log(np.finfo(float).eps) + x, 1 + np.log(x)
    n = x * np.e - np.log(np.finfo(float).eps)
    Condn = True
    while Condn:
        f = C1 + (n + 0.5) * np.log(n) - C2 * n
        df = 1 + np.log(n) + 0.5 / n - C2
        frac = f / df
        n -= frac
        Condn = abs(frac) >= 1e-12 * n
    return n


def Summary(steps, exp, Log_Base):
    bin = Counter(steps[::-1].tolist())
    mode = bin.most_common(1)[0][0]
    return {
        "Exponent": exp,
        "Step-Counts": bin,
        "Modal Steps": mode,
        "Stirling Prediction": np.ceil(round(Stirling(Log_Base, exp), 2)),
    }


def File(step_arr, text_path, excel_path):
    with open(text_path, "w") as file:
        file.writelines(
            f"The Tally for Exponent {f'{i['Exponent']}'} is: {dict.__repr__(i['Step-Counts'])}\n"
            for i in step_arr
        )
        file.write(
            f"\n{{Exponent : Modal Steps}}:\n{{{'  '.join(f'{i['Exponent']}: {round(i['Modal Steps'])}' for i in step_arr)}}}"
        )
    pd.DataFrame(step_arr).drop(columns=["Step-Counts"]).to_excel(
        excel_path, index=False
    )


def Plot(Results):
    expo = [i["Exponent"] for i in Results]
    Steps = [i["Modal Steps"] for i in Results]
    Strlng = [i["Stirling Prediction"] for i in Results]
    _, ax = plt.subplots(figsize=(5, 5))
    ax.plot(expo, Steps, color="royalblue", linewidth=3, label="Actual Modal Steps")
    ax.plot(
        expo,
        Strlng,
        color="red",
        linestyle="--",
        linewidth=3,
        label="Predicted Modal Steps",
    )
    ax.set_title("Taylor Series Prediction: Actual vs Prediction", fontsize=13)
    ax.set_xlabel("Exponent", fontsize=14)
    ax.set_ylabel("Steps", fontsize=14)
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend(fontsize=11)
    plt.tight_layout()
    plt.show()


def Run():
    print(
        "Welcome🙏\nToday we are dealing with an Interesting Question......\nHow many Steps does it take for Machine for Converging a Taylor Series?\nLET'S FIND OUT!"
    )
    Base = float(input("Enter the Base till which considered: "))
    Base_size = float(input("Enter Base Step-Size: "))
    Exp = float(input("Enter the Exponent till which considered: "))
    Exp_size = float(input("Enter Exponent Step-Size: "))
    print(
        f"The Experiment is Being Run on Base-Numbers {{1, {1 + Base_size}, {1 + 2 * Base_size},.....{Base}}} with Exponents {{{Exp_size}, {2 * Exp_size},.....{Exp}}}"
    )
    Exp_Grid = exp_grid(Exp, Exp_size)
    Log_Grid = Log_grid(Base, Base_size)
    Results = [
        Summary(steps_conv(Log_Grid, exp), exp, Log_Grid[-1]) for exp in Exp_Grid
    ]
    print("All Results Have been Successfully Captured!")
    text_path = input(
        "Enter The Name of The Text-File in which You want to save your Data: "
    )
    excel_path = input(
        "Enter The Name of The Excel-File in which you want to save your Data: "
    )
    while True:
        try:
            File(
                Results,
                text_path + f"{'' if text_path.endswith('.txt') else '.txt'}",
                excel_path + f"{'' if excel_path.endswith('.xlsx') else '.xlsx'}",
            )
            break
        except PermissionError:
            print(
                "The Excel-File is open, Hence Data Saving Not Possible! Please Close Immediately"
            )
            inp = input("Are You Done Closing?: ").lower()
            if inp in {"yes", "y"}:
                continue
    print(
        "The Data Has been Written into the Files in which You want. You can Now safely take a Look....."
    )
    print("A Plot of The Exponent v/s The Steps has been Given too.... Take a Look!")
    Plot(Results)


if __name__ == "__main__":
    Run()
