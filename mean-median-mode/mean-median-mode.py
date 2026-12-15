from collections import Counter
import numpy as np
from scipy import stats as st

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean=np.mean(x)
    median=np.median(x)
    mode= st.mode(x)
    y={'mean': mean,
      'median':median,
      'mode': mode[0]}
    pass
    return y