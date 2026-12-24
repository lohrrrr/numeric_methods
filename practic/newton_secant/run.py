"""Практика: Ньютон / секущие / бисекция для f(x) = x^3 - 2x + 2."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import matplotlib.pyplot as plt

from lib.rootfinding import newton, secant, bisection


DF_KEY = "f" + "'" + "(x)"


def print_journal_newton(journal, title=""):
    if title:
        print(f"\n=== {title} ===")
    header = " | ".join(
        [
            f"{'k':>3}",
            f"{'x':>14}",
            f"{'f(x)':>14}",
            (DF_KEY + ":>14").rjust(17),
            f"{'шаг':>10}",
        ]
    )
    print(header)
    print("-" * 70)
    for row in journal:
        print(
            f"{row['iter']:>3} | {row['x']:>14.10f} | {row['f(x)']:>14.3e} | "
            f"{row[DF_KEY]:>14.3e} | {row['step']:>10.2e}"
        )


def print_journal_secant(journal, title=""):
    if title:
        print(f"\n=== {title} ===")
    print(
        f"{'k':>3} | {'x_prev':>14} | {'x_curr':>14} | "
        f"{'f_curr':>14} | {'шаг':>10}"
    )
    print("-" * 70)
    for row in journal:
        print(
            f"{row['iter']:>3} | "
            f"{row['x_prev']:>14.10f} | {row['x_curr']:>14.10f} | "
            f"{row['f_curr']:>14.3e} | {row['step']:>10.2e}"
        )


def main():
    # f(x) = x^3 - 2x + 2
    def f(x):
        return x**3 - 2 * x + 2

    def df(x):
        return 3 * x**2 - 2

    # График -3 3
    xs = [i * 0.01 for i in range(-300, 301)]
    ys = [f(x) for x in xs]

    plt.figure()
    plt.plot(xs, ys)
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.title("f(x) = x^3 - 2x + 2")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    plt.show()

    # Ньютона x0 = 0
    root_n0, jn0, status_n0 = newton(f, df, x0=0.0, eps=1e-12)
    print_journal_newton(jn0, "Ньютон: f(x) = x^3 - 2x + 2, x0 = 0")
    print(
        f"корень = {root_n0:.12f},  итераций: {len(jn0)},  статус: {status_n0}"
    )

    # Ньютона x0 = -2
    root_n2, jn2, status_n2 = newton(f, df, x0=-2.0, eps=1e-12)
    print_journal_newton(jn2, "Ньютон: f(x) = x^3 - 2x + 2, x0 = -2")
    print(
        f"корень = {root_n2:.12f},  итераций: {len(jn2)},  статус: {status_n2}"
    )

    # Метод секущих x0 = -2 x1 = -1
    root_s, js, status_s = secant(f, x0=-2.0, x1=-1.0, eps=1e-12)
    print_journal_secant(js, "Секущие: f(x) = x^3 - 2x + 2, x0 = -2, x1 = -1")
    print(f"корень = {root_s:.12f},  итераций: {len(js)},  статус: {status_s}")

    # Бисекция -2 -1
    root_b, n_b = bisection(f, -2.0, -1.0, eps=1e-12)
    print(f"\nБисекция: f(x) = x^3 - 2x + 2, [-2, -1]")
    print(f"корень = {root_b:.12f},  итераций: {n_b}")

    # Таблица: метод -> старт -> корень -> итераций
    print(
        f"\n{'Метод':<12} | {'Старт':<16} | {'Корень':<20} | {'Итераций':>10}"
    )
    print("-" * 66)
    print(
        f"{'Ньютон':<12} | {'x0 = 0':<16} | {root_n0:<20.12f} | {len(jn0):>10}"
    )
    print(
        f"{'Ньютон':<12} | {'x0 = -2':<16} | "
        f"{root_n2:<20.12f} | {len(jn2):>10}"
    )
    print(
        f"{'Секущие':<12} | {'x0=-2, x1=-1':<16} | "
        f"{root_s:<20.12f} | {len(js):>10}"
    )
    print(
        f"{'Бисекция':<12} | {'[-2, -1]':<16} | {root_b:<20.12f} | {n_b:>10}"
    )


if __name__ == "__main__":
    main()
