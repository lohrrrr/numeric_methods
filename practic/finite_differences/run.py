"""Практика: численное дифференцирование
(правая/левая/центральная разности)."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
import matplotlib.pyplot as plt

from lib.differences import forward_diff, backward_diff, central_diff


def mean_abs_error(d, d_true):
    """Средняя абсолютная ошибка по не-NaN элементам."""
    mask = ~np.isnan(d)
    return np.abs(d[mask] - d_true[mask]).mean()


def errors_for_h(h):
    """Средние ошибки трёх схем для f = sin на [0, pi] с шагом h."""
    t = np.arange(0.0, np.pi + h / 2, h)
    f = np.sin(t)
    f_true = np.cos(t)
    return (
        mean_abs_error(forward_diff(f, h), f_true),
        mean_abs_error(backward_diff(f, h), f_true),
        mean_abs_error(central_diff(f, h), f_true),
    )


def main():
    # — 1. Таблица значений f(t) = sin(t) ————————————————
    h = 0.1

    # — 2-3. Производная тремя схемами и сравнение с эталоном cos(t) ——
    err_fwd, err_bwd, err_cen = errors_for_h(h)

    print("Схема          Средняя абсолютная ошибка   Порядок (теория)")
    print(f"Правая         {err_fwd:.6f}                    O(h)")
    print(f"Левая          {err_bwd:.6f}                    O(h)")
    print(f"Центральная    {err_cen:.6f}                    O(h²)")

    # — 4. Уменьшение шага в 2 раза ————————————————
    h2 = 0.05
    err2_fwd, err2_bwd, err2_cen = errors_for_h(h2)

    print("\nПри h = 0.05:")
    print(
        f"Правая:      {err2_fwd:.6f}  "
        f"(уменьшилась в {err_fwd / err2_fwd:.2f} раз)"
    )
    print(
        f"Левая:       {err2_bwd:.6f}  "
        f"(уменьшилась в {err_bwd / err2_bwd:.2f} раз)"
    )
    print(
        f"Центральная: {err2_cen:.6f}  "
        f"(уменьшилась в {err_cen / err2_cen:.2f} раз)"
    )

    # — 5. Ошибка vs h в log-log ————————————————
    h_values = [0.2, 0.1, 0.05, 0.025]
    all_errors = np.array([errors_for_h(hh) for hh in h_values])
    errors_fwd, errors_bwd, errors_cen = all_errors.T

    log_h = np.log(h_values)
    slope_fwd = np.polyfit(log_h, np.log(errors_fwd), 1)[0]
    slope_bwd = np.polyfit(log_h, np.log(errors_bwd), 1)[0]
    slope_cen = np.polyfit(log_h, np.log(errors_cen), 1)[0]

    print("\nНаклоны в log-log (оценка порядка ошибки):")
    print(f"Правая:      {slope_fwd:.3f}  (теория: 1)")
    print(f"Левая:       {slope_bwd:.3f}  (теория: 1)")
    print(f"Центральная: {slope_cen:.3f}  (теория: 2)")

    plt.figure(figsize=(8, 5))
    plt.loglog(h_values, errors_fwd, "g^-", label="правая разность")
    plt.loglog(h_values, errors_bwd, "bv-", label="левая разность")
    plt.loglog(h_values, errors_cen, "ro-", label="центральная разность")
    plt.xlabel("h")
    plt.ylabel("средняя абсолютная ошибка")
    plt.title("Ошибка дифференцирования vs шаг h")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()

    print("\nВывод:")
    print(
        "Центральная разность точнее односторонних примерно на порядок "
        "при малых h."
    )
    print(
        "Правая и левая разности дают ошибку O(h): при уменьшении h в 2 "
        "раза ошибка падает примерно вдвое."
    )
    print(
        "Центральная разность даёт ошибку O(h²): при уменьшении h в 2 "
        "раза ошибка падает примерно вчетверо."
    )
    print(
        "Это согласуется с теорией: в центральной разности член с f'' "
        "сокращается, остаётся O(h²)."
    )


if __name__ == "__main__":
    main()
