import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    li=[]
    for i in range(len(x)):
        diff=abs(x[i]-y[i])
        li.append(diff)
    sum=np.array(li)
    sum1=np.sum(sum)
    pass
    return sum1