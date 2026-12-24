import numpy as np

def adamw_step(w: list, m: list, v: list, grad: list, lr: float = 0.001, beta1: float = 0.9, beta2: float = 0.999, weight_decay: float = 0.01, eps: float = 1e-8) -> dict:
    """
    Returns a dictionary with new_w, new_m, and new_v.
    """
    # Write code here
    w=np.asarray(w)
    m=np.asarray(m)
    v=np.asarray(v)
    g=np.asarray(grad)
    mt=beta1*m+(1-beta1)*g
    vt=beta2*v+(1-beta2)*g**2
    wt=w-lr*mt/(vt**0.5+eps)-lr*weight_decay*w
    z={'new_w':wt,
      'new_m':mt,
      'new_v':vt}
    pass
    return z