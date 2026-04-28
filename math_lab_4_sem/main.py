import time
import pandas as pd

# Функция F
def F(x):
    if x <= 1:
        return x
    if x <= 2:
        return x**2
    return 4.0

# Мера Лебега для промежутка
def m_lebesgue(a, b):
    return b - a

# Мера Лебега-Стилтьеса для промежутка
def m_lebesgue_stieltjes(a, b):
    return F(b) - F(a)

# Функция для вычисления интеграла от простой функции
# C - список Ck - значение функции на Ak
# A - список Ak - допустимое разбиение
# measure - функция для вычисления меры
def calc_int(C, A, measure):
    res = 0.0
    for k in range(len(C)):
        res += C[k] * measure(A[k][0], A[k][1])
    return res

# Функция fn
# Возвращаем допустимое разбиение и значения функции на Ak
def fn(n):
    C = []
    A = []

    amount = 2 ** n
    # [0, 1)
    h = 1.0 / amount
    for k in range(amount):
        a = k * h
        b = (k + 1) * h
        A.append((a, b))
        C.append(a**3)

    # [1, 2.5]
    h *= 1.5
    for k in range(amount):
        a = 1 + k * h
        b = 1 + (k + 1) * h
        A.append((a, b))
        C.append(2 * a**2)

    # на (2.5, 4] fn = 1
    A.append((2.5, 4.0))
    C.append(1.0)
    return C, A


if __name__ == "__main__":
    ans_lebesgue = 23 / 2
    ans_lebesgue_stieltjes = 61 / 4

    rows = []
    for n in range(1, 21):
        start = time.time()

        C, A = fn(n)
        int_lebesgue = calc_int(C, A, m_lebesgue)
        int_lebesgue_stieltjes = calc_int(C, A, m_lebesgue_stieltjes)

        end = time.time()

        rows.append({
        "n": n,
        "int_lebesgue": int_lebesgue,
        "error_lebesgue": abs(int_lebesgue - ans_lebesgue),
        "int_lebesgue_stieltjes": int_lebesgue_stieltjes,
        "error_lebesgue_stieltjes": abs(int_lebesgue_stieltjes - ans_lebesgue_stieltjes),
        "time_sec": end - start
    })
    df = pd.DataFrame(rows)

    print(df.to_string(index=False))