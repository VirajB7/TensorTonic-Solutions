import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.asarray(A)
    n,m = A.shape
    T = np.zeros((m,n), dtype= A.dtype) #Koi bhi datatype ka ho sakta
    for i in range(n):
        for j in range(m):
            T[j][i] = A[i][j]

    return T
    pass
