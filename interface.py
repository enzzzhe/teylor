from taylor import TAYLOR_FUNCTIONS, EXACT_FUNCTIONS
from error import show_error_table, calculate_error, calculate_relative_error
from visualizer import (plot_taylor_approximation,
                        plot_error_graph,
                        animate_taylor,
                        plot_all_functions)


def choose_function():
    """
    Меню выбора функции
    """
    functions = list(TAYLOR_FUNCTIONS.keys())
    formulas  = {
        "sin":   "sin(x)   = x - x³/3! + x⁵/5! - ...",
        "cos":   "cos(x)   = 1 - x²/2! + x⁴/4! - ...",
        "exp":   "e^x      = 1 + x + x²/2! + x³/3! + ...",
        "ln":    "ln(1+x)  = x - x²/2 + x³/3 - ...",
        "arctg": "arctg(x) = x - x³/3 + x⁵/5 - ..."
    }

    print("\n  Доступные функции:")
    print("  " + "-" * 42)
    for i, name in enumerate(functions, 1):
        print(f"  {i}. {formulas[name]}")
    print("  " + "-" * 42)

    while True:
        try:
            choice = int(input("\n  Выберите функцию (1-5): "))
            if 1 <= choice <= len(functions):
                return functions[choice - 1]
            print("Введите число от 1 до 5")
        except ValueError:
            print("Введите целое число")

def choose_n():
    """
    Выбор количества членов ряда
    """
    while True:
        try:
            n = int(input("Введите количество членов ряда (1-20): "))
            if 1 <= n <= 20:
                return n
            print("Введите число от 1 до 20")
        except ValueError:
            print("Введите целое число")

def choose_x():
    """
    Ввод точки x
    """
    while True:
        try:
            x = float(input("Введите точку x: "))
            return x
        except ValueError:
            print("Введите число (например: 1.5 или 3.14)")

def calculate_point():
    """
    Вычисление значения в точке
    """
    print("\n" + "="*48)
    print("  ВЫЧИСЛЕНИЕ ЗНАЧЕНИЯ В ТОЧКЕ")
    print("="*48)

    func_name = choose_function()
    x = choose_x()
    n = choose_n()

    taylor_func = TAYLOR_FUNCTIONS[func_name]
    exact_func  = EXACT_FUNCTIONS[func_name]

    result = taylor_func(x, n)
    exact  = exact_func(x)
    error  = calculate_error(func_name, x, n)
    rel    = calculate_relative_error(func_name, x, n)

    print(f"\n  {'='*40}")
    print(f"Функция:            {func_name}(x)")
    print(f"Точка:              x = {x}")
    print(f"Членов ряда:        n = {n}")
    print(f"{'─'*40}")
    print(f"Приближение:        {result:.10f}")
    print(f"Точное значение:    {exact:.10f}")
    print(f"Абс. погрешность:   {error:.2e}")
    if rel is not None:
        print(f"Отн. погрешность:   {rel:.6f}%")
    print(f"  {'='*40}")

def main_menu():
    """
    Главное меню программы
    """

    while True:
        print("\n  ГЛАВНОЕ МЕНЮ")
        print("  " + "-"*35)
        print("1. Вычислить значение в точке")
        print("2. Таблица погрешностей")
        print("3. График приближений")
        print("4. График погрешности")
        print("5. Анимация ряда Тейлора")
        print("6. Все функции на одном графике")
        print("  " + "-"*35)

        choice = input("  Ваш выбор: ").strip()

        if choice == "1":
            calculate_point()

        elif choice == "2":
            print("\n" + "="*48)
            print("  ТАБЛИЦА ПОГРЕШНОСТЕЙ")
            print("="*48)
            func_name = choose_function()
            x         = choose_x()
            show_error_table(func_name, x, max_n=12)

        elif choice == "3":
            print("\n" + "="*48)
            print("  ГРАФИК ПРИБЛИЖЕНИЙ")
            print("="*48)
            func_name = choose_function()
            n         = choose_n()
            plot_taylor_approximation(func_name, max_n=n)

        elif choice == "4":
            print("\n" + "="*48)
            print("  ГРАФИК ПОГРЕШНОСТИ")
            print("="*48)
            func_name = choose_function()
            x         = choose_x()
            plot_error_graph(func_name, x, max_n=15)

        elif choice == "5":
            print("\n" + "="*48)
            print("  АНИМАЦИЯ РЯДА ТЕЙЛОРА")
            print("="*48)
            func_name = choose_function()
            n         = choose_n()
            animate_taylor(func_name, max_n=n)

        elif choice == "6":
            print("\n" + "="*48)
            print("  ВСЕ ФУНКЦИИ")
            print("="*48)
            n = choose_n()
            plot_all_functions(n=n)

        elif choice == "0":
            print("\n  До свидания! 👋\n")
            break

        else:
            print("Неверный выбор, попробуйте снова")
