"""Практика: МНК-аппроксимация — влияние выброса на линейную регрессию."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
import matplotlib.pyplot as plt

from lib.approximation import least_squares_linear


def metrics(y, y_pred):
    """Возвращает (R^2, RMSE) для набора данных."""
    n = len(y)
    ss_res = np.sum((y - y_pred) ** 2)
    ss_tot = np.sum((y - y.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / n)
    return r2, rmse


def main():
    # — 1. Синтетические шумные данные ————————————————
    # Истинная зависимость: y = 3x + 2.0, шум σ = 1.5, выброс в i = 15
    rng = np.random.default_rng(0)
    n = 30
    x = rng.uniform(0, 10, n)
    y_true = 3.0 * x + 2.0
    y = y_true + rng.normal(0, 1.5, n)
    y[14] = y[14] + 20.0

    # — 2. МНК для линейной модели (вручную) ————————————————
    a_all, b_all = least_squares_linear(x, y)
    print(f"МНК с выбросом: y = {a_all:.4f} x + {b_all:.4f}")

    # — 3. Прогноз, остатки, метрики (с выбросом) ————————————————
    y_pred_all = a_all * x + b_all
    residuals_all = y - y_pred_all
    r2_all, rmse_all = metrics(y, y_pred_all)

    # — 4. МНК без выброса ————————————————
    mask = np.ones(n, dtype=bool)
    mask[14] = False
    x_clean = x[mask]
    y_clean = y[mask]

    a_clean, b_clean = least_squares_linear(x_clean, y_clean)
    print(f"МНК без выброса: y = {a_clean:.4f} x + {b_clean:.4f}")

    y_pred_clean = a_clean * x_clean + b_clean
    residuals_clean = y_clean - y_pred_clean
    r2_clean, rmse_clean = metrics(y_clean, y_pred_clean)

    # — 5. Сводная таблица ————————————————
    print(f"\n{'Случай':>15} | {'a':>8} | {'b':>8} | {'R^2':>8} | {'RMSE':>8}")
    print("-" * 58)
    print(
        f"{'С выбросом':>15} | {a_all:>8.4f} | {b_all:>8.4f} | "
        f"{r2_all:>8.4f} | {rmse_all:>8.4f}"
    )
    print(
        f"{'Без выброса':>15} | {a_clean:>8.4f} | {b_clean:>8.4f} | "
        f"{r2_clean:>8.4f} | {rmse_clean:>8.4f}"
    )
    print(
        f"{'Истина':>15} | {3.0:>8.4f} | {2.0:>8.4f} | {'—':>8} | {1.5:>8.4f}"
    )

    print(f"\nОстаток в точке выброса (с выбросом): {residuals_all[14]:.4f}")

    # — 6. Графики остатков для обоих случаев ————————————————
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # левый: остатки с выбросом
    axes[0].scatter(y_pred_all, residuals_all, alpha=0.6, color="crimson")
    axes[0].axhline(0, color="black", lw=1, linestyle="--")
    axes[0].set_xlabel("прогноз ý")
    axes[0].set_ylabel("остаток у - ý")
    axes[0].set_title("Остатки: с выбросом")
    axes[0].grid(True, alpha=0.3)

    # правый: остатки без выброса
    axes[1].scatter(
        y_pred_clean, residuals_clean, alpha=0.6, color="steelblue"
    )
    axes[1].axhline(0, color="black", lw=1, linestyle="--")
    axes[1].set_xlabel("прогноз ý")
    axes[1].set_ylabel("остаток у - ý")
    axes[1].set_title("Остатки: без выброса")
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
