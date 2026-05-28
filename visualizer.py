import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from taylor import TAYLOR_FUNCTIONS, EXACT_FUNCTIONS

# Диапазоны x для каждой функции
X_RANGES = {
    "sin":   (-2 * np.pi, 2 * np.pi),
    "cos":   (-2 * np.pi, 2 * np.pi),
    "exp":   (-3, 3),
    "ln":    (-0.99, 1),
    "arctg": (-3, 3)
}

# Диапазоны y для каждой функции
Y_RANGES = {
    "sin":   (-2, 2),
    "cos":   (-2, 2),
    "exp":   (-1, 10),
    "ln":    (-3, 1),
    "arctg": (-2, 2)
}

def plot_taylor_approximation(func_name, max_n=5):
    """
    Строит график точной функции и нескольких приближений Тейлора
    """
    x_min, x_max = X_RANGES[func_name]
    y_min, y_max = Y_RANGES[func_name]

    x_vals = np.linspace(x_min, x_max, 500)

    # Точные значения
    exact_func   = EXACT_FUNCTIONS[func_name]
    exact_values = [exact_func(x) for x in x_vals]

    # Цвета для разных приближений
    colors = ['blue', 'green', 'orange', 'purple', 'red', 'brown']

    plt.figure(figsize=(12, 7))

    # График точной функции
    plt.plot(x_vals, exact_values,
             'k-', linewidth=3,
             label=f'Точная функция: {func_name}(x)',
             zorder=5)

    # Графики приближений
    taylor_func = TAYLOR_FUNCTIONS[func_name]
    for n in range(1, max_n + 1):
        approx_values = []
        for x in x_vals:
            val = taylor_func(x, n)
            # Ограничиваем значения чтобы график был читаемым
            if val is not None and abs(val) < 100:
                approx_values.append(val)
            else:
                approx_values.append(np.nan)

        plt.plot(x_vals, approx_values,
                 color=colors[(n - 1) % len(colors)],
                 linewidth=1.5,
                 linestyle='--',
                 label=f'n = {n} членов',
                 alpha=0.8)

    plt.ylim(y_min, y_max)
    plt.axhline(y=0, color='black', linewidth=0.5)
    plt.axvline(x=0, color='black', linewidth=0.5)
    plt.grid(True, alpha=0.3)
    plt.title(f'Ряд Тейлора для {func_name}(x)', fontsize=16)
    plt.xlabel('x', fontsize=13)
    plt.ylabel('y', fontsize=13)
    plt.legend(loc='upper right', fontsize=10)
    plt.tight_layout()
    plt.show()

def plot_error_graph(func_name, x_point, max_n=15):
    """
    Строит график зависимости погрешности от числа членов n
    """
    from error import calculate_error

    n_values    = list(range(1, max_n + 1))
    error_values = []

    for n in n_values:
        err = calculate_error(func_name, x_point, n)
        if err is not None and err > 0:
            error_values.append(err)
        else:
            error_values.append(None)

    plt.figure(figsize=(10, 6))

    valid_n      = [n for n, e in zip(n_values, error_values) if e is not None]
    valid_errors = [e for e in error_values if e is not None]

    plt.semilogy(valid_n, valid_errors,
                 'ro-', linewidth=2,
                 markersize=8,
                 label='Абсолютная погрешность')

    plt.grid(True, alpha=0.3)
    plt.title(f'Погрешность ряда Тейлора для {func_name}(x)\nпри x = {x_point}',
              fontsize=14)
    plt.xlabel('Количество членов ряда (n)', fontsize=12)
    plt.ylabel('Погрешность (лог. шкала)', fontsize=12)
    plt.legend(fontsize=11)
    plt.xticks(n_values)
    plt.tight_layout()
    plt.show()

def animate_taylor(func_name, max_n=10):
    """
    Анимация — показывает как приближение улучшается с ростом n
    """
    x_min, x_max = X_RANGES[func_name]
    y_min, y_max = Y_RANGES[func_name]

    x_vals = np.linspace(x_min, x_max, 500)

    exact_func   = EXACT_FUNCTIONS[func_name]
    exact_values = [exact_func(x) for x in x_vals]

    fig, ax = plt.subplots(figsize=(12, 7))

    # Точная функция
    ax.plot(x_vals, exact_values,
            'k-', linewidth=3,
            label='Точная функция',
            zorder=5)

    ax.set_ylim(y_min, y_max)
    ax.axhline(y=0, color='black', linewidth=0.5)
    ax.axvline(x=0, color='black', linewidth=0.5)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel('x', fontsize=13)
    ax.set_ylabel('y', fontsize=13)

    # Линия приближения
    approx_line, = ax.plot([], [], 'r--',
                           linewidth=2,
                           label='Приближение Тейлора')
    title = ax.set_title('', fontsize=16)
    ax.legend(fontsize=11)

    taylor_func = TAYLOR_FUNCTIONS[func_name]

    def update(frame):
        n = frame + 1
        approx_values = []
        for x in x_vals:
            val = taylor_func(x, n)
            if val is not None and abs(val) < 100:
                approx_values.append(val)
            else:
                approx_values.append(np.nan)

        approx_line.set_data(x_vals, approx_values)
        title.set_text(f'Ряд Тейлора для {func_name}(x) — n = {n} членов')
        return approx_line, title

    ani = animation.FuncAnimation(
        fig, update,
        frames=max_n,
        interval=800,
        blit=False,
        repeat=True
    )

    plt.tight_layout()
    plt.show()
    return ani

def plot_all_functions(n=5):
    """
    Строит все функции с их приближениями на одном полотне
    """
    functions = ["sin", "cos", "exp", "arctg"]

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f'Ряды Тейлора (n = {n} членов)', fontsize=16)

    axes_flat = axes.flatten()
    colors    = ['blue', 'red']

    for idx, func_name in enumerate(functions):
        ax = axes_flat[idx]

        x_min, x_max = X_RANGES[func_name]
        y_min, y_max = Y_RANGES[func_name]
        x_vals       = np.linspace(x_min, x_max, 500)

        # Точная функция
        exact_func   = EXACT_FUNCTIONS[func_name]
        exact_values = [exact_func(x) for x in x_vals]
        ax.plot(x_vals, exact_values, 'k-',
                linewidth=2.5, label='Точная', zorder=5)

        # Приближение
        taylor_func   = TAYLOR_FUNCTIONS[func_name]
        approx_values = []
        for x in x_vals:
            val = taylor_func(x, n)
            if val is not None and abs(val) < 100:
                approx_values.append(val)
            else:
                approx_values.append(np.nan)

        ax.plot(x_vals, approx_values, 'r--',
                linewidth=2, label=f'Тейлор n={n}')

        ax.set_ylim(y_min, y_max)
        ax.axhline(y=0, color='black', linewidth=0.5)
        ax.axvline(x=0, color='black', linewidth=0.5)
        ax.grid(True, alpha=0.3)
        ax.set_title(func_name, fontsize=13)
        ax.legend(fontsize=9)

    plt.tight_layout()
    plt.show()
