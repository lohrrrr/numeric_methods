"""Задача 1: корень f(x) = x^3 - 2x - 5 на [2, 3] методом бисекции."""
import math

from bisection import bisection, print_journal


def f1(x):
    return x**3 - 2*x - 5


def run():
    print("ЗАДАЧА 1. f(x) = x^3 - 2x - 5 на [2, 3]")
    print(f"f(2) = {f1(2)}")
    print(f"f(3) = {f1(3)}")
    print("Знак меняется: f(2) < 0 < f(3), корень на [2, 3] есть.")

    root1, j1, s1 = bisection(f1, 2, 3, eps=1e-6)
    print_journal(j1, "f(x) = x^3 - 2x - 5, [2, 3], eps=1e-6")
    print(f"\nкорень: {root1:.9f}")
    print(f"f(root) = {f1(root1):.3e}")
    print(f"статус: {s1}, итераций: {len(j1)}")

    first_small = None
    for row in j1:
        if row["length"] < 1e-6:
            first_small = row["iter"]
            break
    print(f"Длина впервые стала < 1e-6 на итерации: {first_small}")
    print(f"Теоретическая оценка log2(1/1e-6) = {math.log2(1/1e-6):.3f} "
          f"→ округляя вверх: {math.ceil(math.log2(1/1e-6))}")


if __name__ == "__main__":
    run()
