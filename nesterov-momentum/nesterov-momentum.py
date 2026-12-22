import numpy as np

def nesterov_momentum_step(w: list, v: list, grad: list, lr: float = 0.01, momentum: float = 0.9) -> dict:
    """
    Returns a dictionary with new_w and new_v.
    """
    # Write code here
    l=[]
    h=[]
    for i in range(len(w)):
     vn=(v[i])
     wn=w[i]
     print(type(vn))
     vn=momentum*vn+lr*grad[i]
     wn=wn-vn
     v.append(vn)
     w.append(wn)
     h.append(vn)
     l.append(wn)
     dict={'new_v':np.array(h),
         'new_w':np.array(l)}
    pass
    return dict