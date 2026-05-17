import numpy as np 
from collections import defaultdict 

st   = ["F", "N", "F", "T", "N", "F", "N", "E", "T", "N", "F", "F", "N", "T"]
st1 = ["N", "F", "T", "N", "F", "N", "E", "T", "N", "F", "F", "N", "T", "N"]
states = ["N", "F", "T", "E"]

def estimate_P(st,st1, states): 
    """Estimates the transition probability matrix P from the given sequences.

    Args:
        st (_type_): The sequence of current states.
        st1 (_type_): The sequence of next states.
        states (_type_): The list of all possible states.

    Returns:
        _type_: The estimated transition probability matrix P.
    """
    n = len(states)
    cnt = defaultdict(lambda: defaultdict(int))
    for s, s_next in zip(st,st1): 
        cnt[s][s_next] += 1 
    P = np.zeros((n,n))
    for i, si in enumerate(states): 
        total = sum(cnt[si].values())
        for j, sj in enumerate(states):
            P[i,j] = cnt[si][sj] / total if total > 0 else 0 
    return P 

def prediction_n_steps(P, idx0, n, states): 
    """Predicts the probability of each state after n steps.

    Args:
        P (_type_): The transition probability matrix.
        idx0 (_type_): The index of the initial state.
        n (_type_): The number of steps to predict.
        states (_type_): The list of all possible states.

    Returns:
        _type_: A dictionary mapping each state to its probability after n steps.
    """
    v0 = np.zeros(len(states))
    v0[idx0]= 1 
    vn = v0 @ np.linalg.matrix_power(P,n)
    return dict(zip(states,vn.round(4)))

def dist_stationary(P):
    """Estimates the stationary distribution of the Markov chain.

    Args:
        P (_type_): The transition probability matrix.

    Returns:
        _type_: A dictionary mapping each state to its stationary probability.
    """
    n = P.shape[0]
    A = np.vstack([P.T -np.eye(n),np.ones(n)])
    b = np.append(np.zeros(n),1)
    pi, *_ = np.linalg.lstsq(A,b, rcond = None)
    return dict(zip(states, pi.round(4)))

if __name__ == "__main__": 
    P = estimate_P(st,st1, states)
    print("Matrix P: "); print(np.round(P,3))
    print("Pred t + 5 desde T: ", prediction_n_steps(P, 2, 5, states))
    #The 2 corresponds to the index of state "T" in the states list
    #The 5 corresponds to the number of steps we want to predict
    print("Stationary distance: " + str(dist_stationary(P)))