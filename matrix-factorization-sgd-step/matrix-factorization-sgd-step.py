import numpy as np

def matrix_factorization_sgd_step(U: list, V: list, r: float, lr: float, reg: float) -> list:
    U = np.array(U, dtype = float)
    V = np.array(V, dtype = float)
    n = U.shape[0]
    prod = np.dot(U, V)
    e = r - prod
    mat = np.zeros((2, n))
    for j in range(n):
        mat[0][j] = U[j] + lr * (e * V[j] - reg * U[j])
        mat[1][j] = V[j] + lr * (e * U[j] - reg * V[j])
    return mat.tolist()