import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    mean=np.mean(X, axis=0)
    Xc=[]
    N=len(X)
    for i in range(len(X)):
        Xc.append(X[i]-mean)
    Xc=np.array(Xc)   
    i=((np.matrix.transpose(Xc))@Xc)/(N-1)
    std = np.sqrt(np.diag(i))     
    co=i/ np.outer(std, std)
    pass
    return co