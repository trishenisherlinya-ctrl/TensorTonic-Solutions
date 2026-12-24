import numpy as np

def hinge_loss(y_true: list, y_score: list, margin: float = 1.0, reduction: str = "mean") -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    y=np.asarray(y_true)
    s=np.asarray(y_score)
    k=margin-y*s
    l=np.maximum(0,k)
    if reduction=='mean':
        z=np.mean(l)
    elif reduction=='sum':
        z=np.sum(l)
    pass
    return z