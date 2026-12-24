"""Практика: линейная интерполяция и полином Лагранжа для таблицы e^x."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
import matplotlib.pyplot as plt

from lib.interpolation import linear_interp, lagrange


def main():
    # — Данные: таблица значений e^x ————————————————
    x_table = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
    y_table = np.array([1.0, 2.718, 7.389, 20.086, 54.598])
    x_test = np.array([0.5, 1.5, 2.5, 3.5])

    # — Восстановление промежуточных значений ————————————————
    print(
        f"{'x':>4} | {'e^x':>12} | {'линейная':>12} | "
        f"{'ошибка лин':>12} | {'Лагранж':>12} | {'ошибка Лагр':>12}"
    )
    print("-" * 84)

    for x in x_test:
        true_value = np.exp(x)
        linear_value = linear_interp(x_table, y_table, x)
        lagrange_value = lagrange(x_table, y_table, x)
        linear_error = abs(linear_value - true_value)
        lagrange_error = abs(lagrange_value - true_value)

        print(
            f"{x:>4.1f} | {true_value:>12.6f} | {linear_value:>12.6f} | "
            f"{linear_error:>12.6e} | {lagrange_value:>12.6f} | "
            f"{lagrange_error:>12.6e}"
        )

    # — Визуализация ————————————————
    x_dense = np.linspace(x_table[0], x_table[-1], 300)
    y_true = np.exp(x_dense)
    y_linear = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
    y_lagrange = np.array([lagrange(x_table, y_table, x) for x in x_dense])

    plt.figure(figsize=(10, 6))
    plt.plot(x_dense, y_true, "k--", linewidth=1, label="e^x — эталон")
    plt.plot(
        x_dense, y_linear, "b-", linewidth=2, label="линейная интерполяция"
    )
    plt.plot(
        x_dense, y_lagrange, "r-", linewidth=1.5, label="полином Лагранжа"
    )
    plt.plot(x_table, y_table, "ko", markersize=8, label="узлы таблицы")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.title("Интерполяция табличных значений e^x")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
