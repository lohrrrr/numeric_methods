"""Практика: метод Гаусса (с pivoting и без) для СЛАУ 4x4."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np

from lib.gauss import gauss_solve, gauss_no_pivot

# Задача 1

A1 = [
    [1, 2, 3, 4],
    [2, 3, 4, 1],
    [3, 4, 1, 2],
    [4, 1, 2, 3],
]

b1 = [30, 25, 24, 27]


def main():
    A1_np = np.array(A1, dtype=float)
    b1_np = np.array(b1, dtype=float)

    print("det A       =", np.linalg.det(A1_np))
    print("rank(A)     =", np.linalg.matrix_rank(A1_np))
    print("cond(A)     =", np.linalg.cond(A1_np))
    print(
        "rank([A|b]) =", np.linalg.matrix_rank(np.column_stack([A1_np, b1_np]))
    )

    x_no_pivot = gauss_no_pivot(A1, b1)
    print("Решение без pivoting:", [round(v, 6) for v in x_no_pivot])

    x_pivot = gauss_solve(A1, b1, verbose=True)
    print("\nРешение (с pivoting):", [round(v, 6) for v in x_pivot])

    x_np = np.linalg.solve(A1_np, b1_np)
    print("NumPy:               ", x_np)

    print("Совпадает (no pivot):", np.allclose(x_no_pivot, x_np))
    print("Совпадает (pivot):   ", np.allclose(x_pivot, x_np))

    for i in range(len(A1)):
        lhs = sum(A1[i][j] * x_pivot[j] for j in range(len(A1)))
        print(f"Уравнение {i + 1}: {lhs:.10f}  (должно быть {b1[i]})")


if __name__ == "__main__":
    main()
