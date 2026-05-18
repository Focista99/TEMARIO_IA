from pyswarm import pso
import numpy as np
import itertools

pso_config = {
    'swarmsize': [50, 100, 200, 500],
    'phip': [0.5, 0.7, 1.1, 1.5],
    'phig': [0.5, 0.7, 1.1, 1.5],
    'omega': [0.3, 0.5, 0.7, 0.8]
}

def rastrigin(x):
    A = 10
    n = len(x)
    return A * n + np.sum(x**2 - A * np.cos(2 * np.pi * x))

if __name__ == '__main__':

    # --------- SIN ITERTOOLS -----------------
    dimensiones = 2 # o las que quieras/sean
    lb = [-32] * dimensiones
    ub = [32] * dimensiones

    best_po, best_val = pso(rastrigin, lb, ub)

    print("PSO sin Itertools")
    print(f"Mejor posicion: {best_po}")
    print(f"Mejor Valor: {best_val}")

    # ------------ CON ITERTOOLS ---------------

    dimensiones = 2 # o las que quieras/sean
    lb = [-32] * dimensiones
    ub = [32] * dimensiones

    max_iters = 5 # suficientes para tener un comparable

    best_v = 1e100
    best_p = []
    best_comb = {}

    for s, pp, pg, o in itertools.product(pso_config['swarmsize'], pso_config['phip'], pso_config['phig'], pso_config['omega']):
        best_v_local = 1e100
        best_p_local = []
        results = []

        for _ in range(max_iters):
            best_pos, best_value = pso(rastrigin, lb, ub, swarmsize=s, phig=pg, phip=pp, omega=o)
            results.append(best_value)

            if best_value < best_v_local:
                best_v_local = best_value
                best_p_local = best_pos
        
        avg = np.mean(results)

        if avg < best_v:
            best_v = avg
            best_p = best_p_local
            best_comb = {'swarmsize':s, 'phip': pp, 'phig': pg, 'omega': o}
    
    print("PSO con Itertools")
    print(f"Mejor posicion: {best_p}")
    print(f"Mejor Valor: {best_v}")
    print(f"Mejor combinacion: {best_comb}")