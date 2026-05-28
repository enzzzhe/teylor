import math

# Факториал
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Коэффициенты Тейлора для каждой функции
def taylor_sin(x, n):
    """
    sin(x) = x - x^3/3! + x^5/5! - x^7/7! + ...
    """
    result = 0
    for k in range(n):
        term = ((-1) ** k) * (x ** (2 * k + 1)) / factorial(2 * k + 1)
        result += term
    return result

def taylor_cos(x, n):
    """
    cos(x) = 1 - x^2/2! + x^4/4! - x^6/6! + ...
    """
    result = 0
    for k in range(n):
        term = ((-1) ** k) * (x ** (2 * k)) / factorial(2 * k)
        result += term
    return result

def taylor_exp(x, n):
    """
    e^x = 1 + x + x^2/2! + x^3/3! + ...
    """
    result = 0
    for k in range(n):
        term = (x ** k) / factorial(k)
        result += term
    return result

def taylor_ln(x, n):
    """
    ln(1+x) = x - x^2/2 + x^3/3 - x^4/4 + ...
    Работает при -1 < x <= 1
    """
    if x <= -1:
        print("Ошибка: x должен быть больше -1 для ln(1+x)")
        return None
    result = 0
    for k in range(1, n + 1):
        term = ((-1) ** (k + 1)) * (x ** k) / k
        result += term
    return result

def taylor_arctg(x, n):
    """
    arctg(x) = x - x^3/3 + x^5/5 - x^7/7 + ...
    """
    result = 0
    for k in range(n):
        term = ((-1) ** k) * (x ** (2 * k + 1)) / (2 * k + 1)
        result += term
    return result

# Словарь всех функций
TAYLOR_FUNCTIONS = {
    "sin":   taylor_sin,
    "cos":   taylor_cos,
    "exp":   taylor_exp,
    "ln":    taylor_ln,
    "arctg": taylor_arctg
}

# Точные значения для сравнения
EXACT_FUNCTIONS = {
    "sin":   math.sin,
    "cos":   math.cos,
    "exp":   math.exp,
    "ln":    lambda x: math.log(1 + x),
    "arctg": math.atan
}
