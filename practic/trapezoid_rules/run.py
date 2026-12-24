"""Практика: прямоугольники и трапеции — сравнение ошибок при h -> h/2."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np

from lib.quadrature import rect_left, rect_right, rect_middle, trapezoid


def compute_errors(f, exact, h):
    """Ошибки всех четырёх схем на [0, 2] с шагом h."""
    x = np.arange(0.0, 2.0 + h / 2, h)
    y = f(x)
    return {
        "левые": abs(rect_left(y, h) - exact),
        "правые": abs(rect_right(y, h) - exact),
        "средние": abs(rect_middle(y, h) - exact),
        "трапеции": abs(trapezoid(y, h) - exact),
    }


functions = [
    ("x", lambda x: x, 2.0),
    ("x^2", lambda x: x**2, 8.0 / 3.0),
    ("e^x", lambda x: np.exp(x), np.exp(2.0) - 1.0),
]

h1 = 0.1
h2 = 0.05


def print_table(header, errors):
    print(header)
    print(
        f"{'Функция':<8} | {'левые':>10} | {'правые':>10} | "
        f"{'средние':>10} | {'трапеции':>10}"
    )
    print("-" * 62)
    for name in errors:
        e = errors[name]
        print(
            f"{name:<8} | {e['левые']:>10.6f} | {e['правые']:>10.6f} | "
            f"{e['средние']:>10.6f} | {e['трапеции']:>10.6f}"
        )


def main():
    errors_h1 = {
        name: compute_errors(f, exact, h1) for name, f, exact in functions
    }
    print_table("Ошибки при h = 0.1:", errors_h1)

    print()
    errors_h2 = {
        name: compute_errors(f, exact, h2) for name, f, exact in functions
    }
    print_table("Ошибки при h = 0.05:", errors_h2)

    print("\nВо сколько раз уменьшилась ошибка при h: 0.1 -> 0.05:")
    print(
        f"{'Функция':<8} | {'левые':>10} | {'правые':>10} | "
        f"{'средние':>10} | {'трапеции':>10}"
    )
    print("-" * 62)

    def ratio(a, b):
        return a / b if b != 0 else float("inf")

    for name, f, exact in functions:
        e1 = errors_h1[name]
        e2 = errors_h2[name]
        print(
            f"{name:<8} | {ratio(e1['левые'], e2['левые']):>10.3f} | "
            f"{ratio(e1['правые'], e2['правые']):>10.3f} | "
            f"{ratio(e1['средние'], e2['средние']):>10.3f} | "
            f"{ratio(e1['трапеции'], e2['трапеции']):>10.3f}"
        )

    print("\nВывод:")
    print(
        "На линейной функции x все методы точны, кроме левых и правых "
        "прямоугольников: у них ошибка O(h) и уменьшается примерно вдвое."
    )
    print(
        "На x^2 и e^x видно преимущество средних прямоугольников и "
        "трапеций: их ошибка O(h^2) и при уменьшении h вдвое падает "
        "примерно вчетверо."
    )
    print(
        "Левые и правые прямоугольники дают ошибку O(h): при уменьшении "
        "h вдвое ошибка уменьшается примерно в 2 раза."
    )
    print(
        "В документе средние прямоугольники для табличных данных "
        "приближены через среднее соседних узлов, поэтому здесь они "
        "совпадают с трапециями."
    )


if __name__ == "__main__":
    main()
