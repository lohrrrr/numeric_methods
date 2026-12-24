"""Задача 2: три корня f(x) = x^3 - 4x на [-3, 3] + график."""
import matplotlib.pyplot as plt

from bisection import bisection


def f2(x):
    return x**3 - 4*x


def run():
    print("ЗАДАЧА 2. f(x) = x^3 - 4x на [-3, 3]")

    xs = [-3 + 0.5*i for i in range(13)]
    print("x     | f(x)")
    print("-" * 25)
    for x in xs:
        print(f"{x:>5.1f} | {f2(x):>8.3f}")

    print("\nПроверка целых точек:")
    for x in [-3, -2, -1, 0, 1, 2, 3]:
        print(f"f({x:>2}) = {f2(x):>4.0f}")

    intervals = [(-3, -1), (-1, 1), (1, 3)]
    analytic = [-2, 0, 2]

    print("\nИнтервал | корень (числ.) | корень (аналит.) | |Δ| | итераций")
    print("-" * 75)
    for (a, b), xa in zip(intervals, analytic):
        root, journal, status = bisection(f2, a, b, eps=1e-8)
        delta = abs(root - xa)
        print(f"[{a:>2}, {b:>2}] | {root:>14.9f} | {xa:>15} | "
              f"{delta:.3e} | {len(journal)}")

    print("\nБисекция на всём [-3, 3] без локализации:")
    root_all, j_all, s_all = bisection(f2, -3, 3, eps=1e-8)
    print(f"найден корень: {root_all:.9f}, f = {f2(root_all):.3e}, "
          f"статус: {s_all}, итераций: {len(j_all)}")

    plt.figure(figsize=(8, 4))
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.plot(xs, [f2(x) for x in xs], marker="o", label="f(x) = x^3 - 4x")
    plt.title("Задача 2: f(x) = x^3 - 4x на [-3, 3]")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()
    plt.close()


if __name__ == "__main__":
    run()
