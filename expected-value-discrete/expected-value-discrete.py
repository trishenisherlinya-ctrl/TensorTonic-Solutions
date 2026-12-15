import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    x1=np.array(x)
    p1=np.array(p)
    expec=np.dot(x1,p1)
    pass
    return expec