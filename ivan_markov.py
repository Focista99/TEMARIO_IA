import numpy as np
from collections import defaultdict

st  = ["F","N","F","T","N","F","N","E","T","N","F","F","N","T"]  # current states
st1 = ["N","F","T","N","F","N","E","T","N","F","F","N","T","N"]  # next states (st shifted by 1)
states = ["N","F","T","E"]

# 1 - ESTIMATE TRANSITION MATRIX P: 
def estimate_P(st, st1, states):
    n = len(states)
    counts = defaultdict(lambda: defaultdict(int))# counts[s][s_next]
    for s, s_next in zip(st, st1):# count transitions
        counts[s][s_next] += 1
    P = np.zeros((n, n))
    for i, s_row in enumerate(states):# row = from-state
        total = sum(counts[s_row].values())
        for j, s_col in enumerate(states):# col = to-state
            P[i,j] = counts[s_row][s_col] / total if total > 0 else 0
    return P

# 2 — predict state distribution after n steps
def prediction_n_steps(P, idx0, n, states):
    v0 = np.zeros(len(states))
    v0[idx0] = 1 # one-hot initial state
    vn = v0 @ np.linalg.matrix_power(P, n)# v0 · P^n
    return dict(zip(states, vn.round(4)))

# 3 — stationary distribution π
def dist_stationary(P):
    n = P.shape[0]
    A = np.vstack([P.T - np.eye(n),# (P^T - I) rows: π·P = π
                np.ones(n)])# normalization row: Σπ = 1
    b = np.append(np.zeros(n), 1)# right-hand side
    pi, *_ = np.linalg.lstsq(A, b, rcond=None)
    return dict(zip(states, pi.round(4)))

# 4 - main — 3-step narrative
if __name__ == "__main__":
    P = estimate_P(st, st1, states) # step 1: build P
    print("Matrix P:\n", np.round(P, 3))
    print("Pred t+5 from T:", prediction_n_steps(P, 2, 5, states))  # idx 2 = "T"
    print("Stationary dist:", dist_stationary(P))      # step 3: π