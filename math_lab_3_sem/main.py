import numpy as np
import math
import time

def f1(z):
    return (1 + 1j) * (z**2) + 3

def f2(z):
    return (z.imag + 1j)**2

def curve_L(b, delta):
    Y = b * math.sinh(1)
    N = int(2*Y/delta)
    t = np.linspace(-Y, Y, N+1)
    z = np.sqrt(4 + t*t) + 1j * t
    return z

def curve_gamma(b, delta):
    L = curve_L(b, delta)
    Y = b*math.sinh(1)
    x0 = math.sqrt(4 + Y**2)
    N = int(2*Y/delta)

    point_A = x0 + 1j*Y
    point_B = x0 - 1j*Y

    AB = np.linspace(point_A, point_B, N + 1)

    return np.concatenate([L, AB])


def calc_integral(f, curve):
    s = 0
    for i in range(len(curve) - 1):
        mid = (curve[i] + curve[i + 1]) / 2
        s += f(mid) * (curve[i+1] - curve[i])
    return s

def calc_KI2(f, curve):
    s = 0
    for i in range(len(curve) - 1):
        z1 = curve[i]
        z2 = curve[i+1]
        mid = (z1 + z2) / 2

        dx = z2.real - z1.real
        dy = z2.imag - z1.imag

        P = f(mid)
        Q = 1j * f(mid)

        s += P * dx + Q * dy
    return s

def real_int_f1_l(b):
    bsinh1 = b*math.sinh(1)
    return 14j*bsinh1 - 8*bsinh1 - 4/3 * bsinh1**3 * (1 - 1j)

def real_int_f1_gamma():
    return 0

def real_int_f2_l(b):
    bsinh1 = b*math.sinh(1)
    return -2j*bsinh1 + 2j/3*bsinh1**3 -8j*math.asinh(bsinh1/2) + \
        4j*bsinh1 * math.sqrt(1 + bsinh1**2/4)

def real_int_f2_gamma(b):
    bsinh1 = b*math.sinh(1)
    return -8j*math.asinh(bsinh1/2) + 4j*bsinh1 * math.sqrt(1 + bsinh1*bsinh1/4)


def format_complex(z):
    return f"{z.real:.6f} + {z.imag:.6f}i"


def print_table(title, headers, data):
    print("\n" + title)
    print("-" * len(title))

    col_widths = []
    for col in zip(headers, *data):
        col_widths.append(max([len(str(item)) for item in col]))

    header_line = "  ".join(h.center(w) for h, w in zip(headers, col_widths))
    print(header_line)
    print("-" * len(header_line))

    for row in data:
        print("  ".join(str(r).ljust(w) for r, w in zip(row, col_widths)))
    print()

if __name__ == "__main__":
    deltas = [0.1, 0.01, 0.001]
    functions = [f1, f2]
    func_names = ["f₁(z) = (1+i)z² + 3", "f₂(z) = (Im(z) + i)²"]
    curves = [curve_L, curve_gamma]
    curve_names = ["L", "gamma"]
    headers = ["δ", "Численное значение", "Отклонение", "Время вычисления"]

    methods = [calc_integral, calc_KI2]
    method_names = ["Интеграл f(z)dz", "КИ-2 (Pdx + Qdy)"]

    b = float(input("Введите параметр b: "))

    answers = [real_int_f1_l(b), real_int_f1_gamma(),
               real_int_f2_l(b), real_int_f2_gamma(b)]

    for fi in range(len(functions)):
        for curve_ind in range(len(curves)):
            for mi in range(len(methods)):
                data = []
                for delta in deltas:
                    start = time.time()
                    curve = curves[curve_ind](b, delta)
                    val = calc_integral(functions[fi], curve)
                    t = time.time() - start
                    error = val - answers[2 * fi + curve_ind]
                    data.append([
                        delta,
                        format_complex(val),
                        format_complex(error),
                        f"{t:.6f}s"
                    ])
                print_table(
                    f"{method_names[mi]} — Функция {func_names[fi]} по {curve_names[curve_ind]}",
                    headers, data
                )