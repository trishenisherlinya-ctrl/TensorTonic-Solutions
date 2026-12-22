import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    dif=[]
    for i in range(len(x)):
        dif.append((x[i]-y[i])**2)
    dif=np.array(dif)
    dis=((np.sum(dif))**0.5)
    pass
    return dis
    