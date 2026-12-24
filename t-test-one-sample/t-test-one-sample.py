import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    x=np.asarray(x)
    sd=np.std(x,ddof=1)
    xm=np.mean(x)
    n=x.shape[0]
    print(n)
    if sd==0:
        if xm==mu0:
            t=0
        else:
            t=np.inf
    else:
        t=(xm-mu0)/(sd/n**0.5)
    pass
    return t