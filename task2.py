import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi


def f(x):
    return x ** 2


a = 0  # lower bound
b = 2  # upper bound


def monte_carlo_integral(f, a, b, n=100_000):
    # Generate n random x points in [a, b]
    x_random = np.random.uniform(a, b, n)
    # Estimate integral as (b - a) * mean(f(x))
    return (b - a) * np.mean(f(x_random))


def plot(f, a, b):
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, "r", linewidth=2)

    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color="gray", alpha=0.3)

    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.axvline(x=a, color="gray", linestyle="--")
    ax.axvline(x=b, color="gray", linestyle="--")
    ax.set_title(f"Integral of f(x) = x² from {a} to {b}")
    plt.grid()
    plt.show()


if __name__ == "__main__":
    np.random.seed(42)

    mc_result = monte_carlo_integral(f, a, b)
    quad_result, quad_error = spi.quad(f, a, b)
    analytical = (b ** 3 - a ** 3) / 3  # antiderivative of x^2 is x^3/3

    print(f"Monte Carlo result : {mc_result:.6f}")
    print(f"SciPy quad result  : {quad_result:.6f}  (error: {quad_error:.2e})")
    print(f"Analytical result  : {analytical:.6f}")
    print(f"MC vs analytical   : {abs(mc_result - analytical):.6f} difference")

    plot(f, a, b)
