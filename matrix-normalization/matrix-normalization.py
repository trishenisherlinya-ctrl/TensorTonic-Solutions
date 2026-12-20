import numpy as np

import numpy as np
def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    p1 = np.array(matrix,dtype=np.float64)
    print(p1)
    if norm_type==('l2'or 'null'):
           ord1=None
    elif norm_type=='l1':
         ord1=1
    else:
          ord1=np.inf
    if axis==0:
        a=0
    elif axis==1:
        a=1
    else:
        a=None
    x=np.linalg.norm(p1, ord=ord1, axis=a)
    print(x)  
    if axis==(0):
          x = x[np.newaxis, :]   
    elif axis==(1):
          x = x[:, np.newaxis]   
    elif axis==('None' or 'null'):
        pass
    x = np.where(x == 0, 1, x) 
    h = p1/x
    print(h)
    # Write code here
    pass
    return h