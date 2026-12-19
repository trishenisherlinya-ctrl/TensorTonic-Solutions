import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    mean=np.mean(X, axis=0)
    Xc=[]
    N=len(X)
    for i in range(len(X)):
        Xc.append(X[i]-mean)
    Xc=np.array(Xc)   
    i=((np.matrix.transpose(Xc))@Xc)/(N-1)
    return i
    pass