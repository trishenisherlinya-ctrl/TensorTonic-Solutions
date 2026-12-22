import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    # Write code here
    y_pred=np.array(y_pred)
    y_true=np.array(y_true)
    dif=(y_pred-y_true)**2
    dif=np.array(dif)
    mse=np.mean(dif)
    pass
    return mse