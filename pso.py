from pyswarm import pso 
import numpy as np 

def rastrigin(x): 
    A = 10  
    n = len(x)
    return A * n + np.sum(x**2 - A * np.cos(2* np.pi * x))

if __name__ == "__main__": 
    dimensions = 2 
    lb = [-32] 
    ub = [32]
    best_pso, best_val = pso(rastrigin,lb, ub) 
    print("PSO sin itertools")
    print(f"Mejor posicion {best_pso}")
    print(f"Best value: {best_val}")  