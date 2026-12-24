"""Конечные разности: правая, левая и центральная схемы дифференцирования."""
import numpy as np


def forward_diff(y, h):
    """Правая разность: (y[i+1] - y[i]) / h."""
    res = np.full_like(y, np.nan)
    res[:-1] = (y[1:] - y[:-1]) / h
    return res


def backward_diff(y, h):
    """Левая разность: (y[i] - y[i-1]) / h."""
    res = np.full_like(y, np.nan)
    res[1:] = (y[1:] - y[:-1]) / h
    return res


def central_diff(y, h):
    """Центральная разность: (y[i+1] - y[i-1]) / (2h)."""
    res = np.full_like(y, np.nan)
    res[1:-1] = (y[2:] - y[:-2]) / (2 * h)
    return res
