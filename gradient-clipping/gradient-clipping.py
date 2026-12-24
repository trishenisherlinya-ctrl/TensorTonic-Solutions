import numpy as np

def clip_gradients(g: list, max_norm: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as g.
    """
    # Write code here
    g=np.asarray(g)
    g2=np.linalg.norm(g)
    if g2<=max_norm:
        z=g
    else:
        z=g*max_norm/g2
    pass
    return z