import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    row = len(A)
    col = len(A[0])
    i = row if row>=col else col
    j = col if row>=col else row
    print("i: ",i)
    print("j: ", j )
    
    B = [[0 for _ in range(row)] for _ in range(col)]
    print(B)
    
    for trow in range(col):
        for tcol in range(row):
            B[trow][tcol]=A[tcol][trow]
    return B 
    pass
