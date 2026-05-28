import math
from taylor import TAYLOR_FUNCTIONS, EXACT_FUNCTIONS, factorial

def calculate_error(func_name, x, n):
    """
    Считает абсолютную погрешность
    |точное значение - приближение Тейлора|
    """
    taylor_func = TAYLOR_FUNCTIONS[func_name]
    exact_func  = EXACT_FUNCTIONS[func_name]

    taylor_value = taylor_func(x, n)
    exact_value  = exact_func(x)

    if taylor_value is None:
        return None

    error = abs(exact_value - taylor_value)
    return error

def calculate_relative_error(func_name, x, n):
    """
    Считает относительную погрешность в процентах
    """
    exact_func   = EXACT_FUNCTIONS[func_name]
    exact_value  = exact_func(x)

    if exact_value == 0:
        return None

    error = calculate_error(func_name, x, n)
    relative = (error / abs(exact_value)) * 100
    return relative

def remainder_term(func_name, x, n):
    """
    Остаточный член ряда Тейлора (оценка сверху)
    R_n <= |x|^(n+1) / (n+1)!
    """
    remainder = (abs(x) ** (n + 1)) / factorial(n + 1)
    return remainder

def show_error_table(func_name, x, max_n=10):
    """
    Выводит таблицу погрешностей для разных n
    """
    print(f"\n{'='*55}")
    print(f"  Погрешность для {func_name}(x) при x = {x}")
    print(f"{'='*55}")
    print(f"  {'n':>4} | {'Приближение':>15} | {'Погрешность':>15}")
    print(f"  {'-'*4}-+-{'-'*15}-+-{'-'*15}")

    for n in range(1, max_n + 1):
        taylor_func = TAYLOR_FUNCTIONS[func_name]
        value = taylor_func(x, n)
        error = calculate_error(func_name, x, n)

        if value is not None:
            print(f"  {n:>4} | {value:>15.8f} | {error:>15.10f}")

    exact = EXACT_FUNCTIONS[func_name](x)
    print(f"{'='*55}")
    print(f"  Точное значение: {exact:.10f}")
    print(f"{'='*55}")
