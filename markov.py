import numpy as np 
from collections import defaultdict

st  = ['A','B','C','A','B','C','D','D','A','B','A','D','D','C']  # estado t
st1 = ['B','C','A','D','D','A','D','C','A','C','C','C','D','B']  # estado t+1

estados = ["A", "B", "C", "D"]

def estimar_P(st, st1, estados): 
    """ Estima la matriz de transición P a partir de las secuencias de estados st y st1.

    Args:
        st (_type_):secuencia de estados en el tiempo t
        st1 (_type_):secuencia de estados en el tiempo t+1
        estados (_type_): lista de todos los estados posibles

    Returns:
        _type_: matriz de transición P

    """
    n = len(estados)

    cnt = defaultdict(lambda: defaultdict(int))
    for s, s_next in zip(st, st1): 
        cnt[s][s_next] += 1 

    P = np.zeros((n,n))
    for i, si in enumerate(estados): 
        total = sum(cnt[si].values())
        for j,sj in enumerate(estados): 
            P[i,j] = cnt[si][sj]/ total if total > 0 else 0 
    return P

def prediccion_n_pasos(P, idx0, n, estados): 
    """ Estima la distribución de probabilidad después de n pasos, dado un estado inicial.

    Args:
        P (_type_): matriz de transición
        idx0 (_type_): índice del estado inicial
        n (_type_): número de pasos
        estados (_type_):lista de todos los estados posibles

    Returns:
        _type_: distribución de probabilidad después de n pasos
    """
    v0 = np.zeros(len(estados))
    v0[idx0] = 1 
    vn = v0 @ np.linalg.matrix_power(P,n)
    return dict(zip(estados, vn.round(4))) 

def dist_estacionario(P): 
    """ Estima la distribución estacionaria de un proceso de Markov.

    Args:
        P (_type_): matriz de transición

    Returns:
        _type_: distribución estacionaria
    """
    n = P.shape[0]
    A = np.vstack([P.T -np.eye(n), np.ones(n)])
    b = np.append(np.zeros(n), 1)

    pi, *_ = np.linalg.lstsq(A, b, rcond=None)
    return dict(zip(estados, pi.round(4)))

if __name__ == "__main__": 
    P = estimar_P(st, st1, estados)
    print("Matriz P: "); print(np.round(P,3))
    print("Pred t + 4 desde A: ", prediccion_n_pasos(P, 0, 4, estados))
    print("Dist estacionaria: ", dist_estacionario(P))

