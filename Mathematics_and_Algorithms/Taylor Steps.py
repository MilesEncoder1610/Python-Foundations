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
    """Build exponent samples from one step through ``max_exp``.

    Args:
        max_exp: Inclusive maximum exponent.
        exp_size: Positive spacing between samples.

    Returns:
        A rounded NumPy array of exponent samples.
    """
    # nextafter prevents a floating-point quotient just below an integer
    # from accidentally dropping the corresponding endpoint sample.
    return np.round(
        np.arange(1, int(np.floor(np.nextafter(max_exp / exp_size, np.inf))) + 1)
        * exp_size,
        len(f"{exp_size}"),
    )


def log_grid(max_base, base_size):
    """Build natural-log samples for bases starting at 1.

    Args:
        max_base: Maximum base to include.
        base_size: Positive spacing between base samples.

    Returns:
        A NumPy array containing the natural logs of the sampled bases.
    """
    return np.log(
        1
        + np.arange(
            1 + int(np.floor(round((max_base - 1) / base_size, len(f"{max_base}"))))
        )
        * base_size
    )


def steps_conv(log_arr, exp):
    """Count Taylor-series terms until additions stop changing float64 totals.

    Args:
        log_arr: Array of natural-log base values.
        exp: Exponent applied to each base.

    Returns:
        An integer NumPy array of convergence step counts.
    """
    x = log_arr * exp
    terms = np.ones_like(log_arr, dtype=float)
    total = np.ones_like(log_arr, dtype=float)
    steps = np.ones_like(log_arr, dtype=int)
    condn = (x != 0) & np.isfinite(x)
    while np.any(condn):
        terms[condn] *= x[condn] / steps[condn]
        steps[condn] += 1
        total[condn] += terms[condn]
        # Keep entries active only while the latest term changes the total.
        condn[condn] = np.isfinite(total[condn]) & (
            total[condn] - terms[condn] != total[condn]
        )
    return steps


def stirling(log_base, exp):
    """Estimate the Taylor-term threshold using a Stirling-based solve.

    Args:
        log_base: Natural logarithm of a base.
        exp: Exponent applied to the base.

    Returns:
        The estimated term count as a float.
    """
    x = log_base * exp
    if not x:
        return 1.0
    c1, c2 = np.log(2 * np.pi) / 2 + np.log(np.finfo(float).eps) + x, 1 + np.log(x)
    n = x * np.e - np.log(np.finfo(float).eps)
    condn = True
    while condn:
        f = c1 + (n + 0.5) * np.log(n) - c2 * n
        df = 1 + np.log(n) + 0.5 / n - c2
        frac = f / df
        n -= frac
        condn = abs(frac) >= 1e-12 * n
    return n


def summary(steps, exp, log_base):
    """Summarize observed step counts and the Stirling prediction.

    Args:
        steps: Step counts produced for a set of bases.
        exp: Exponent associated with those counts.
        log_base: Natural logarithm of the maximum sampled base.

    Returns:
        A result dictionary containing the count distribution, mode, and
        rounded Stirling prediction.
    """
    counts = Counter(steps[::-1].tolist())
    mode = counts.most_common(1)[0][0]
    return {
        "Exponent": exp,
        "Step-Counts": counts,
        "Modal Steps": mode,
        "Stirling Prediction": np.ceil(round(stirling(log_base, exp), 2)),
    }


def file(step_arr, text_path, excel_path):
    """Write detailed text results and a summary spreadsheet.

    Args:
        step_arr: Sequence of per-exponent result dictionaries.
        text_path: Destination path for the text report.
        excel_path: Destination path for the Excel summary.
    """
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


def plot(results):
    """Display observed modal steps alongside Stirling predictions.

    Args:
        results: Sequence of per-exponent result dictionaries.
    """
    expo = [i["Exponent"] for i in results]
    steps = [i["Modal Steps"] for i in results]
    stirling_steps = [i["Stirling Prediction"] for i in results]
    _, ax = plt.subplots(figsize=(5, 5))
    ax.plot(expo, steps, color="royalblue", linewidth=3, label="Actual Modal Steps")
    ax.plot(
        expo,
        stirling_steps,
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


def run():
    """Run the interactive convergence benchmark, export its results, and plot them."""
    print(
        "Welcome!\nThis experiment estimates how many Taylor-series terms are needed "
        "for float64 convergence when evaluating b^y."
    )
    base = float(input("Enter the maximum base to test (must be at least 1): "))
    while base < 1:
        base = float(input("Base must be at least 1. Enter another value: "))
    base_size = float(input("Enter the positive base step size: "))
    while base_size <= 0:
        base_size = float(
            input("Base step size must be greater than 0. Enter another!!: ")
        )
    exp = float(input("Enter the maximum exponent to test (must be greater than 0): "))
    while exp <= 0:
        exp = float(
            input("Maximum exponent must be greater than 0. Enter another value: ")
        )
    exp_size = float(input("Enter the positive exponent step size: "))
    while exp_size <= 0:
        exp_size = float(
            input("Exponent step size must be greater than 0. Try another!!: ")
        )
    if exp < exp_size:
        print(
            f"No exponent samples fit: the first step ({exp_size:g}) is greater "
            f"than the maximum exponent ({exp:g})."
        )
        return
    exp_grid_values = exp_grid(exp, exp_size)
    log_grid_values = log_grid(base, base_size)
    print(
        f"Base samples start at 1, increase by {base_size:g}, and do not exceed "
        f"{base:g}; the last sampled base is {np.exp(log_grid_values[-1]):g}."
    )
    print(
        f"Exponent samples start at {exp_size:g}, increase by {exp_size:g}, and "
        f"do not exceed {exp:g}; the last sampled exponent is {exp_grid_values[-1]:g}."
    )
    results = [
        summary(steps_conv(log_grid_values, exponent), exponent, log_grid_values[-1])
        for exponent in exp_grid_values
    ]
    print("All Results Have been Successfully Captured!")
    text_path = (
        input("Text output file name (without .txt): ") + ".txt"
    )
    excel_path = (
        input("Excel output file name (without .xlsx): ") + ".xlsx"
    )
    while True:
        try:
            file(results, text_path, excel_path)
            break
        except PermissionError:
            print(
                "Could not save the results. A selected file may be open or access "
                "may be denied."
            )
            inp = input("Is The File-Access Fixed: ").lower()
            if inp in {"yes", "y"}:
                continue
            return
    print(
        f"The Data Has been Written into {text_path} & {excel_path}. You can Now safely take a Look....."
    )
    print("A Plot of The Exponent v/s The Steps has been Given too.... Take a Look!")
    plot(results)


if __name__ == "__main__":
    run()
