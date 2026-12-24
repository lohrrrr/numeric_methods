"""Замер времени выполнения функции (лучшая из нескольких попыток)."""
import time


def measure(fn, x, repeat=3):
    """Возвращает (результат, лучшее время в секундах)."""
    best = float("inf")
    result = None

    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()

        if t1 - t0 < best:
            best = t1 - t0

    return result, best
