import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    if type(x)==list:
        x=np.array(x)
        X=[]
        for i in range(len(x)):
         X.append(1/(1+(np.exp(-x[i]))))
    else:
        X=1/(1+np.exp(-x))
    pass
    return X