import math
import numpy as np

def he_initialization(W: list, fan_in: int) -> list:
    """
    Returns the weights mapped to the He uniform range.
    """
    # Write code here
    W=np.asarray(W)
    L=(6/fan_in)**0.5
    Wi=W*2*L-L
    pass
    return Wi