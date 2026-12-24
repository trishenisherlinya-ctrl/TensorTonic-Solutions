import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    # Write code here
    X=np.asarray(X)
    y=np.asarray(y)
    n=(np.shape(X))
    I=np.identity(n[1])
    Xt=np.matrix.transpose(X)
    w=np.linalg.inv(Xt@X+lam*I)@Xt@y
    pass
    return  w