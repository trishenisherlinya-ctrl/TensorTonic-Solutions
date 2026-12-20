import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here
    matrix=np.array(matrix)
    vals, vecs = np.linalg.eig(matrix)
    
    pass
    return np.sort(vals)