import numpy as np
from collections import defaultdict

seq      = ["F","N","F","T","N","F","N","E","T","N","F","F","N","T"]  # observed sequence
seq_next = ["N","F","T","N","F","N","E","T","N","F","F","N","T","N"]  # seq shifted one step ahead
states   = ["N","F","T","E"]

# 1 — build transition matrix P from observed sequence
def estimate_P(seq, seq_next, states):
    counts = defaultdict(lambda: defaultdict(int))
    for from_s, to_s in zip(seq, seq_next):
        counts[from_s][to_s] += 1

    n = len(states)
    P = np.zeros((n, n))
    for i, from_s in enumerate(states):
        total = sum(counts[from_s].values())
        for j, to_s in enumerate(states):
            P[i, j] = counts[from_s][to_s] / total if total else 0
    return P

# 2 — probability distribution after n steps starting from state idx0
def predict(P, idx0, n, states):
    start = np.zeros(len(states))
    start[idx0] = 1                          # one-hot for initial state
    dist = start @ np.linalg.matrix_power(P, n)
    return dict(zip(states, dist.round(4)))

# 3 — stationary distribution π  (solve π·P = π, Σπ = 1)
def stationary(P):
    n = len(P)
    A = np.vstack([P.T - np.eye(n), np.ones(n)])
    b = np.append(np.zeros(n), 1)
    pi, *_ = np.linalg.lstsq(A, b, rcond=None)
    return dict(zip(states, pi.round(4)))

if __name__ == "__main__":
    P = estimate_P(seq, seq_next, states)
    print("Matrix P:\n", np.round(P, 3))
    print("Pred t+5 from T:", predict(P, idx0=2, n=5, states=states))  # idx 2 = "T"
    print("Stationary dist:", stationary(P))
