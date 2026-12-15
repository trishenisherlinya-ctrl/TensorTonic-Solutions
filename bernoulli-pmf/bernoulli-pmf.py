import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    x=np.array(x)
    pmf=[]
    for i in x:
        if i==0:
            pmf.append(1-p)
        else:
            pmf.append(p)
    mean=p
    var=p*(1-p)
    m={'pmf':pmf, 'mean': mean, 'variance':var}
    pass
    return m