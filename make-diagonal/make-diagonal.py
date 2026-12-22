import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    # Write code here
    size = len(v)
    z=np.zeros((size,size))
    for i in range(len(v)):
        z[i,i]=v[i]    
    pass
    return z
