from pyswarm import pso
import numpy as np

def rastrigin(x):
    """Función de Rastrigin para optimización. Es una función multimodal no convexa
    usada como benchmark en algoritmos de optimización como PSO.

    Args:
        x (np.ndarray): Vector de posición con n dimensiones.

    Returns:
        float: Valor de la función en el punto x. El mínimo global es 0 en x = [0, ..., 0].
    """
    A = 10
    n = len(x)
    return A * n + np.sum(x**2 - A * np.cos(2 * np.pi * x))

if __name__ == '__main__':
    dimensiones = 2
    lb = [-32] * dimensiones
    ub = [32] * dimensiones

    best_po, best_val = pso(rastrigin, lb, ub)

    print("PSO sin Itertools")
    print(f"Mejor posicion: {best_po}")
    print(f"Mejor Valor: {best_val}")
