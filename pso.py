from pyswarm import pso
import numpy as np


# EXERCISE 1: f(x, y) = x^2 + y^2
def objective(x: np.ndarray) -> np.float64:
    """Computes the simple quadratic function f(x, y) = x^2 + y^2.

    Args:
        x (np.ndarray): Array of two variables [x, y].

    Returns:
        np.float64: Value of the objective function at x.
    """
    return x[0]**2 + x[1]**2


# EXERCISE 2: Rastrigin function
def rastrigin(x: np.ndarray) -> float:
    """Computes the Rastrigin function, a non-convex multimodal benchmark.

    Args:
        x (np.ndarray): Array of n variables.

    Returns:
        float: Value of the Rastrigin function at x.
    """
    A = 10
    return A * len(x) + sum(xi**2 - A * np.cos(2 * np.pi * xi) for xi in x)


# EXERCISE 3: Ackley function
def ackley(x: np.ndarray) -> float:
    """Computes the Ackley function, a multimodal benchmark with many local minima.

    Args:
        x (np.ndarray): Array of n variables.

    Returns:
        float: Value of the Ackley function at x.
    """
    a = 20
    b = 0.2
    c = 2 * np.pi
    d = len(x)

    t1 = -a * np.exp(-b * np.sqrt(np.sum(x**2) / d))
    t2 = -np.exp(np.sum(np.cos(c * x)) / d)
    return t1 + t2 + a + np.e


if __name__ == "__main__":
    # EX1:
    xopt, fopt = pso(objective, lb=[-10, -10], ub=[10, 10])  # Fixed lb
    print(f"Ex1 -> x={xopt}, f={fopt:.4f}")

    # EX2:
    xopt, fopt = pso(rastrigin, lb=[-5.12, -5.12], ub=[5.12, 5.12])
    print(f"Ex2 -> x={xopt}, f={fopt:.4f}")

    # EX3:
    xopt, fopt = pso(ackley, lb=[-5, -5, -5], ub=[5, 5, 5])
    print(f"Ex3 -> x={xopt}, f={fopt:.4f}")