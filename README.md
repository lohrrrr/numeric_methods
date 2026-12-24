# Репозиторий по численным методам

Практические работы и домашние задания по курсу численных методов. Практики находятся в каталоге `practic/`, домашние задания — в `homeworks/`, дополнительные материалы и зачет — в `final/`.

## Структура

- `practic/` — практические работы с исполняемыми Python-файлами и вспомогательной библиотекой `practic/lib/`.
- `homeworks/` — домашние задания, отчёты и построенные графики.
- `final/` — итоговые материалы.
- `practic/_bootstrap.py` — настройка окружения и подключение проекта.

## Практики

| Практика | Файл |
|---|---|
| Конечные разности | [practic/finite_differences/run.py](practic/finite_differences/run.py) |
| Метод Гаусса | [practic/gauss_elimination/run.py](practic/gauss_elimination/run.py) |
| Метод Якоби | [practic/jacobi_iterative/run.py](practic/jacobi_iterative/run.py) |
| Линейная интерполяция и интерполяционный многочлен Лагранжа | [practic/lagrange_linear/run.py](practic/lagrange_linear/run.py) |
| Метод наименьших квадратов | [practic/least_squares/run.py](practic/least_squares/run.py) |
| Метод Ньютона и метод секущих | [practic/newton_secant/run.py](practic/newton_secant/run.py) |
| Сравнение циклов с NumPy | [practic/numpy_bench/run.py](practic/numpy_bench/run.py) |
| Прямоугольники и трапеции | [practic/trapezoid_rules/run.py](practic/trapezoid_rules/run.py) |

## Домашние задания

| Домашнее задание | Файл |
|---|---|
| Метод бисекции | [homeworks/hw_bisection/main.py](homeworks/hw_bisection/main.py) |

## Дерево файлов

```text
numeric_methods/
├── README.md
├── final/
│   └── chisel_method.pdf
├── homeworks/
│   └── hw_bisection/
│       ├── README.md
│       ├── bisection/
│       │   ├── __init__.py
│       │   ├── report.py
│       │   └── solver.py
│       ├── figures/
│       │   └── task2.png
│       ├── main.py
│       ├── task1.py
│       └── task2.py
└── practic/
    ├── _bootstrap.py
    ├── finite_differences/
    │   └── run.py
    ├── gauss_elimination/
    │   ├── README.md
    │   └── run.py
    ├── jacobi_iterative/
    │   ├── plot_residuals.png
    │   └── run.py
    ├── lagrange_linear/
    │   ├── plot_interpolation.png
    │   └── run.py
    ├── least_squares/
    │   └── run.py
    ├── lib/
    │   ├── __init__.py
    │   ├── approximation.py
    │   ├── bench.py
    │   ├── differences.py
    │   ├── gauss.py
    │   ├── interpolation.py
    │   ├── jacobi.py
    │   ├── quadrature.py
    │   └── rootfinding.py
    ├── newton_secant/
    │   ├── plot_function.png
    │   └── run.py
    ├── numpy_bench/
    │   └── run.py
    └── trapezoid_rules/
        ├── run.py
        └── theory.html
```
