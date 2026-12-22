import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    sum=[]
    A=np.array(A)
    for i in range(len(A)):
        sum.append(A[i,i])
    s=np.sum(sum)
    pass
    return s