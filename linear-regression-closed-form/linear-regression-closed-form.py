import numpy as np

def linear_regression_closed_form(X: list, y: list) -> list:
    """
    Returns the optimal weight vector as a list.
    """
    # Write code here
    X=np.asarray(X)
    y=np.asarray(y)
    xt=np.matrix.transpose(X)
    w=np.linalg.inv(xt@X)@xt@y
    w=list(w)
    pass
    return w